document.addEventListener("DOMContentLoaded", function () {

    const translations = {
        fr: {
            "Home": "Accueil",
            "About": "À propos",
            "Services": "Services",
            "How it works": "Comment ça marche",
            "Sign In": "Connexion",
            "Create Account ↗": "Créer un compte ↗",
            "SMART HEALTHCARE EXPERIENCE": "UNE EXPÉRIENCE DE SANTÉ INTELLIGENTE",
            "Your Health.": "Votre santé.",
            "Your Time.": "Votre temps.",
            "Our Priority.": "Notre priorité.",
            "Your clinic visit,": "Votre visite médicale,",
            "simplified.": "simplifiée.",
            "Skip unnecessary waiting. Book your queue online,": "Évitez les longues attentes. Réservez votre place en ligne,",
            "track your position, and visit your doctor at the": "suivez votre position et rendez visite à votre médecin au",
            "right time.": "bon moment.",
            "Book Your Queue": "Réserver ma place",
            "Discover how it works": "Découvrir le fonctionnement",
            "Simple booking. Smarter waiting.": "Réservation simple. Attente intelligente.",
            "CLINIC STATUS": "ÉTAT DU CABINET",
            "OPEN": "OUVERT",
            "YOUR DOCTOR": "VOTRE MÉDECIN",
            "CLINIC": "CABINET",
            "WORKING DAYS": "HORAIRES DE TRAVAIL",
            "Online Queue Booking": "Réservation de file en ligne",
            "Book your position from anywhere.": "Réservez votre place où que vous soyez.",
            "Less waiting, more care.": "Moins d'attente, plus de soins.",
            "Online booking access": "Réservation en ligne 24h/24",
            "Simple queue system": "Système de file simple",
            "Supported languages": "Langues disponibles",
            "OUR SERVICES": "NOS SERVICES",
            "Healthcare made": "La santé devient",
            "simpler.": "plus simple.",
            "Everything you need to manage your clinic visit.": "Tout ce dont vous avez besoin pour organiser votre visite médicale.",
            "Online Queue Booking": "Réservation de file en ligne",
            "Reserve your place in the queue without visiting the clinic first.": "Réservez votre place sans vous déplacer au cabinet.",
            "Live Queue Tracking": "Suivi de la file en direct",
            "Follow your position and see how many patients are ahead of you.": "Suivez votre position et le nombre de patients avant vous.",
            "Smart Notifications": "Notifications intelligentes",
            "Stay informed when your appointment gets closer.": "Recevez des informations lorsque votre tour approche.",
            "HOW IT WORKS": "COMMENT ÇA MARCHE",
            "Three steps.": "Trois étapes.",
            "Less waiting.": "Moins d'attente.",
            "Book": "Réserver",
            "Enter your details and reserve your queue number.": "Saisissez vos informations et réservez votre numéro.",
            "Track": "Suivre",
            "Follow your queue position from your phone.": "Suivez votre position depuis votre téléphone.",
            "Visit": "Consulter",
            "Arrive when your turn is approaching.": "Arrivez lorsque votre tour approche.",
            "YOUR TIME MATTERS": "VOTRE TEMPS COMPTE",
            "Ready to book your queue?": "Prêt à réserver votre place ?",
            "Start your online booking experience today.": "Commencez votre réservation en ligne dès aujourd'hui.",
            "Get Started ↗": "Commencer ↗",
            "Smart healthcare. Better experiences.": "Une santé intelligente. Une meilleure expérience.",
            "© 2026 MediQueue. All rights reserved.": "© 2026 MediQueue. Tous droits réservés.",

            "Back to home": "Retour à l'accueil",
            "← Back to home": "← Retour à l'accueil",
            "Back to website": "Retour au site",
            "← Back to website": "← Retour au site",
            "YOUR HEALTH MATTERS": "VOTRE SANTÉ COMPTE",
            "Welcome back to a better healthcare experience.": "Bienvenue dans une meilleure expérience de santé.",
            "Access your account and follow your queue.": "Accédez à votre compte et suivez votre file.",
            "Smart Healthcare. Better Experiences.": "Une santé intelligente. Une meilleure expérience.",
            "PATIENT LOGIN": "CONNEXION PATIENT",
            "Welcome back": "Bon retour",
            "Sign in to continue to your account.": "Connectez-vous pour accéder à votre compte.",
            "Email address": "Adresse e-mail",
            "Password": "Mot de passe",
            "Enter your password": "Saisissez votre mot de passe",
            "Sign In →": "Se connecter →",
            "Don't have an account?": "Vous n'avez pas de compte ?",
            "Create account": "Créer un compte",
            "WELCOME TO MEDIQUEUE": "BIENVENUE SUR MEDIQUEUE",
            "Healthcare starts with a smarter experience.": "La santé commence par une expérience plus intelligente.",
            "Create your account and manage your clinic visits easily.": "Créez votre compte et gérez facilement vos visites médicales.",
            "PATIENT ACCOUNT": "COMPTE PATIENT",
            "Create your account": "Créer votre compte",
            "Enter your details to get started.": "Saisissez vos informations pour commencer.",
            "Full name": "Nom complet",
            "Your full name": "Votre nom complet",
            "Phone number": "Numéro de téléphone",
            "At least 8 characters": "Au moins 8 caractères",
            "Repeat your password": "Répétez votre mot de passe",
            "Create Account →": "Créer un compte →",
            "Already have an account?": "Vous avez déjà un compte ?",
            "Sign in": "Se connecter",

            "PATIENT PORTAL": "ESPACE PATIENT",
            "Your clinic visit, simplified.": "Votre visite médicale, simplifiée.",
            "Reserve your place in the queue and follow your position online.": "Réservez votre place dans la file et suivez votre position en ligne.",
            "ONLINE QUEUE SYSTEM": "SYSTÈME DE FILE EN LIGNE",
            "Book your queue": "Réserver votre place",
            "PATIENT NAME": "NOM DU PATIENT",
            "BOOKING DATE": "DATE DE RÉSERVATION",
            "Today": "Aujourd'hui",
            "YOUR CURRENT BOOKING": "VOTRE RÉSERVATION ACTUELLE",
            "Your queue reservation already exists for today.": "Vous avez déjà une réservation active pour aujourd'hui.",
            "Track your queue →": "Suivre ma file →",
            "Cancel booking": "Annuler la réservation",
            "One active booking per patient per day.": "Une seule réservation active par patient et par jour.",
            "Confirm My Queue Booking →": "Confirmer ma réservation →",
            "← Return to homepage": "← Retour à la page d'accueil",
            "Logout": "Déconnexion",
            "Log out": "Déconnexion",

            "MEDIQUEUE / LIVE TRACKING": "MEDIQUEUE / SUIVI EN DIRECT",
            "Your Queue Ticket": "Votre ticket de file",
            "Keep this page open to follow your position.": "Gardez cette page ouverte pour suivre votre position.",
            "Your number": "Votre numéro",
            "Patient": "Patient",
            "Booking date": "Date de réservation",
            "People ahead of you": "Personnes devant vous",
            "Loading status...": "Chargement du statut...",
            "Currently serving:": "Numéro actuellement appelé :",
            "Cancel My Ticket": "Annuler mon ticket",
            "Back to booking": "Retour à la réservation",
            "This page refreshes automatically every 5 seconds.": "Cette page s'actualise automatiquement toutes les 5 secondes.",
            "Your ticket is active. Please wait for your turn.": "Votre ticket est actif. Veuillez attendre votre tour.",
            "It is your turn! Please go to the clinic.": "C'est votre tour ! Veuillez vous rendre au cabinet.",
            "Your consultation has been completed.": "Votre consultation est terminée.",
            "Your ticket has been cancelled.": "Votre ticket a été annulé.",
            "Your number was skipped. Please contact the clinic.": "Votre numéro a été dépassé. Veuillez contacter le cabinet.",
            "Waiting": "En attente",
            "Your turn": "Votre tour",
            "Completed": "Terminé",
            "Cancelled": "Annulé",
            "Skipped": "Passé",
            "Queue status updated.": "Statut de la file mis à jour.",
            "The clinic queue is currently closed.": "La file du cabinet est actuellement fermée.",
            "Connection problem. We will try again automatically.": "Problème de connexion. Nouvelle tentative automatique.",

            "MEDIQUEUE MANAGEMENT": "GESTION MEDIQUEUE",
            "Doctor Login": "Connexion médecin",
            "Sign in to manage your clinic queue.": "Connectez-vous pour gérer la file de votre cabinet.",
            "doctor@mediqueue.com": "doctor@mediqueue.com",
            "Sign In to Dashboard": "Accéder au tableau de bord",

            "MEDIQUEUE / MANAGEMENT": "MEDIQUEUE / GESTION",
            "Doctor Dashboard": "Tableau de bord du médecin",
            "Waiting patients": "Patients en attente",
            "Completed": "Terminés",
            "Skipped": "Passés",
            "Loading queue status...": "Chargement de l'état de la file...",
            "Queue is open": "La file est ouverte",
            "Queue is closed": "La file est fermée",
            "Close Queue": "Fermer la file",
            "Open Queue": "Ouvrir la file",
            "CURRENT CONSULTATION": "CONSULTATION EN COURS",
            "No patient currently": "Aucun patient actuellement",
            "Waiting for the next patient": "En attente du prochain patient",
            "Call the next patient to begin": "Appelez le prochain patient pour commencer",
            "Call Next Patient": "Appeler le patient suivant",
            "Complete Consultation": "Terminer la consultation",
            "TODAY'S QUEUE": "FILE DU JOUR",
            "Waiting Patients": "Patients en attente",
            "Number": "Numéro",
            "Patient": "Patient",
            "Phone": "Téléphone",
            "Action": "Action",
            "Loading patients...": "Chargement des patients...",
            "No patients are waiting.": "Aucun patient en attente.",
            "Skip": "Passer",
            "Queue information refreshes automatically every 5 seconds.": "Les informations de la file s'actualisent automatiquement toutes les 5 secondes.",
            "Connection problem. Retrying...": "Problème de connexion. Nouvelle tentative...",
            "Could not contact the server.": "Impossible de contacter le serveur.",
            "Could not update queue status.": "Impossible de modifier l'état de la file.",
            "Are you sure you want to skip this patient?": "Voulez-vous vraiment passer ce patient ?",
            "Are you sure you want to cancel this booking?": "Voulez-vous vraiment annuler cette réservation ?",
            "Are you sure you want to cancel your queue ticket?": "Voulez-vous vraiment annuler votre ticket ?"
        },

        ar: {
            "Home": "الرئيسية",
            "About": "من نحن",
            "Services": "الخدمات",
            "How it works": "كيف يعمل",
            "Sign In": "تسجيل الدخول",
            "Create Account ↗": "إنشاء حساب ↗",
            "SMART HEALTHCARE EXPERIENCE": "تجربة رعاية صحية ذكية",
            "Your Health.": "صحتك.",
            "Your Time.": "وقتك.",
            "Our Priority.": "أولويتنا.",
            "Your clinic visit,": "زيارتك للطبيب،",
            "simplified.": "أصبحت أسهل.",
            "Skip unnecessary waiting. Book your queue online,": "تجنب الانتظار الطويل. احجز دورك عبر الإنترنت،",
            "track your position, and visit your doctor at the": "وتابع ترتيبك واعرف متى تقترب زيارتك للطبيب في",
            "right time.": "الوقت المناسب.",
            "Book Your Queue": "احجز دورك",
            "Discover how it works": "اكتشف كيف يعمل",
            "Simple booking. Smarter waiting.": "حجز بسيط وانتظار أذكى.",
            "CLINIC STATUS": "حالة العيادة",
            "OPEN": "مفتوحة",
            "YOUR DOCTOR": "طبيبك",
            "CLINIC": "العيادة",
            "WORKING DAYS": "أوقات العمل",
            "Online Queue Booking": "حجز الدور عبر الإنترنت",
            "Book your position from anywhere.": "احجز مكانك أينما كنت.",
            "Less waiting, more care.": "انتظار أقل، رعاية أفضل.",
            "Online booking access": "الحجز متاح عبر الإنترنت",
            "Simple queue system": "نظام دور بسيط",
            "Supported languages": "لغات مدعومة",
            "OUR SERVICES": "خدماتنا",
            "Healthcare made": "رعاية صحية",
            "simpler.": "أكثر سهولة.",
            "Everything you need to manage your clinic visit.": "كل ما تحتاجه لتنظيم زيارتك إلى العيادة.",
            "Online Queue Booking": "حجز الدور عبر الإنترنت",
            "Reserve your place in the queue without visiting the clinic first.": "احجز مكانك في الطابور دون الحاجة إلى الذهاب للعيادة أولاً.",
            "Live Queue Tracking": "متابعة الطابور مباشرة",
            "Follow your position and see how many patients are ahead of you.": "تابع ترتيبك واعرف عدد المرضى الذين يسبقونك.",
            "Smart Notifications": "إشعارات ذكية",
            "Stay informed when your appointment gets closer.": "ابقَ على اطلاع عندما يقترب دورك.",
            "HOW IT WORKS": "كيف يعمل",
            "Three steps.": "ثلاث خطوات.",
            "Less waiting.": "انتظار أقل.",
            "Book": "احجز",
            "Enter your details and reserve your queue number.": "أدخل معلوماتك واحجز رقم دورك.",
            "Track": "تابع",
            "Follow your queue position from your phone.": "تابع ترتيبك من هاتفك.",
            "Visit": "توجّه للعيادة",
            "Arrive when your turn is approaching.": "توجّه إلى العيادة عندما يقترب دورك.",
            "YOUR TIME MATTERS": "وقتك مهم",
            "Ready to book your queue?": "هل أنت مستعد لحجز دورك؟",
            "Start your online booking experience today.": "ابدأ تجربة الحجز عبر الإنترنت اليوم.",
            "Get Started ↗": "ابدأ الآن ↗",
            "Smart healthcare. Better experiences.": "رعاية صحية ذكية. تجربة أفضل.",
            "© 2026 MediQueue. All rights reserved.": "© 2026 MediQueue. جميع الحقوق محفوظة.",

            "Back to home": "العودة للرئيسية",
            "← Back to home": "← العودة للرئيسية",
            "Back to website": "العودة إلى الموقع",
            "← Back to website": "← العودة إلى الموقع",
            "YOUR HEALTH MATTERS": "صحتك تهمنا",
            "Welcome back to a better healthcare experience.": "مرحباً بعودتك إلى تجربة صحية أفضل.",
            "Access your account and follow your queue.": "ادخل إلى حسابك وتابع دورك.",
            "Smart Healthcare. Better Experiences.": "رعاية صحية ذكية. تجربة أفضل.",
            "PATIENT LOGIN": "دخول المريض",
            "Welcome back": "مرحباً بعودتك",
            "Sign in to continue to your account.": "سجّل الدخول للمتابعة إلى حسابك.",
            "Email address": "البريد الإلكتروني",
            "Password": "كلمة المرور",
            "Enter your password": "أدخل كلمة المرور",
            "Sign In →": "تسجيل الدخول →",
            "Don't have an account?": "ليس لديك حساب؟",
            "Create account": "أنشئ حساباً",
            "WELCOME TO MEDIQUEUE": "مرحباً بك في MediQueue",
            "Healthcare starts with a smarter experience.": "تبدأ الرعاية الصحية بتجربة أكثر ذكاءً.",
            "Create your account and manage your clinic visits easily.": "أنشئ حسابك ونظّم زياراتك الطبية بسهولة.",
            "PATIENT ACCOUNT": "حساب المريض",
            "Create your account": "إنشاء حسابك",
            "Enter your details to get started.": "أدخل معلوماتك للبدء.",
            "Full name": "الاسم الكامل",
            "Your full name": "اسمك الكامل",
            "Phone number": "رقم الهاتف",
            "At least 8 characters": "8 أحرف على الأقل",
            "Repeat your password": "أعد كتابة كلمة المرور",
            "Create Account →": "إنشاء حساب →",
            "Already have an account?": "لديك حساب بالفعل؟",
            "Sign in": "تسجيل الدخول",

            "PATIENT PORTAL": "فضاء المريض",
            "Your clinic visit, simplified.": "زيارتك للطبيب أصبحت أسهل.",
            "Reserve your place in the queue and follow your position online.": "احجز مكانك في الطابور وتابع ترتيبك عبر الإنترنت.",
            "ONLINE QUEUE SYSTEM": "نظام الطابور الإلكتروني",
            "Book your queue": "احجز دورك",
            "PATIENT NAME": "اسم المريض",
            "BOOKING DATE": "تاريخ الحجز",
            "Today": "اليوم",
            "YOUR CURRENT BOOKING": "حجزك الحالي",
            "Your queue reservation already exists for today.": "لديك حجز دور مسبق لهذا اليوم.",
            "Track your queue →": "تابع دورك →",
            "Cancel booking": "إلغاء الحجز",
            "One active booking per patient per day.": "يُسمح بحجز نشط واحد لكل مريض يومياً.",
            "Confirm My Queue Booking →": "تأكيد حجز دوري →",
            "← Return to homepage": "← العودة إلى الصفحة الرئيسية",
            "Logout": "تسجيل الخروج",
            "Log out": "تسجيل الخروج",

            "MEDIQUEUE / LIVE TRACKING": "MEDIQUEUE / متابعة مباشرة",
            "Your Queue Ticket": "تذكرة دورك",
            "Keep this page open to follow your position.": "اترك هذه الصفحة مفتوحة لمتابعة ترتيبك.",
            "Your number": "رقمك",
            "Patient": "المريض",
            "Booking date": "تاريخ الحجز",
            "People ahead of you": "عدد الأشخاص قبلك",
            "Loading status...": "جارٍ تحميل الحالة...",
            "Currently serving:": "الدور الذي تتم خدمته حالياً:",
            "Cancel My Ticket": "إلغاء تذكرتي",
            "Back to booking": "العودة إلى الحجز",
            "This page refreshes automatically every 5 seconds.": "يتم تحديث هذه الصفحة تلقائياً كل 5 ثوانٍ.",
            "Your ticket is active. Please wait for your turn.": "تذكرتك فعّالة. يرجى انتظار دورك.",
            "It is your turn! Please go to the clinic.": "حان دورك! يرجى التوجه إلى العيادة.",
            "Your consultation has been completed.": "تم إنهاء استشارتك الطبية.",
            "Your ticket has been cancelled.": "تم إلغاء تذكرتك.",
            "Your number was skipped. Please contact the clinic.": "تم تجاوز رقمك. يرجى الاتصال بالعيادة.",
            "Waiting": "في الانتظار",
            "Your turn": "دورك الآن",
            "Completed": "مكتمل",
            "Cancelled": "ملغى",
            "Skipped": "تم التجاوز",
            "Queue status updated.": "تم تحديث حالة الطابور.",
            "The clinic queue is currently closed.": "الطابور مغلق حالياً في العيادة.",
            "Connection problem. We will try again automatically.": "مشكلة في الاتصال. سنحاول مجدداً تلقائياً.",

            "MEDIQUEUE MANAGEMENT": "إدارة MEDIQUEUE",
            "Doctor Login": "دخول الطبيب",
            "Sign in to manage your clinic queue.": "سجّل الدخول لإدارة طابور العيادة.",
            "Sign In to Dashboard": "الدخول إلى لوحة التحكم",

            "MEDIQUEUE / MANAGEMENT": "MEDIQUEUE / الإدارة",
            "Doctor Dashboard": "لوحة تحكم الطبيب",
            "Waiting patients": "المرضى المنتظرون",
            "Completed": "مكتمل",
            "Skipped": "تم تجاوزهم",
            "Loading queue status...": "جارٍ تحميل حالة الطابور...",
            "Queue is open": "الطابور مفتوح",
            "Queue is closed": "الطابور مغلق",
            "Close Queue": "إغلاق الطابور",
            "Open Queue": "فتح الطابور",
            "CURRENT CONSULTATION": "الاستشارة الحالية",
            "No patient currently": "لا يوجد مريض حالياً",
            "Waiting for the next patient": "في انتظار المريض التالي",
            "Call the next patient to begin": "استدعِ المريض التالي للبدء",
            "Call Next Patient": "استدعاء المريض التالي",
            "Complete Consultation": "إنهاء الاستشارة",
            "TODAY'S QUEUE": "طابور اليوم",
            "Waiting Patients": "المرضى المنتظرون",
            "Number": "الرقم",
            "Phone": "الهاتف",
            "Action": "الإجراء",
            "Loading patients...": "جارٍ تحميل المرضى...",
            "No patients are waiting.": "لا يوجد مرضى في الانتظار.",
            "Skip": "تجاوز",
            "Queue information refreshes automatically every 5 seconds.": "يتم تحديث معلومات الطابور تلقائياً كل 5 ثوانٍ.",
            "Connection problem. Retrying...": "مشكلة في الاتصال. إعادة المحاولة...",
            "Could not contact the server.": "تعذّر الاتصال بالخادم.",
            "Could not update queue status.": "تعذّر تحديث حالة الطابور.",
            "Are you sure you want to skip this patient?": "هل أنت متأكد أنك تريد تجاوز هذا المريض؟",
            "Are you sure you want to cancel this booking?": "هل أنت متأكد أنك تريد إلغاء هذا الحجز؟",
            "Are you sure you want to cancel your queue ticket?": "هل أنت متأكد أنك تريد إلغاء تذكرة دورك؟"
        }
    };

   
    const originalText = new WeakMap();
    const originalAttributes = new WeakMap();

    const languageSelect = document.getElementById("languageSelect");
    const globalLanguageSelect = document.getElementById("globalLanguageSelect");
    const globalSwitcher = document.getElementById("globalLanguageSwitcher");

    if (languageSelect && globalSwitcher) {
        globalSwitcher.classList.add("is-hidden");
    }

    function getSavedLanguage() {
        const saved = localStorage.getItem("mediqueue_language");
        return ["en", "fr", "ar"].includes(saved) ? saved : "en";
    }

    function translateText(text, language) {
        const cleanText = text.trim();

        if (!cleanText || language === "en") return text;

        const translated = translations[language]?.[cleanText];

        if (!translated) return text;

        const leading = text.match(/^\s*/)?.[0] || "";
        const trailing = text.match(/\s*$/)?.[0] || "";

        return leading + translated + trailing;
    }

    function translateTextNodes(language) {
        const walker = document.createTreeWalker(
            document.body,
            NodeFilter.SHOW_TEXT
        );

        let node;

        while ((node = walker.nextNode())) {
            if (!originalText.has(node)) {
                originalText.set(node, {
                    source: node.nodeValue,
                    rendered: node.nodeValue
                });
            }

            const saved = originalText.get(node);

            // Detect text changed dynamically by JavaScript
            if (node.nodeValue !== saved.rendered) {
                saved.source = node.nodeValue;
            }

            const result = translateText(saved.source, language);

            if (node.nodeValue !== result) {
                node.nodeValue = result;
            }

            saved.rendered = result;
        }
    }

    function translateAttributes(language) {
        const attributes = ["placeholder", "title", "aria-label", "value"];

        document.querySelectorAll(
            "input, button, select, a, textarea"
        ).forEach(element => {

            attributes.forEach(attribute => {
                if (!element.hasAttribute(attribute)) return;

                if (!originalAttributes.has(element)) {
                    originalAttributes.set(element, {});
                }

                const saved = originalAttributes.get(element);

                if (!(attribute in saved)) {
                    saved[attribute] = {
                        source: element.getAttribute(attribute),
                        rendered: element.getAttribute(attribute)
                    };
                }

                const item = saved[attribute];
                const current = element.getAttribute(attribute);

                if (current !== item.rendered) {
                    item.source = current;
                }

                const result = translateText(item.source, language);

                if (current !== result) {
                    element.setAttribute(attribute, result);
                }

                item.rendered = result;
            });
        });
    }

    function applyLanguage(language) {
        if (!["en", "fr", "ar"].includes(language)) {
            language = "en";
        }

        document.documentElement.lang = language;
        document.documentElement.dir =
            language === "ar" ? "rtl" : "ltr";

        document.body.classList.toggle(
            "arabic-layout",
            language === "ar"
        );

        if (languageSelect) {
            languageSelect.value = language;
        }

        if (globalLanguageSelect) {
            globalLanguageSelect.value = language;
        }

        translateTextNodes(language);
        translateAttributes(language);

        localStorage.setItem("mediqueue_language", language);

        document.dispatchEvent(
            new CustomEvent("mediqueue-language-changed", {
                detail: { language }
            })
        );
    }

    // Apply saved language
    applyLanguage(getSavedLanguage());

    // Language selectors
    [languageSelect, globalLanguageSelect].forEach(select => {
        if (!select) return;

        select.addEventListener("change", function () {
            applyLanguage(this.value);
        });
    });

    // Observe dynamically added or updated content
    const observer = new MutationObserver(() => {
        const language = getSavedLanguage();

        translateTextNodes(language);
        translateAttributes(language);
    });

    observer.observe(document.body, {
        childList: true,
        subtree: true,
        characterData: true
    });

})