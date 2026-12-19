
import sqlite3
import secrets
import hashlib
from pathlib import Path
from werkzeug.security import generate_password_hash

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "instance" / "mediqueue.db"


def get_connection():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH, timeout=10)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    connection = get_connection()
    connection.execute("PRAGMA foreign_keys = OFF")

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS clinic_settings (
                id INTEGER PRIMARY KEY,
                doctor_name TEXT NOT NULL,
                specialty TEXT,
                clinic_name TEXT,
                address TEXT,
                phone TEXT,
                working_hours TEXT,
                default_language TEXT DEFAULT 'en'
            )
        """)

        connection.execute("""
            INSERT OR IGNORE INTO clinic_settings (
                id, doctor_name, specialty, clinic_name,
                address, phone, working_hours, default_language
            )
            VALUES (
                1, 'Dr. Alex Morgan', 'General Practitioner',
                'MediQueue Clinic', 'Your clinic address',
                '+213 000 000 000', 'Sunday - Thursday', 'en'
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                phone TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        old_table = connection.execute("""
            SELECT sql FROM sqlite_master
            WHERE type = 'table' AND name = 'queue_entries'
        """).fetchone()

        if old_table:
            columns_info = connection.execute(
                "PRAGMA table_info(queue_entries)"
            ).fetchall()

            existing_columns = {
                row["name"] for row in columns_info
            }

            user_id_info = next(
                (row for row in columns_info if row["name"] == "user_id"),
                None
            )

            needs_migration = (
                user_id_info is not None
                and user_id_info["notnull"] == 1
            ) or not {
                "guest_name", "guest_phone", "guest_token"
            }.issubset(existing_columns)

            if needs_migration:
                connection.execute("""
                    CREATE TABLE queue_entries_new (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        user_id INTEGER,
                        queue_date TEXT NOT NULL,
                        queue_number INTEGER NOT NULL,
                        status TEXT NOT NULL DEFAULT 'waiting',
                        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                        started_at TEXT,
                        completed_at TEXT,
                        guest_name TEXT,
                        guest_phone TEXT,
                        guest_token TEXT UNIQUE,
                        FOREIGN KEY(user_id) REFERENCES users(id),
                        UNIQUE(queue_date, queue_number)
                    )
                """)

                started_value = (
                    "started_at" if "started_at" in existing_columns
                    else "NULL"
                )
                completed_value = (
                    "completed_at" if "completed_at" in existing_columns
                    else "NULL"
                )

                connection.execute(f"""
                    INSERT INTO queue_entries_new (
                        id, user_id, queue_date, queue_number,
                        status, created_at, started_at, completed_at
                    )
                    SELECT
                        id, user_id, queue_date, queue_number,
                        status, created_at,
                        {started_value}, {completed_value}
                    FROM queue_entries
                """)

                connection.execute("DROP TABLE queue_entries")

                connection.execute("""
                    ALTER TABLE queue_entries_new
                    RENAME TO queue_entries
                """)

        else:
            connection.execute("""
                CREATE TABLE queue_entries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    queue_date TEXT NOT NULL,
                    queue_number INTEGER NOT NULL,
                    status TEXT NOT NULL DEFAULT 'waiting',
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    started_at TEXT,
                    completed_at TEXT,
                    guest_name TEXT,
                    guest_phone TEXT,
                    guest_token TEXT UNIQUE,
                    FOREIGN KEY(user_id) REFERENCES users(id),
                    UNIQUE(queue_date, queue_number)
                )
            """)

        existing_columns = {
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(queue_entries)"
            ).fetchall()
        }

        if "started_at" not in existing_columns:
            connection.execute("""
                ALTER TABLE queue_entries
                ADD COLUMN started_at TEXT
            """)

        if "completed_at" not in existing_columns:
            connection.execute("""
                ALTER TABLE queue_entries
                ADD COLUMN completed_at TEXT
            """)

        connection.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS idx_guest_token
            ON queue_entries(guest_token)
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_queue_date_status
            ON queue_entries(queue_date, status, queue_number)
        """)

        connection.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS idx_one_active_booking
            ON queue_entries(user_id, queue_date)
            WHERE status IN ('waiting', 'in_consultation')
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS doctor_accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS queue_control (
                id INTEGER PRIMARY KEY,
                is_open INTEGER NOT NULL DEFAULT 1,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            INSERT OR IGNORE INTO queue_control (id, is_open)
            VALUES (1, 1)
        """)

        doctor = connection.execute("""
            SELECT id FROM doctor_accounts
            WHERE email = ?
        """, ("doctor@mediqueue.com",)).fetchone()

        if not doctor:
            connection.execute("""
                INSERT INTO doctor_accounts (email, password_hash)
                VALUES (?, ?)
            """, (
                "doctor@mediqueue.com",
                generate_password_hash("Doctor@123")
            ))

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_clinic_settings():
    connection = get_connection()
    try:
        return connection.execute(
            "SELECT * FROM clinic_settings WHERE id = 1"
        ).fetchone()
    finally:
        connection.close()


