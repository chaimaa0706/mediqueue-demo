import os
from datetime import date
import re
from functools import wraps

from flask import (
    Flask, render_template, request, redirect,
    url_for, session, flash, jsonify
)

from werkzeug.security import (
    generate_password_hash, check_password_hash
)

from database import (
    get_queue_history,
    init_db,
    get_clinic_settings,
    get_user_by_email,
    get_user_by_id,
    create_user,
    create_queue_booking,
    get_booking,
    get_today_booking,
    get_people_ahead,
    cancel_booking,
    get_doctor_by_email,
    get_queue_state,
    call_next_patient,
    finish_consultation,
    skip_patient,
    set_queue_open,
    create_guest_booking,
    get_guest_booking,
    get_guest_queue_status,
    cancel_guest_booking,
    get_patient_queue_status

)

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "mediqueue-demo-local-key"
)

def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in first.", "error")
            return redirect(url_for("login"))
        return function(*args, **kwargs)
    return wrapper


def doctor_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "doctor_id" not in session:
            flash("Doctor login required.", "error")
            return redirect(url_for("doctor_login"))
        return function(*args, **kwargs)
    return wrapper


@app.route("/")
def home():
    clinic = get_clinic_settings()
    return render_template("home.html", clinic=clinic)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not all([full_name, email, phone, password]):
            flash("Please complete all fields.", "error")
            return redirect(url_for("register"))

        if "@" not in email or "." not in email.split("@")[-1]:
            flash("Please enter a valid email address.", "error")
            return redirect(url_for("register"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters.", "error")
            return redirect(url_for("register"))

        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return redirect(url_for("register"))

        password_hash = generate_password_hash(password)
        success = create_user(full_name, email, phone, password_hash)

        if not success:
            flash("This email is already registered.", "error")
            return redirect(url_for("register"))

        flash("Account created successfully. Please log in.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = get_user_by_email(email)

        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            flash("Welcome back!", "success")

            next_page = request.args.get("next")

            if next_page == url_for("booking"):
                return redirect(next_page)

            return redirect(url_for("booking"))

        flash("Incorrect email or password.", "error")

    return render_template("login.html")


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    session.clear()
    flash("You have logged out.", "success")
    return redirect(url_for("home"))


@app.route("/booking", methods=["GET", "POST"])
@login_required
def booking():
    user = get_user_by_id(session["user_id"])
    today = date.today().isoformat()
    existing = get_today_booking(session["user_id"], today)
    queue_state = get_queue_state(today)

    if request.method == "POST":
        if existing:
            flash("You already have an active booking today.", "error")
            return redirect(url_for(
                "tracking", booking_id=existing["id"]
            ))

        booking_id, result = create_queue_booking(
            session["user_id"], today
        )

        if result == "queue_closed":
            flash("The clinic queue is currently closed.", "error")
            return redirect(url_for("booking"))

        if result == "already_booked":
            flash("An active booking already exists for today.", "error")
            return redirect(url_for("booking"))

        flash("Your queue number has been reserved!", "success")
        return redirect(url_for("tracking", booking_id=booking_id))

    return render_template(
        "booking.html",
        user=user,
        existing=existing,
        queue_open=queue_state["is_open"]
    )


@app.route("/tracking/<int:booking_id>")
@login_required
def tracking(booking_id):
    booking_data = get_booking(booking_id, session["user_id"])

    if not booking_data:
        flash("Booking not found.", "error")
        return redirect(url_for("booking"))

    people_ahead = get_people_ahead(booking_data)

    return render_template(
        "tracking.html",
        booking=booking_data,
        people_ahead=people_ahead
    )


@app.route("/api/patient-status/<int:booking_id>")
@login_required
def patient_status_api(booking_id):
    result = get_patient_queue_status(
        booking_id, session["user_id"]
    )

    if not result:
        return jsonify({"error": "Booking not found"}), 404

    return jsonify(result)


@app.route("/cancel-booking/<int:booking_id>", methods=["POST"])
@login_required
def cancel_booking_route(booking_id):
    success = cancel_booking(booking_id, session["user_id"])

    if success:
        flash("Your booking has been cancelled.", "success")
    else:
        flash("This booking cannot be cancelled.", "error")

    return redirect(url_for("booking"))

@app.route("/booking/guest", methods=["GET", "POST"])
def guest_booking():
    today = date.today().isoformat()
    queue_state = get_queue_state(today)

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        phone = request.form.get("phone", "").strip()
        phone = re.sub(r"\s+", "", phone)

        if not full_name or not phone:
            flash("Please enter your name and phone number.", "error")
            return redirect(url_for("guest_booking"))

        if not re.fullmatch(r"[0-9+()-]{8,20}", phone):
            flash("Please enter a valid phone number.", "error")
            return redirect(url_for("guest_booking"))

        booking_id, token, result = create_guest_booking(
            full_name, phone, today
        )

        if result == "queue_closed":
            flash("The clinic queue is currently closed.", "error")
            return redirect(url_for("guest_booking"))

        if result == "already_booked":
            flash("This phone number already has an active booking today.", "error")
            return redirect(url_for("guest_booking"))

        if result != "success":
            flash("Unable to create your booking. Please try again.", "error")
            return redirect(url_for("guest_booking"))

        flash("Your queue number has been reserved!", "success")
        return redirect(url_for("guest_tracking", token=token))

    return render_template(
        "booking.html",
        user=None,
        existing=None,
        queue_open=queue_state["is_open"],
        guest_mode=True
    )


@app.route("/guest/tracking/<token>")
def guest_tracking(token):
    booking_data = get_guest_booking(token)

    if not booking_data:
        flash("Booking not found or the link is invalid.", "error")
        return redirect(url_for("home"))

    people_ahead = get_people_ahead(booking_data)

    return render_template(
        "tracking.html",
        booking=booking_data,
        people_ahead=people_ahead,
        guest=True,
        guest_token=token
    )


@app.route("/api/guest-status/<token>")
def guest_status_api(token):
    result = get_guest_queue_status(token)

    if not result:
        return jsonify({"error": "Booking not found"}), 404

    return jsonify(result)


@app.route("/guest/cancel/<token>", methods=["POST"])
def cancel_guest_booking_route(token):
    success = cancel_guest_booking(token)

    if success:
        flash("Your booking has been cancelled.", "success")
    else:
        flash("This booking cannot be cancelled.", "error")

    return redirect(url_for("guest_tracking", token=token))


# ---------------- DOCTOR PAGES ----------------

@app.route("/doctor/login", methods=["GET", "POST"])
def doctor_login():
    if "doctor_id" in session:
        return redirect(url_for("doctor_dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        doctor = get_doctor_by_email(email)

        if doctor and check_password_hash(
            doctor["password_hash"], password
        ):
            session.clear()
            session["doctor_id"] = doctor["id"]
            session["doctor_email"] = doctor["email"]
            return redirect(url_for("doctor_dashboard"))

        flash("Incorrect doctor email or password.", "error")

    return render_template("doctor_login.html")


@app.route("/doctor/dashboard")
@doctor_required
def doctor_dashboard():
    today = date.today().isoformat()
    clinic = get_clinic_settings()
    state = get_queue_state(today)

    return render_template(
        "doctor_dashboard.html",
        clinic=clinic,
        state=state,
        stats=state,
        today=today
    )


@app.route("/doctor/api/queue")
@doctor_required
def doctor_queue_api():
    today = date.today().isoformat()
    state = get_queue_state(today)
    return jsonify(state)
@app.route("/doctor/api/history")
@doctor_required
def doctor_history_api():
    selected_date = request.args.get("date", date.today().isoformat())

    try:
        date.fromisoformat(selected_date)
    except ValueError:
        return jsonify({"error": "Invalid date"}), 400

    patients = get_queue_history(selected_date)

    return jsonify({
        "date": selected_date,
        "patients": patients
    })

@app.route("/doctor/call-next", methods=["POST"])
@doctor_required
def doctor_call_next():
    success, message = call_next_patient(date.today().isoformat())

    return jsonify({
        "success": success,
        "message": message
    })


@app.route("/doctor/finish", methods=["POST"])
@doctor_required
def doctor_finish():
    success = finish_consultation(date.today().isoformat())

    return jsonify({
        "success": success,
        "message": "Consultation completed." if success
                   else "There is no active consultation."
    })


@app.route("/doctor/skip/<int:patient_id>", methods=["POST"])
@doctor_required
def doctor_skip(patient_id):
    success = skip_patient(
        patient_id, date.today().isoformat()
    )

    return jsonify({
        "success": success,
        "message": "Patient skipped." if success
                   else "Patient could not be skipped."
    })


@app.route("/doctor/toggle-queue", methods=["POST"])
@doctor_required
def doctor_toggle_queue():
    data = request.get_json(silent=True) or {}
    is_open = bool(data.get("is_open"))

    set_queue_open(is_open)

    return jsonify({
        "success": True,
        "is_open": is_open
    })


@app.route("/doctor/logout", methods=["POST"])
@doctor_required
def doctor_logout():
    session.clear()
    flash("Doctor logged out.", "success")
    return redirect(url_for("doctor_login"))


@app.route("/health")
def health():
    return {
        "status": "ok",
        "application": "MediQueue"
    }


init_db()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
