"""
Saudi-Specific Phishing and Legitimate SMS Dataset
This is the competitive advantage - localized threat intelligence
"""

PHISHING_SAMPLES = [
    # Absher Impersonation (15 examples)
    {
        "text_ar": "عزيزي المستخدم، تم ايقاف حسابك في ابشر. يرجى تحديث بياناتك فورا من خلال الرابط التالي",
        "text_en": "Dear user, your Absher account has been suspended. Please update your data immediately via the link",
        "url": "https://absher-update.com/verify",
        "sender": "+966501234567",
        "indicators": ["fake_domain", "urgency", "fear_tactics", "typosquatting"]
    },
    {
        "text_ar": "تنبيه عاجل: حسابك في منصة ابشر معرض للايقاف. قم بتأكيد هويتك الان",
        "text_en": "Urgent alert: Your Absher account is at risk of suspension. Confirm your identity now",
        "url": "https://absher-sa.org/confirm",
        "sender": "+966509876543",
        "indicators": ["fake_domain", "urgency", "typosquatting", "fear_tactics"]
    },
    {
        "text_ar": "أبشر: يرجى تحديث بيانات الهوية الوطنية خلال 24 ساعة لتجنب تعليق الخدمات",
        "text_en": "Absher: Please update national ID data within 24 hours to avoid service suspension",
        "url": "https://my-absher.com/update",
        "sender": "+966551234567",
        "indicators": ["fake_domain", "deadline_pressure", "typosquatting"]
    },
    {
        "text_ar": "منصة أبشر: تم رصد محاولة دخول غير مصرح بها. تحقق من حسابك فورا",
        "text_en": "Absher Platform: Unauthorized login attempt detected. Verify your account immediately",
        "url": "https://absher.net/security",
        "sender": "+966502345678",
        "indicators": ["fake_domain", "fear_tactics", "urgency"]
    },
    {
        "text_ar": "عاجل - ابشر: انتهت صلاحية اقامتك. جدد الان لتجنب الغرامات",
        "text_en": "Urgent - Absher: Your iqama has expired. Renew now to avoid fines",
        "url": "https://absher-iqama.com/renew",
        "sender": "+966557654321",
        "indicators": ["fake_domain", "fear_tactics", "urgency", "typosquatting"]
    },
    {
        "text_ar": "ابشر: تم اكتشاف خطأ في بياناتك. يرجى التحديث خلال 6 ساعات",
        "text_en": "Absher: Error found in your data. Please update within 6 hours",
        "url": "https://update-absher.sa/fix",
        "sender": "+966503456789",
        "indicators": ["fake_domain", "deadline_pressure", "urgency"]
    },
    {
        "text_ar": "منصة ابشر الالكترونية: حسابك بحاجة الى تفعيل. اضغط هنا للتفعيل",
        "text_en": "Absher Electronic Platform: Your account needs activation. Click here to activate",
        "url": "https://activate-absher.com",
        "sender": "+966559876543",
        "indicators": ["fake_domain", "typosquatting", "unusual_request"]
    },
    {
        "text_ar": "تحذير من ابشر: سيتم حذف حسابك نهائيا اذا لم تقم بالتحديث الان",
        "text_en": "Warning from Absher: Your account will be permanently deleted if you don't update now",
        "url": "https://absher-verify.net",
        "sender": "+966501122334",
        "indicators": ["fake_domain", "extreme_urgency", "fear_tactics"]
    },
    {
        "text_ar": "ابشر - وزارة الداخلية: مطلوب تحديث بيانات جواز السفر فورا",
        "text_en": "Absher - Ministry of Interior: Passport data update required immediately",
        "url": "https://moi-absher.com/passport",
        "sender": "+966558765432",
        "indicators": ["fake_domain", "authority_impersonation", "urgency"]
    },
    {
        "text_ar": "رسالة من منصة أبشر: لديك مخالفة مرورية غير مدفوعة. ادفع الان لتجنب المضاعفة",
        "text_en": "Message from Absher: You have an unpaid traffic violation. Pay now to avoid doubling",
        "url": "https://absher-traffic.com/pay",
        "sender": "+966502233445",
        "indicators": ["fake_domain", "fear_tactics", "financial_request"]
    },
    {
        "text_ar": "ابشر: تم تعليق خدماتك مؤقتا بسبب عدم التحقق. اعد التحقق الان",
        "text_en": "Absher: Your services temporarily suspended due to lack of verification. Reverify now",
        "url": "https://verify-absher.org",
        "sender": "+966556677889",
        "indicators": ["fake_domain", "fear_tactics", "typosquatting"]
    },
    {
        "text_ar": "عاجل جدا - منصة ابشر: بياناتك الشخصية بحاجة الى تأكيد فوري",
        "text_en": "Very urgent - Absher: Your personal data needs immediate confirmation",
        "url": "https://absher-confirm.net/data",
        "sender": "+966503344556",
        "indicators": ["fake_domain", "extreme_urgency", "unusual_request"]
    },
    {
        "text_ar": "أبشر للخدمات الالكترونية: حسابك معرض للخطر. قم بتغيير كلمة المرور الان",
        "text_en": "Absher Electronic Services: Your account is at risk. Change password now",
        "url": "https://absher-security.com/change",
        "sender": "+966559988776",
        "indicators": ["fake_domain", "fear_tactics", "credential_theft"]
    },
    {
        "text_ar": "تحديث مهم من ابشر: يجب عليك اكمال البيانات الناقصة خلال 12 ساعة",
        "text_en": "Important update from Absher: You must complete missing data within 12 hours",
        "url": "https://complete-absher.com",
        "sender": "+966501234098",
        "indicators": ["fake_domain", "deadline_pressure", "urgency"]
    },
    {
        "text_ar": "منصة أبشر: تم رفض طلبك الاخير. اعد المحاولة من خلال الرابط",
        "text_en": "Absher Platform: Your last request was rejected. Try again via the link",
        "url": "https://absher-resubmit.net",
        "sender": "+966558877665",
        "indicators": ["fake_domain", "unusual_request", "typosquatting"]
    },

    # Ministry of Interior Scams (10 examples)
    {
        "text_ar": "وزارة الداخلية: لديك مخالفة جديدة بمبلغ 3000 ريال. ادفع خلال 48 ساعة لتجنب المضاعفة",
        "text_en": "Ministry of Interior: You have a new violation for 3000 SAR. Pay within 48 hours to avoid doubling",
        "url": "https://moi-violations.com/pay",
        "sender": "+966507654321",
        "indicators": ["fake_domain", "financial_threat", "deadline_pressure"]
    },
    {
        "text_ar": "تنبيه من الداخلية: صدر بحقك قرار منع سفر. راجع الرابط للاستعلام",
        "text_en": "Alert from Interior: Travel ban issued against you. Check the link for inquiry",
        "url": "https://moi-travelban.net",
        "sender": "+966509988776",
        "indicators": ["fake_domain", "fear_tactics", "authority_impersonation"]
    },
    {
        "text_ar": "وزارة الداخلية السعودية: مطلوب حضورك شخصيا لمراجعة ملفك. حدد موعد الان",
        "text_en": "Saudi Ministry of Interior: Your personal presence required to review your file. Schedule now",
        "url": "https://moi-appointment.com",
        "sender": "+966502211334",
        "indicators": ["fake_domain", "unusual_request", "authority_impersonation"]
    },
    {
        "text_ar": "عاجل - الداخلية: تم رصد مخالفة مرورية خطيرة. قد يتم سحب رخصتك",
        "text_en": "Urgent - Interior: Serious traffic violation detected. Your license may be revoked",
        "url": "https://traffic-moi.com/check",
        "sender": "+966556644332",
        "indicators": ["fake_domain", "fear_tactics", "urgency"]
    },
    {
        "text_ar": "الداخلية: انتهت صلاحية الاقامة. جدد فورا او ستواجه ترحيل",
        "text_en": "Interior: Iqama expired. Renew immediately or face deportation",
        "url": "https://iqama-renew.net",
        "sender": "+966503355667",
        "indicators": ["fake_domain", "extreme_fear", "urgency"]
    },
    {
        "text_ar": "وزارة الداخلية: تم تقديم بلاغ ضدك. اطلع على التفاصيل",
        "text_en": "Ministry of Interior: A report has been filed against you. View details",
        "url": "https://moi-reports.com/view",
        "sender": "+966559977885",
        "indicators": ["fake_domain", "fear_tactics", "authority_impersonation"]
    },
    {
        "text_ar": "تحذير من وزارة الداخلية: لديك غرامة متأخرة 5000 ريال. ادفع الان",
        "text_en": "Warning from MOI: You have an overdue fine of 5000 SAR. Pay now",
        "url": "https://moi-fines.net/payment",
        "sender": "+966501188229",
        "indicators": ["fake_domain", "financial_threat", "urgency"]
    },
    {
        "text_ar": "الداخلية السعودية: تم رفض طلب تجديد الاقامة. راجع الاسباب",
        "text_en": "Saudi Interior: Iqama renewal request rejected. Review reasons",
        "url": "https://iqama-status.com",
        "sender": "+966558866774",
        "indicators": ["fake_domain", "fear_tactics", "unusual_request"]
    },
    {
        "text_ar": "عاجل من وزارة الداخلية: مطلوب تحديث بيانات البصمة خلال 24 ساعة",
        "text_en": "Urgent from MOI: Fingerprint data update required within 24 hours",
        "url": "https://moi-biometric.com/update",
        "sender": "+966505566778",
        "indicators": ["fake_domain", "deadline_pressure", "unusual_request"]
    },
    {
        "text_ar": "وزارة الداخلية: حسابك في نظام الجوازات معلق. فعله الان",
        "text_en": "Ministry of Interior: Your account in passport system suspended. Activate now",
        "url": "https://passport-moi.net/activate",
        "sender": "+966552244668",
        "indicators": ["fake_domain", "fear_tactics", "urgency"]
    },

    # Banking & STC Pay Scams (10 examples)
    {
        "text_ar": "الراجحي: تم محاولة سحب 5000 ريال من حسابك. اوقف العملية الان",
        "text_en": "Al Rajhi: Attempt to withdraw 5000 SAR from your account. Stop the transaction now",
        "url": "https://alrajhi-security.com/stop",
        "sender": "+966507788990",
        "indicators": ["fake_domain", "financial_fear", "urgency"]
    },
    {
        "text_ar": "STC Pay: حسابك معرض للايقاف بسبب نشاط غير عادي. تحقق الان",
        "text_en": "STC Pay: Your account at risk of suspension due to unusual activity. Verify now",
        "url": "https://stcpay-verify.com",
        "sender": "+966509966774",
        "indicators": ["fake_domain", "fear_tactics", "urgency"]
    },
    {
        "text_ar": "بنك الاهلي: يرجى تحديث بيانات بطاقتك الائتمانية خلال 24 ساعة",
        "text_en": "Al Ahli Bank: Please update your credit card data within 24 hours",
        "url": "https://alahli-update.com/card",
        "sender": "+966503388665",
        "indicators": ["fake_domain", "financial_data_theft", "deadline_pressure"]
    },
    {
        "text_ar": "عاجل من STC: تم ايقاف خطك مؤقتا. ادفع الفاتورة المتأخرة",
        "text_en": "Urgent from STC: Your line temporarily suspended. Pay overdue bill",
        "url": "https://stc-billing.net/pay",
        "sender": "+966558899002",
        "indicators": ["fake_domain", "financial_threat", "urgency"]
    },
    {
        "text_ar": "بنك الرياض: تم رصد معاملة مشبوهة. الغ العملية من خلال الرابط",
        "text_en": "Riyad Bank: Suspicious transaction detected. Cancel via link",
        "url": "https://riyadbank-security.com",
        "sender": "+966502255883",
        "indicators": ["fake_domain", "fear_tactics", "credential_theft"]
    },
    {
        "text_ar": "STC Pay: لديك مبلغ 1500 ريال معلق. اكمل التحقق لاستلامه",
        "text_en": "STC Pay: You have 1500 SAR pending. Complete verification to receive it",
        "url": "https://stcpay-rewards.com/claim",
        "sender": "+966556633772",
        "indicators": ["fake_domain", "too_good_to_be_true", "credential_theft"]
    },
    {
        "text_ar": "بنك ساب: انتهت صلاحية بطاقة الصراف الالي. جدد بياناتك",
        "text_en": "SAB Bank: ATM card expired. Renew your data",
        "url": "https://sabb-renew.com",
        "sender": "+966509977446",
        "indicators": ["fake_domain", "financial_data_theft", "urgency"]
    },
    {
        "text_ar": "STC: فاتورتك الشهرية 850 ريال متأخرة. ادفع الان لتجنب قطع الخدمة",
        "text_en": "STC: Your monthly bill of 850 SAR is overdue. Pay now to avoid service disconnection",
        "url": "https://stc-pay-bill.net",
        "sender": "+966503366885",
        "indicators": ["fake_domain", "financial_threat", "urgency"]
    },
    {
        "text_ar": "الانماء: تم قفل حسابك البنكي لأسباب امنية. اعد التفعيل",
        "text_en": "Alinma: Your bank account locked for security reasons. Reactivate",
        "url": "https://alinma-unlock.com",
        "sender": "+966558844669",
        "indicators": ["fake_domain", "fear_tactics", "credential_theft"]
    },
    {
        "text_ar": "موبايلي: لديك عرض خاص - احصل على 100 ريال رصيد مجاني. اضغط هنا",
        "text_en": "Mobily: Special offer - Get 100 SAR free credit. Click here",
        "url": "https://mobily-offers.com/free",
        "sender": "+966507799334",
        "indicators": ["fake_domain", "too_good_to_be_true", "credential_theft"]
    },

    # General Government Scams (10 examples)
    {
        "text_ar": "الهيئة العامة للزكاة والدخل: عليك ضريبة متأخرة 2000 ريال. سدد فورا",
        "text_en": "ZATCA: You owe 2000 SAR in overdue tax. Pay immediately",
        "url": "https://zatca-payment.com",
        "sender": "+966502299447",
        "indicators": ["fake_domain", "financial_threat", "authority_impersonation"]
    },
    {
        "text_ar": "وزارة الصحة: مطلوب منك اجراء فحص كورونا اجباري. احجز موعد",
        "text_en": "Ministry of Health: Mandatory COVID test required. Book appointment",
        "url": "https://moh-covid.com/book",
        "sender": "+966559988223",
        "indicators": ["fake_domain", "fear_tactics", "urgency"]
    },
    {
        "text_ar": "هيئة الاتصالات: سيتم قطع خدمة الانترنت عنك لعدم التسجيل. سجل الان",
        "text_en": "Communications Authority: Internet service will be disconnected for non-registration. Register now",
        "url": "https://citc-register.net",
        "sender": "+966503377664",
        "indicators": ["fake_domain", "fear_tactics", "urgency"]
    },
    {
        "text_ar": "وزارة العدل: صدر حكم قضائي بحقك. اطلع على التفاصيل",
        "text_en": "Ministry of Justice: Court ruling issued against you. View details",
        "url": "https://moj-cases.com/view",
        "sender": "+966558866992",
        "indicators": ["fake_domain", "extreme_fear", "authority_impersonation"]
    },
    {
        "text_ar": "مكتب العمل: تم الغاء اقامة عاملك. راجع الاسباب فورا",
        "text_en": "Labor Office: Your worker's iqama cancelled. Review reasons immediately",
        "url": "https://mol-iqama.com",
        "sender": "+966507733885",
        "indicators": ["fake_domain", "fear_tactics", "urgency"]
    },
    {
        "text_ar": "هيئة الزكاة: مطلوب تقديم اقرارك الضريبي خلال 48 ساعة او ستواجه غرامة",
        "text_en": "Zakat Authority: Tax return submission required within 48 hours or face fine",
        "url": "https://zakat-declaration.net",
        "sender": "+966509944772",
        "indicators": ["fake_domain", "financial_threat", "deadline_pressure"]
    },
    {
        "text_ar": "الجوازات السعودية: تم رفض طلب التأشيرة. ادفع رسوم اعادة المعالجة",
        "text_en": "Saudi Passports: Visa application rejected. Pay reprocessing fees",
        "url": "https://visa-reprocess.com",
        "sender": "+966502266883",
        "indicators": ["fake_domain", "financial_request", "fear_tactics"]
    },
    {
        "text_ar": "وزارة التعليم: يجب عليك تحديث بيانات شهادتك الجامعية",
        "text_en": "Ministry of Education: You must update your university certificate data",
        "url": "https://moe-certificates.com/update",
        "sender": "+966556699447",
        "indicators": ["fake_domain", "unusual_request", "authority_impersonation"]
    },
    {
        "text_ar": "هيئة النقل: لديك مخالفة ساهر بمبلغ 1500 ريال. ادفع لتجنب المضاعفة",
        "text_en": "Transport Authority: You have Saher violation for 1500 SAR. Pay to avoid doubling",
        "url": "https://saher-fines.net",
        "sender": "+966503355994",
        "indicators": ["fake_domain", "financial_threat", "urgency"]
    },
    {
        "text_ar": "الجمارك السعودية: طرد بريدي بإسمك محتجز. ادفع رسوم الجمارك للافراج",
        "text_en": "Saudi Customs: Package in your name held. Pay customs fees to release",
        "url": "https://customs-release.com/pay",
        "sender": "+966558822776",
        "indicators": ["fake_domain", "financial_request", "urgency"]
    },

    # COVID/Hajj/Umrah Scams (5 examples)
    {
        "text_ar": "وزارة الحج والعمرة: تم قبول طلبك للعمرة. ادفع رسوم التصريح الان",
        "text_en": "Ministry of Hajj: Your Umrah application approved. Pay permit fees now",
        "url": "https://umrah-permits.com/pay",
        "sender": "+966509955883",
        "indicators": ["fake_domain", "financial_request", "urgency"]
    },
    {
        "text_ar": "تطبيق توكلنا: يجب عليك تحديث بيانات اللقاح خلال 24 ساعة",
        "text_en": "Tawakkalna App: You must update vaccine data within 24 hours",
        "url": "https://tawakkalna-update.com",
        "sender": "+966502288664",
        "indicators": ["fake_domain", "deadline_pressure", "fear_tactics"]
    },
    {
        "text_ar": "وزارة الصحة: نتيجة فحص كورونا ايجابية. راجع التفاصيل",
        "text_en": "Ministry of Health: COVID test result positive. Review details",
        "url": "https://moh-results.com/view",
        "sender": "+966556677994",
        "indicators": ["fake_domain", "extreme_fear", "urgency"]
    },
    {
        "text_ar": "الحج والعمرة: لديك فرصة للحج هذا العام. سجل الان قبل انتهاء المقاعد",
        "text_en": "Hajj Ministry: You have Hajj opportunity this year. Register now before seats end",
        "url": "https://hajj-registration.net",
        "sender": "+966503399775",
        "indicators": ["fake_domain", "urgency", "too_good_to_be_true"]
    },
    {
        "text_ar": "توكلنا: تم ايقاف حالتك الصحية. حدث بياناتك للدخول للاماكن العامة",
        "text_en": "Tawakkalna: Your health status suspended. Update data to enter public places",
        "url": "https://tawakkalna-health.com",
        "sender": "+966558844992",
        "indicators": ["fake_domain", "fear_tactics", "urgency"]
    },

    # PHONE-ONLY PHISHING (100+ examples) - NO URL
    # Banking Threats with Phone Numbers (30 examples)
    {"text_ar": "عاجل: سيتم حظر حسابك البنكي خلال 24 ساعة. اتصل فورا 0501234567", "text_en": "Urgent: Your bank account will be blocked within 24 hours. Call immediately 0501234567", "url": None, "sender": None, "indicators": ["phone_only", "urgency", "fear_tactics"]},
    {"text_ar": "البنك الاهلي: تم رصد عملية مشبوهة. برجاء التواصل 0509876543", "text_en": "Al Rajhi Bank: Suspicious transaction detected. Please contact 0509876543", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "تنبيه بنكي: بطاقتك الائتمانية ستوقف خلال ساعة اتصل 0551234567", "text_en": "Banking alert: Your credit card will be suspended within an hour call 0551234567", "url": None, "sender": None, "indicators": ["phone_only", "extreme_urgency", "fear_tactics"]},
    {"text_ar": "سيتم تجميد رصيدك البنكي. اتصل بالدعم الفني 0502345678", "text_en": "Your bank balance will be frozen. Call technical support 0502345678", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "البنك السعودي الفرنسي: حسابك معرض للايقاف. تواصل معنا 0558765432", "text_en": "Banque Saudi Fransi: Your account at risk of suspension. Contact us 0558765432", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "عملية سحب كبيرة من حسابك. اذا لم تكن انت اتصل فورا 0503456789", "text_en": "Large withdrawal from your account. If not you call immediately 0503456789", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics", "urgency"]},
    {"text_ar": "تم ايقاف بطاقة الصراف الآلي الخاصة بك. للتفعيل اتصل 0559876543", "text_en": "Your ATM card has been suspended. To activate call 0559876543", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "البنك العربي الوطني: يرجى تحديث بياناتك عبر الاتصال 0501122334", "text_en": "Arab National Bank: Please update your data by calling 0501122334", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "حسابك البنكي سيغلق نهائيا خلال 12 ساعة. اتصل 0558765432", "text_en": "Your bank account will close permanently within 12 hours. Call 0558765432", "url": None, "sender": None, "indicators": ["phone_only", "extreme_urgency", "fear_tactics"]},
    {"text_ar": "تم رفض معاملتك المصرفية. للاستفسار اتصل 0502233445", "text_en": "Your banking transaction rejected. For inquiry call 0502233445", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "بطاقتك منتهية الصلاحية. جدد الان عبر 0557654321", "text_en": "Your card expired. Renew now via 0557654321", "url": None, "sender": None, "indicators": ["phone_only", "urgency"]},
    {"text_ar": "حسابك تحت المراجعة الامنية. تواصل مع الفريق 0503344556", "text_en": "Your account under security review. Contact team 0503344556", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "البنك السعودي للاستثمار: عملية غير مصرح بها. اتصل 0556677889", "text_en": "Saudi Investment Bank: Unauthorized transaction. Call 0556677889", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "تم اختراق حسابك البنكي. غير كلمة المرور عبر 0509988776", "text_en": "Your bank account hacked. Change password via 0509988776", "url": None, "sender": None, "indicators": ["phone_only", "extreme_fear", "urgency"]},
    {"text_ar": "رصيدك مهدد بالخطر. اتصل بالامان البنكي 0551122334", "text_en": "Your balance at risk. Call bank security 0551122334", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "مصرف الراجحي: معاملة مشبوهة بمبلغ 5000 ريال. اتصل 0505544332", "text_en": "Al Rajhi Bank: Suspicious transaction of 5000 SAR. Call 0505544332", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "بطاقتك الائتمانية تم استخدامها في الخارج. اتصل فورا 0558899776", "text_en": "Your credit card used abroad. Call immediately 0558899776", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics", "urgency"]},
    {"text_ar": "حسابك البنكي يحتاج تأكيد. اتصل بخدمة العملاء 0502211334", "text_en": "Your bank account needs confirmation. Call customer service 0502211334", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "تم تعليق خدمات البنك الالكتروني. للتفعيل 0556688997", "text_en": "E-banking services suspended. To activate 0556688997", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "البنك الاهلي: قرض شخصي معتمد باسمك. للاستفسار 0509977884", "text_en": "National Bank: Personal loan approved in your name. For inquiry 0509977884", "url": None, "sender": None, "indicators": ["phone_only", "unusual_claim"]},
    {"text_ar": "رسالة من البنك: حسابك بحاجة تحديث عاجل. اتصل 0551144228", "text_en": "Bank message: Your account needs urgent update. Call 0551144228", "url": None, "sender": None, "indicators": ["phone_only", "urgency"]},
    {"text_ar": "تنبيه امني: محاولة دخول غير مصرح بها لحسابك. اتصل 0503366448", "text_en": "Security alert: Unauthorized login attempt to your account. Call 0503366448", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "بنك الرياض: بطاقتك موقوفة مؤقتا. للتفعيل اتصل 0558822114", "text_en": "Riyad Bank: Your card temporarily suspended. To activate call 0558822114", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "حسابك البنكي تحت التحقيق. برجاء الاتصال 0506655443", "text_en": "Your bank account under investigation. Please call 0506655443", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "سيتم حذف حسابك البنكي نهائيا. اتصل الان 0559944332", "text_en": "Your bank account will be deleted permanently. Call now 0559944332", "url": None, "sender": None, "indicators": ["phone_only", "extreme_fear", "urgency"]},
    {"text_ar": "البنك السعودي البريطاني: تحديث مطلوب. اتصل 0502277665", "text_en": "SABB: Update required. Call 0502277665", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "رصيدك تجاوز الحد المسموح. اتصل بالدعم 0558833229", "text_en": "Your balance exceeded limit. Call support 0558833229", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "مصرف الانماء: حسابك يحتاج مراجعة. تواصل 0505599331", "text_en": "Alinma Bank: Your account needs review. Contact 0505599331", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "بطاقة مدى الخاصة بك ستنتهي قريبا. جدد عبر 0557722881", "text_en": "Your mada card will expire soon. Renew via 0557722881", "url": None, "sender": None, "indicators": ["phone_only", "deadline_pressure"]},
    {"text_ar": "تم ايقاف التحويلات من حسابك. اتصل 0503311447", "text_en": "Transfers from your account suspended. Call 0503311447", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},

    # Government Service Threats with Phone Numbers (25 examples)
    {"text_ar": "وزارة الداخلية: مطلوب مراجعة بياناتك. اتصل 0501234560", "text_en": "Ministry of Interior: Review of your data required. Call 0501234560", "url": None, "sender": None, "indicators": ["phone_only", "authority_impersonation"]},
    {"text_ar": "ابشر: حسابك معرض للايقاف. اتصل بالدعم 0509876540", "text_en": "Absher: Your account at risk of suspension. Call support 0509876540", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "اقامتك منتهية. جدد الان عبر الاتصال 0551234560", "text_en": "Your iqama expired. Renew now by calling 0551234560", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics", "urgency"]},
    {"text_ar": "مخالفة مرورية جديدة. للاستفسار اتصل 0502345670", "text_en": "New traffic violation. For inquiry call 0502345670", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "وزارة العدل: قضية مرفوعة باسمك. تواصل 0558765430", "text_en": "Ministry of Justice: Case filed in your name. Contact 0558765430", "url": None, "sender": None, "indicators": ["phone_only", "extreme_fear"]},
    {"text_ar": "جوازك منتهي الصلاحية. جدد عبر 0503456780", "text_en": "Your passport expired. Renew via 0503456780", "url": None, "sender": None, "indicators": ["phone_only", "deadline_pressure"]},
    {"text_ar": "هويتك الوطنية تحتاج تحديث عاجل. اتصل 0559876540", "text_en": "Your national ID needs urgent update. Call 0559876540", "url": None, "sender": None, "indicators": ["phone_only", "urgency"]},
    {"text_ar": "الجوازات: تأشيرتك ملغاة. للاستفسار 0501122330", "text_en": "Passport Office: Your visa cancelled. For inquiry 0501122330", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "منصة ابشر: خدماتك موقوفة. اتصل 0558765430", "text_en": "Absher Platform: Your services suspended. Call 0558765430", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "المرور: غرامات غير مدفوعة باسمك. اتصل 0502233440", "text_en": "Traffic Dept: Unpaid fines in your name. Call 0502233440", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "وزارة الصحة: موعد التطعيم الاجباري. اتصل 0557654320", "text_en": "Ministry of Health: Mandatory vaccination appointment. Call 0557654320", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "ابشر: رخصتك ستلغى خلال اسبوع. جدد عبر 0503344550", "text_en": "Absher: Your license will be cancelled within a week. Renew via 0503344550", "url": None, "sender": None, "indicators": ["phone_only", "deadline_pressure"]},
    {"text_ar": "الاحوال المدنية: بياناتك غير صحيحة. صححها عبر 0556677880", "text_en": "Civil Affairs: Your data incorrect. Correct via 0556677880", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "وزارة العمل: مطلوب تحديث بيانات العمل. اتصل 0509988770", "text_en": "Ministry of Labor: Work data update required. Call 0509988770", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "سجلك المروري به مخالفات. ادفع عبر 0551122330", "text_en": "Your traffic record has violations. Pay via 0551122330", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "منصة ناجز: قضية قانونية باسمك. اتصل 0505544330", "text_en": "Najiz Platform: Legal case in your name. Call 0505544330", "url": None, "sender": None, "indicators": ["phone_only", "extreme_fear"]},
    {"text_ar": "هيئة الزكاة: مطالبة ضريبية غير مدفوعة. اتصل 0558899770", "text_en": "Zakat Authority: Unpaid tax claim. Call 0558899770", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "وزارة التجارة: شكوى مسجلة ضدك. تواصل 0502211330", "text_en": "Ministry of Commerce: Complaint filed against you. Contact 0502211330", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "الجمارك: طرد محتجز باسمك. اتصل 0556688990", "text_en": "Customs: Package held in your name. Call 0556688990", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "ابشر: بيانات جواز سفرك ناقصة. حدث عبر 0509977880", "text_en": "Absher: Your passport data incomplete. Update via 0509977880", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "هيئة الاتصالات: رقمك سيلغى. حافظ عليه عبر 0551144220", "text_en": "Communications Authority: Your number will be cancelled. Keep it via 0551144220", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "وزارة الاسكان: طلبك مرفوض. راجع القرار عبر 0503366440", "text_en": "Housing Ministry: Your request rejected. Review decision via 0503366440", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "الهيئة العامة للنقل: رخصة القيادة ستوقف. اتصل 0558822110", "text_en": "Transport Authority: Driving license will be suspended. Call 0558822110", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "وزارة التعليم: وثيقتك تحتاج مصادقة. اتصل 0506655440", "text_en": "Ministry of Education: Your document needs authentication. Call 0506655440", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "الاحوال: تحديث بيانات العائلة مطلوب. اتصل 0559944330", "text_en": "Civil Status: Family data update required. Call 0559944330", "url": None, "sender": None, "indicators": ["phone_only"]},

    # Prize/Lottery Scams with Phone Numbers (20 examples)
    {"text_ar": "مبروك! فزت بجائزة 50000 ريال. اتصل لاستلام الجائزة 0501234561", "text_en": "Congratulations! You won 50000 SAR prize. Call to claim 0501234561", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "stc: انت الفائز بسيارة لكزس 2024. اتصل 0509876541", "text_en": "stc: You're the winner of Lexus 2024. Call 0509876541", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "مسابقة موبايلي: فزت بايفون 15 برو. استلم عبر 0551234561", "text_en": "Mobily Contest: You won iPhone 15 Pro. Collect via 0551234561", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "جائزتك النقدية جاهزة: 100000 ريال. اتصل 0502345671", "text_en": "Your cash prize ready: 100000 SAR. Call 0502345671", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "زين: فزت برحلة للمالديف مجانا. اتصل 0558765431", "text_en": "Zain: You won free Maldives trip. Call 0558765431", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "مبروك الفوز بشقة في الرياض. اتصل 0503456781", "text_en": "Congratulations on winning apartment in Riyadh. Call 0503456781", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "جائزة اليانصيب: مليون ريال باسمك. اتصل 0559876541", "text_en": "Lottery prize: One million SAR in your name. Call 0559876541", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "امازون السعودية: فزت بقسيمة 10000 ريال. اتصل 0501122331", "text_en": "Amazon Saudi: You won 10000 SAR voucher. Call 0501122331", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "مسابقة الرياض موسم: فزت بباقة VIP. اتصل 0558765431", "text_en": "Riyadh Season Contest: You won VIP package. Call 0558765431", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "هيونداي: فزت بسيارة جديدة. استلم عبر 0502233441", "text_en": "Hyundai: You won new car. Collect via 0502233441", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "مبروك! انت المشترك رقم مليون. اتصل للجائزة 0557654321", "text_en": "Congrats! You're subscriber number one million. Call for prize 0557654321", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "جوجل: فزت بهاتف بكسل 8. اتصل 0503344551", "text_en": "Google: You won Pixel 8 phone. Call 0503344551", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "مسابقة جرير: فزت بلابتوب ماك بوك. اتصل 0556677881", "text_en": "Jarir Contest: You won MacBook laptop. Call 0556677881", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "جائزة ذهبية قيمتها 200000 ريال. اتصل 0509988771", "text_en": "Gold prize worth 200000 SAR. Call 0509988771", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "مبروك فوزك بعمرة مجانية لشخصين. اتصل 0551122331", "text_en": "Congrats on winning free Umrah for two. Call 0551122331", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "سامسونج: فزت بتلفزيون 75 بوصة. اتصل 0505544331", "text_en": "Samsung: You won 75 inch TV. Call 0505544331", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "فزت بباقة سفر شاملة لاوروبا. اتصل 0558899771", "text_en": "You won complete Europe travel package. Call 0558899771", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "نون: جائزتك 50000 ريال جاهزة. اتصل 0502211331", "text_en": "Noon: Your 50000 SAR prize ready. Call 0502211331", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "مبروك! فزت بدراجة نارية هارلي. اتصل 0556688991", "text_en": "Congrats! You won Harley motorcycle. Call 0556688991", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},
    {"text_ar": "يانصيب دبي: فزت بمليوني درهم. اتصل 0509977881", "text_en": "Dubai Lottery: You won 2 million dirhams. Call 0509977881", "url": None, "sender": None, "indicators": ["phone_only", "too_good_to_be_true"]},

    # Urgency + Contact Request (15 examples)
    {"text_ar": "عاجل جدا: مطلوب تواصل فوري. اتصل 0501234562", "text_en": "Very urgent: Immediate contact required. Call 0501234562", "url": None, "sender": None, "indicators": ["phone_only", "extreme_urgency"]},
    {"text_ar": "مهم وعاجل: اتصل خلال ساعة 0509876542", "text_en": "Important and urgent: Call within an hour 0509876542", "url": None, "sender": None, "indicators": ["phone_only", "extreme_urgency"]},
    {"text_ar": "انتبه: امر مهم يخصك. اتصل حالا 0551234562", "text_en": "Attention: Important matter concerns you. Call now 0551234562", "url": None, "sender": None, "indicators": ["phone_only", "urgency"]},
    {"text_ar": "عاجل: تواصل معنا قبل انتهاء الوقت 0502345672", "text_en": "Urgent: Contact us before time runs out 0502345672", "url": None, "sender": None, "indicators": ["phone_only", "extreme_urgency"]},
    {"text_ar": "مهلة اخيرة: اتصل الان او سيفوتك الامر 0558765432", "text_en": "Final deadline: Call now or you'll miss it 0558765432", "url": None, "sender": None, "indicators": ["phone_only", "deadline_pressure"]},
    {"text_ar": "فرصة اخيرة: 24 ساعة فقط. اتصل 0503456782", "text_en": "Last chance: Only 24 hours. Call 0503456782", "url": None, "sender": None, "indicators": ["phone_only", "deadline_pressure"]},
    {"text_ar": "طلب عاجل: تواصل فورا 0559876542", "text_en": "Urgent request: Contact immediately 0559876542", "url": None, "sender": None, "indicators": ["phone_only", "urgency"]},
    {"text_ar": "وقت محدود: اتصل خلال ساعتين 0501122332", "text_en": "Limited time: Call within two hours 0501122332", "url": None, "sender": None, "indicators": ["phone_only", "deadline_pressure"]},
    {"text_ar": "عرض ينتهي قريبا. اتصل حالا 0558765432", "text_en": "Offer ending soon. Call now 0558765432", "url": None, "sender": None, "indicators": ["phone_only", "urgency"]},
    {"text_ar": "مستعجل: يرجى الاتصال فورا 0502233442", "text_en": "Urgent: Please call immediately 0502233442", "url": None, "sender": None, "indicators": ["phone_only", "urgency"]},
    {"text_ar": "اخر فرصة: اتصل الان 0557654322", "text_en": "Last opportunity: Call now 0557654322", "url": None, "sender": None, "indicators": ["phone_only", "deadline_pressure"]},
    {"text_ar": "مهلة قصيرة: تواصل خلال ساعة 0503344552", "text_en": "Short deadline: Contact within an hour 0503344552", "url": None, "sender": None, "indicators": ["phone_only", "deadline_pressure"]},
    {"text_ar": "عرض محدود: اتصل قبل منتصف الليل 0556677882", "text_en": "Limited offer: Call before midnight 0556677882", "url": None, "sender": None, "indicators": ["phone_only", "deadline_pressure"]},
    {"text_ar": "مستعجل ومهم: اتصل فورا 0509988772", "text_en": "Urgent and important: Call immediately 0509988772", "url": None, "sender": None, "indicators": ["phone_only", "extreme_urgency"]},
    {"text_ar": "فرصة لن تتكرر: اتصل الان 0551122332", "text_en": "Once in a lifetime chance: Call now 0551122332", "url": None, "sender": None, "indicators": ["phone_only", "urgency"]},

    # Mixed Patterns (10 examples)
    {"text_ar": "تم حظر حسابك برجاء التواصل مع الرقم التالي 0505544332", "text_en": "Your account blocked please contact number 0505544332", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "مشكلة في حسابك. حلها عبر الاتصال 0558899772", "text_en": "Problem with your account. Solve via calling 0558899772", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "تحذير: نشاط مشبوه في حسابك. اتصل 0502211332", "text_en": "Warning: Suspicious activity in your account. Call 0502211332", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "رسالة مهمة: يرجى الاتصال 0556688992", "text_en": "Important message: Please call 0556688992", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "تأكيد مطلوب. اتصل بنا 0509977882", "text_en": "Confirmation required. Call us 0509977882", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "معلوماتك غير مكتملة. اكملها عبر 0551144222", "text_en": "Your information incomplete. Complete via 0551144222", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "طلبك قيد المراجعة. استفسر عبر 0503366442", "text_en": "Your request under review. Inquire via 0503366442", "url": None, "sender": None, "indicators": ["phone_only"]},
    {"text_ar": "خدمتك معطلة. فعلها عبر 0558822112", "text_en": "Your service disabled. Activate via 0558822112", "url": None, "sender": None, "indicators": ["phone_only", "fear_tactics"]},
    {"text_ar": "اشتراكك سينتهي قريبا. جدد عبر 0506655442", "text_en": "Your subscription ending soon. Renew via 0506655442", "url": None, "sender": None, "indicators": ["phone_only", "deadline_pressure"]},
    {"text_ar": "رسالة عاجلة: اتصل بالدعم 0559944332", "text_en": "Urgent message: Call support 0559944332", "url": None, "sender": None, "indicators": ["phone_only", "urgency"]}
]

LEGITIMATE_SAMPLES = [
    # Real Absher Messages
    {
        "text_ar": "منصة أبشر: تم تجديد هويتك الوطنية بنجاح. رقم الطلب: 123456",
        "text_en": "Absher Platform: Your national ID renewed successfully. Request number: 123456",
        "url": "https://absher.sa",
        "sender": "Absher"
    },
    {
        "text_ar": "أبشر: تم اصدار رخصة القيادة. يمكنك استلامها من اقرب مركز",
        "text_en": "Absher: Driver's license issued. You can collect it from nearest center",
        "url": "https://www.absher.sa",
        "sender": "Absher"
    },
    {
        "text_ar": "منصة ابشر: موعدك لتجديد الاقامة يوم الاحد 10 صباحا",
        "text_en": "Absher Platform: Your iqama renewal appointment is Sunday 10 AM",
        "url": "https://absher.sa/appointments",
        "sender": "Absher"
    },
    {
        "text_ar": "أبشر: تم استلام طلبك رقم 789012. سيتم معالجته خلال يومين",
        "text_en": "Absher: Request 789012 received. Will be processed within two days",
        "url": "https://my.absher.sa",
        "sender": "Absher"
    },
    {
        "text_ar": "منصة أبشر: يمكنك الان الاستعلام عن خدماتك من خلال التطبيق",
        "text_en": "Absher Platform: You can now inquire about services via the app",
        "url": "https://absher.sa/app",
        "sender": "Absher"
    },

    # Real MOI Messages
    {
        "text_ar": "وزارة الداخلية: تم تجديد اقامتك. رقم الاقامة: 2123456789",
        "text_en": "Ministry of Interior: Your iqama renewed. Iqama number: 2123456789",
        "url": "https://www.moi.gov.sa",
        "sender": "MOI"
    },
    {
        "text_ar": "الداخلية: تذكير بموعد تجديد جواز السفر يوم الخميس",
        "text_en": "Interior: Reminder of passport renewal appointment on Thursday",
        "url": "https://www.moi.gov.sa/services",
        "sender": "MOI"
    },
    {
        "text_ar": "وزارة الداخلية: طلب الزيارة العائلية قيد المراجعة",
        "text_en": "Ministry of Interior: Family visit request under review",
        "url": "https://moi.gov.sa",
        "sender": "MOI"
    },

    # Real Banking Messages
    {
        "text_ar": "الراجحي: تم ايداع مبلغ 5000 ريال في حسابك. الرصيد: 12000 ريال",
        "text_en": "Al Rajhi: 5000 SAR deposited to your account. Balance: 12000 SAR",
        "url": None,
        "sender": "AlRajhi"
    },
    {
        "text_ar": "الاهلي: تم سحب مبلغ 250 ريال من حسابك. الرصيد المتبقي: 8750 ريال",
        "text_en": "Al Ahli: 250 SAR withdrawn from your account. Remaining balance: 8750 SAR",
        "url": None,
        "sender": "AlAhli"
    },
    {
        "text_ar": "STC Pay: تم استلام تحويل بمبلغ 300 ريال من احمد",
        "text_en": "STC Pay: Transfer of 300 SAR received from Ahmad",
        "url": None,
        "sender": "STCPay"
    },

    # Real Telecom Messages
    {
        "text_ar": "STC: رصيدك الحالي 50 ريال. لشحن الرصيد اطلب *155*",
        "text_en": "STC: Your current balance is 50 SAR. To recharge dial *155*",
        "url": None,
        "sender": "STC"
    },
    {
        "text_ar": "موبايلي: باقتك الشهرية ستنتهي بعد 3 ايام. جدد الان",
        "text_en": "Mobily: Your monthly package expires in 3 days. Renew now",
        "url": "https://www.mobily.com.sa",
        "sender": "Mobily"
    },
    {
        "text_ar": "زين: شكرا لاستخدامك خدماتنا. رصيدك 75 ريال",
        "text_en": "Zain: Thank you for using our services. Your balance is 75 SAR",
        "url": None,
        "sender": "Zain"
    },

    # Real Government Services
    {
        "text_ar": "وزارة الصحة: تم حجز موعدك للفحص الدوري يوم السبت 9 صباحا",
        "text_en": "Ministry of Health: Your checkup appointment booked for Saturday 9 AM",
        "url": "https://www.moh.gov.sa",
        "sender": "MOH"
    },
    {
        "text_ar": "توكلنا: حالتك الصحية: محصن. صالحة حتى: 2025-06-15",
        "text_en": "Tawakkalna: Your health status: Immunized. Valid until: 2025-06-15",
        "url": None,
        "sender": "Tawakkalna"
    },
    {
        "text_ar": "هيئة الزكاة: تم استلام اقرارك الضريبي. رقم المرجع: ZAT456789",
        "text_en": "Zakat Authority: Tax return received. Reference: ZAT456789",
        "url": "https://zatca.gov.sa",
        "sender": "ZATCA"
    },
    {
        "text_ar": "الجوازات: تأشيرة الزيارة جاهزة. رقم التأشيرة: V987654321",
        "text_en": "Passports: Visit visa ready. Visa number: V987654321",
        "url": "https://www.gdp.gov.sa",
        "sender": "Passports"
    },
    {
        "text_ar": "وزارة العدل: موعد جلستك القضائية يوم الاثنين الساعة 10 صباحا",
        "text_en": "Ministry of Justice: Your court session Monday at 10 AM",
        "url": "https://www.moj.gov.sa",
        "sender": "MOJ"
    },
    {
        "text_ar": "نفاذ الوطني: تم ارسال رمز التحقق: 123456",
        "text_en": "Nafath: Verification code sent: 123456",
        "url": None,
        "sender": "Nafath"
    }
]

# Official Saudi Government Domains (Whitelist)
OFFICIAL_DOMAINS = [
    # Absher Platform
    "absher.sa",
    "www.absher.sa",
    "my.absher.sa",
    "mobile.absher.sa",
    "services.absher.sa",
    "api.absher.sa",

    # Ministry of Interior
    "moi.gov.sa",
    "www.moi.gov.sa",
    "services.moi.gov.sa",

    # Zakat, Tax and Customs Authority
    "zatca.gov.sa",
    "www.zatca.gov.sa",
    "gazt.gov.sa",  # Old name
    "www.gazt.gov.sa",

    # Ministry of Health
    "moh.gov.sa",
    "www.moh.gov.sa",

    # Ministry of Justice
    "moj.gov.sa",
    "www.moj.gov.sa",
    "najiz.sa",  # MOJ services
    "www.najiz.sa",

    # Ministry of Labor
    "mol.gov.sa",
    "www.mol.gov.sa",
    "hrsd.gov.sa",  # New name
    "www.hrsd.gov.sa",

    # General Directorate of Passports
    "gdp.gov.sa",
    "www.gdp.gov.sa",
    "enjaz.gov.sa",
    "www.enjaz.gov.sa",

    # Communications Authority
    "citc.gov.sa",
    "www.citc.gov.sa",

    # National Information Center
    "nic.sa",
    "www.nic.sa",

    # Saudi Government Portal
    "sa.gov.sa",
    "www.sa.gov.sa",
    "my.gov.sa",

    # Other Official Platforms
    "tawakkalna.sdaia.gov.sa",  # Tawakkalna
    "nafath.sa",  # Nafath authentication
    "www.nafath.sa",
    "saudipost.com.sa",  # Saudi Post
    "www.saudipost.com.sa",

    # Banks (Major Saudi Banks)
    "alrajhibank.com.sa",
    "www.alrajhibank.com.sa",
    "alahli.com",
    "www.alahli.com",
    "riyadbank.com",
    "www.riyadbank.com",
    "alinma.com",
    "www.alinma.com",
    "sabb.com",
    "www.sabb.com",

    # Telecom
    "stc.com.sa",
    "www.stc.com.sa",
    "mobily.com.sa",
    "www.mobily.com.sa",
    "zain.sa",
    "www.zain.sa"
]

# Official Sender Numbers/Names (Whitelist)
OFFICIAL_SENDERS = [
    # Government Services
    "Absher", "ABSHER", "ابشر",
    "MOI", "الداخلية",
    "ZATCA", "الزكاة",
    "MOH", "الصحة",
    "Tawakkalna", "توكلنا",
    "Nafath", "نفاذ",
    "HRSD", "الموارد",

    # Banks
    "AlRajhi", "الراجحي",
    "AlAhli", "الاهلي",
    "Riyad Bank", "بنك الرياض",
    "Alinma", "الانماء",
    "SABB", "ساب",

    # Telecom
    "STC", "stc", "الاتصالات",
    "Mobily", "موبايلي",
    "Zain", "زين",

    # Official Short Codes (typically 4-5 digits)
    "900", "990", "992", "993", "997",  # Government short codes
]

# Suspicious Phone Contact Phrases (asking user to call/contact)
CONTACT_REQUEST_PHRASES = [
    "اتصل على", "تواصل مع", "راسلنا على", "اتصل بنا",
    "للتواصل", "للاستفسار اتصل", "ارسل رسالة",
    "contact us", "call us", "reach us", "message us"
]

# Arabic Urgency and Threat Words
URGENCY_WORDS_HIGH = [
    "عاجل", "فوري", "حالا", "الآن", "مستعجل", "فورا", "سريع", "خلال ساعات", "الان"
]

URGENCY_WORDS_MEDIUM = [
    "يرجى", "مطلوب", "ضروري", "هام", "مهم", "انتباه", "تنبيه"
]

FEAR_WORDS = [
    "ايقاف", "تعليق", "غرامة", "مخالفة", "تحذير", "خطر", "حذف", "الغاء",
    "منع", "سحب", "قفل", "حظر", "ترحيل", "مضاعفة", "عقوبة", "معرض", "تهديد"
]

FINANCIAL_THREAT_WORDS = [
    "ادفع", "سدد", "رسوم", "غرامة", "مبلغ", "ريال", "دفع", "تسديد", "متأخر"
]

CREDENTIAL_REQUEST_WORDS = [
    "تحديث", "تأكيد", "تحقق", "ادخل", "كلمة المرور", "البيانات", "المعلومات",
    "الهوية", "اعد التفعيل", "جدد"
]