def get_user_by_email(email):
    connection = get_connection()
    try:
        return connection.execute(
            "SELECT * FROM users WHERE email = ?", (email,)
        ).fetchone()
    finally:
        connection.close()


def get_user_by_id(user_id):
    connection = get_connection()
    try:
        return connection.execute("""
            SELECT id, full_name, email, phone
            FROM users WHERE id = ?
        """, (user_id,)).fetchone()
    finally:
        connection.close()


def create_user(full_name, email, phone, password_hash):
    connection = get_connection()
    try:
        connection.execute("""
            INSERT INTO users (full_name, email, phone, password_hash)
            VALUES (?, ?, ?, ?)
        """, (full_name, email, phone, password_hash))
        connection.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        connection.close()


def create_queue_booking(user_id, queue_date):
    connection = get_connection()
    try:
        connection.execute("BEGIN IMMEDIATE")

        control = connection.execute("""
            SELECT is_open FROM queue_control WHERE id = 1
        """).fetchone()

        if not control or not control["is_open"]:
            connection.rollback()
            return None, "queue_closed"

        existing = connection.execute("""
            SELECT id FROM queue_entries
            WHERE user_id = ? AND queue_date = ?
              AND status IN ('waiting', 'in_consultation')
        """, (user_id, queue_date)).fetchone()

        if existing:
            connection.rollback()
            return None, "already_booked"

        last = connection.execute("""
            SELECT MAX(queue_number) AS last_number
            FROM queue_entries
            WHERE queue_date = ?
        """, (queue_date,)).fetchone()

        next_number = (last["last_number"] or 0) + 1

        cursor = connection.execute("""
            INSERT INTO queue_entries (
                user_id, queue_date, queue_number, status
            )
            VALUES (?, ?, ?, 'waiting')
        """, (user_id, queue_date, next_number))

        booking_id = cursor.lastrowid
        connection.commit()
        return booking_id, "success"

    except sqlite3.IntegrityError:
        connection.rollback()
        return None, "already_booked"
    finally:
        connection.close()


def create_guest_booking(full_name, phone, queue_date):
    connection = get_connection()

    try:
        connection.execute("BEGIN IMMEDIATE")

        control = connection.execute("""
            SELECT is_open FROM queue_control WHERE id = 1
        """).fetchone()

        if not control or not control["is_open"]:
            connection.rollback()
            return None, None, "queue_closed"

        existing = connection.execute("""
            SELECT id FROM queue_entries
            WHERE guest_phone = ?
              AND queue_date = ?
              AND status IN ('waiting', 'in_consultation')
        """, (phone, queue_date)).fetchone()

        if existing:
            connection.rollback()
            return None, None, "already_booked"

        last = connection.execute("""
            SELECT MAX(queue_number) AS last_number
            FROM queue_entries
            WHERE queue_date = ?
        """, (queue_date,)).fetchone()

        next_number = (last["last_number"] or 0) + 1

        token = secrets.token_urlsafe(32)
        token_hash = hashlib.sha256(token.encode()).hexdigest()

        cursor = connection.execute("""
            INSERT INTO queue_entries (
                user_id, queue_date, queue_number, status,
                guest_name, guest_phone, guest_token
            )
            VALUES (NULL, ?, ?, 'waiting', ?, ?, ?)
        """, (
            queue_date, next_number, full_name, phone, token_hash
        ))

        booking_id = cursor.lastrowid
        connection.commit()

        return booking_id, token, "success"

    except sqlite3.IntegrityError:
        connection.rollback()
        return None, None, "error"

    finally:
        connection.close()


def get_guest_booking(token):
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    connection = get_connection()

    try:
        return connection.execute("""
            SELECT
                id, queue_date, queue_number, status,
                created_at, guest_name AS full_name,
                guest_phone AS phone
            FROM queue_entries
            WHERE guest_token = ? AND user_id IS NULL
        """, (token_hash,)).fetchone()
    finally:
        connection.close()


def get_guest_queue_status(token):
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    connection = get_connection()

    try:
        booking = connection.execute("""
            SELECT queue_date, queue_number, status
            FROM queue_entries
            WHERE guest_token = ? AND user_id IS NULL
        """, (token_hash,)).fetchone()

        if not booking:
            return None

        ahead = connection.execute("""
            SELECT COUNT(*) AS total
            FROM queue_entries
            WHERE queue_date = ?
              AND queue_number < ?
              AND status IN ('waiting', 'in_consultation')
        """, (
            booking["queue_date"], booking["queue_number"]
        )).fetchone()["total"]

        current = connection.execute("""
            SELECT queue_number
            FROM queue_entries
            WHERE queue_date = ?
              AND status = 'in_consultation'
            LIMIT 1
        """, (booking["queue_date"],)).fetchone()

        control = connection.execute("""
            SELECT is_open FROM queue_control WHERE id = 1
        """).fetchone()

        return {
            "queue_number": booking["queue_number"],
            "status": booking["status"],
            "people_ahead": ahead,
            "current_number": current["queue_number"] if current else None,
            "is_open": bool(control["is_open"]) if control else True
        }

    finally:
        connection.close()


def cancel_guest_booking(token):
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    connection = get_connection()

    try:
        cursor = connection.execute("""
            UPDATE queue_entries
            SET status = 'cancelled'
            WHERE guest_token = ?
              AND user_id IS NULL
              AND status = 'waiting'
        """, (token_hash,))

        connection.commit()
        return cursor.rowcount > 0

    finally:
        connection.close()


def get_booking(booking_id, user_id):
    connection = get_connection()
    try:
        return connection.execute("""
            SELECT q.id, q.queue_date, q.queue_number, q.status,
                   q.created_at, u.full_name
            FROM queue_entries q
            JOIN users u ON q.user_id = u.id
            WHERE q.id = ? AND q.user_id = ?
        """, (booking_id, user_id)).fetchone()
    finally:
        connection.close()


def get_today_booking(user_id, queue_date):
    connection = get_connection()
    try:
        return connection.execute("""
            SELECT * FROM queue_entries
            WHERE user_id = ? AND queue_date = ?
              AND status IN ('waiting', 'in_consultation')
            ORDER BY id DESC LIMIT 1
        """, (user_id, queue_date)).fetchone()
    finally:
        connection.close()


def get_people_ahead(booking):
    connection = get_connection()
    try:
        result = connection.execute("""
            SELECT COUNT(*) AS total
            FROM queue_entries
            WHERE queue_date = ?
              AND queue_number < ?
              AND status IN ('waiting', 'in_consultation')
        """, (
            booking["queue_date"], booking["queue_number"]
        )).fetchone()

        return result["total"]
    finally:
        connection.close()


def cancel_booking(booking_id, user_id):
    connection = get_connection()
    try:
        cursor = connection.execute("""
            UPDATE queue_entries
            SET status = 'cancelled'
            WHERE id = ? AND user_id = ? AND status = 'waiting'
        """, (booking_id, user_id))

        connection.commit()
        return cursor.rowcount > 0
    finally:
        connection.close()


def get_doctor_by_email(email):
    connection = get_connection()
    try:
        return connection.execute("""
            SELECT * FROM doctor_accounts WHERE email = ?
        """, (email,)).fetchone()
    finally:
        connection.close()


def get_queue_state(queue_date):
    connection = get_connection()
    try:
        control = connection.execute("""
            SELECT is_open FROM queue_control WHERE id = 1
        """).fetchone()

        current = connection.execute("""
            SELECT
                q.queue_number,
                COALESCE(u.full_name, q.guest_name) AS full_name
            FROM queue_entries q
            LEFT JOIN users u ON u.id = q.user_id
            WHERE q.queue_date = ?
              AND q.status = 'in_consultation'
            ORDER BY q.queue_number
            LIMIT 1
        """, (queue_date,)).fetchone()

        waiting = connection.execute("""
            SELECT
                q.id,
                q.queue_number,
                q.status,
                q.created_at,
                COALESCE(u.full_name, q.guest_name) AS full_name,
                COALESCE(u.phone, q.guest_phone) AS phone
            FROM queue_entries q
            LEFT JOIN users u ON u.id = q.user_id
            WHERE q.queue_date = ?
              AND q.status = 'waiting'
            ORDER BY q.queue_number
        """, (queue_date,)).fetchall()

        statistics = connection.execute("""
            SELECT
                COUNT(*) AS total_today,
                SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) AS completed,
                SUM(CASE WHEN status = 'skipped' THEN 1 ELSE 0 END) AS skipped,
                SUM(CASE WHEN status = 'in_consultation' THEN 1 ELSE 0 END) AS in_consultation,

                ROUND(AVG(
                    CASE
                        WHEN started_at IS NOT NULL
                        THEN (
                            julianday(started_at) -
                            julianday(created_at)
                        ) * 1440
                    END
                ), 1) AS average_wait_minutes,

                ROUND(AVG(
                    CASE
                        WHEN started_at IS NOT NULL
                             AND completed_at IS NOT NULL
                        THEN (
                            julianday(completed_at) -
                            julianday(started_at)
                        ) * 1440
                    END
                ), 1) AS average_consultation_minutes

            FROM queue_entries
            WHERE queue_date = ?
        """, (queue_date,)).fetchone()

        return {
            "is_open": bool(control["is_open"]) if control else True,
            "total_today": statistics["total_today"] or 0,
            "current": dict(current) if current else None,
            "waiting": [dict(row) for row in waiting],
            "completed": statistics["completed"] or 0,
            "skipped": statistics["skipped"] or 0,
            "in_consultation": statistics["in_consultation"] or 0,
            "waiting_count": len(waiting),
            "average_wait_minutes": statistics["average_wait_minutes"],
            "average_consultation_minutes":
                statistics["average_consultation_minutes"]
        }

    finally:
        connection.close()


def call_next_patient(queue_date):
    connection = get_connection()
    try:
        connection.execute("BEGIN IMMEDIATE")

        current = connection.execute("""
            SELECT id FROM queue_entries
            WHERE queue_date = ?
              AND status = 'in_consultation'
        """, (queue_date,)).fetchone()

        if current:
            connection.rollback()
            return False, "consultation_in_progress"

        patient = connection.execute("""
            SELECT id FROM queue_entries
            WHERE queue_date = ? AND status = 'waiting'
            ORDER BY queue_number
            LIMIT 1
        """, (queue_date,)).fetchone()

        if not patient:
            connection.rollback()
            return False, "no_waiting_patients"

        connection.execute("""
            UPDATE queue_entries
            SET status = 'in_consultation',
                started_at = CURRENT_TIMESTAMP
            WHERE id = ?
        """, (patient["id"],))

        connection.commit()
        return True, "success"

    finally:
        connection.close()


def finish_consultation(queue_date):
    connection = get_connection()
    try:
        cursor = connection.execute("""
            UPDATE queue_entries
            SET status = 'completed',
                completed_at = CURRENT_TIMESTAMP
            WHERE queue_date = ?
              AND status = 'in_consultation'
        """, (queue_date,))

        connection.commit()
        return cursor.rowcount > 0

    finally:
        connection.close()


def skip_patient(patient_id, queue_date):
    connection = get_connection()
    try:
        cursor = connection.execute("""
            UPDATE queue_entries
            SET status = 'skipped'
            WHERE id = ?
              AND queue_date = ?
              AND status = 'waiting'
        """, (patient_id, queue_date))

        connection.commit()
        return cursor.rowcount > 0

    finally:
        connection.close()


def set_queue_open(is_open):
    connection = get_connection()
    try:
        connection.execute("""
            UPDATE queue_control
            SET is_open = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = 1
        """, (1 if is_open else 0,))

        connection.commit()

    finally:
        connection.close()


def get_patient_queue_status(booking_id, user_id):
    connection = get_connection()
    try:
        booking = connection.execute("""
            SELECT id, queue_date, queue_number, status
            FROM queue_entries
            WHERE id = ? AND user_id = ?
        """, (booking_id, user_id)).fetchone()

        if not booking:
            return None

        ahead = connection.execute("""
            SELECT COUNT(*) AS total
            FROM queue_entries
            WHERE queue_date = ?
              AND queue_number < ?
              AND status IN ('waiting', 'in_consultation')
        """, (
            booking["queue_date"], booking["queue_number"]
        )).fetchone()["total"]

        current = connection.execute("""
            SELECT queue_number
            FROM queue_entries
            WHERE queue_date = ?
              AND status = 'in_consultation'
            LIMIT 1
        """, (booking["queue_date"],)).fetchone()

        control = connection.execute("""
            SELECT is_open FROM queue_control WHERE id = 1
        """).fetchone()

        return {
            "queue_number": booking["queue_number"],
            "status": booking["status"],
            "people_ahead": ahead,
            "current_number": current["queue_number"] if current else None,
            "is_open": bool(control["is_open"]) if control else True
        }

    finally:
        connection.close()


def get_queue_history(queue_date):
    connection = get_connection()

    try:
        patients = connection.execute("""
            SELECT
                q.id,
                q.queue_date,
                q.queue_number,
                q.status,
                q.created_at,
                q.started_at,
                q.completed_at,
                COALESCE(u.full_name, q.guest_name) AS full_name,
                u.email,
                COALESCE(u.phone, q.guest_phone) AS phone
            FROM queue_entries q
            LEFT JOIN users u ON u.id = q.user_id
            WHERE q.queue_date = ?
            ORDER BY q.queue_number ASC
        """, (queue_date,)).fetchall()

        return [dict(patient) for patient in patients]

    finally:
        connection.close()
