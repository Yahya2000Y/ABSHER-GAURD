"""
Extended Legitimate Message Test Suite
Tests broader range of real-world safe contexts

Categories tested:
1. Condolence messages (multiple variations)
2. Personal contact sharing
3. Delivery/logistics notifications
4. Internal team announcements
5. Appointment reminders
6. Event invitations
7. Information requests
8. Customer service messages
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from analysis_engine import AbsherGuardAnalyzer

# Extended test cases for legitimate messages with phone numbers
EXTENDED_LEGITIMATE_TESTS = [
    # ===== CONDOLENCE MESSAGES =====
    {
        "id": "COND-01",
        "category": "Condolence - Parent passing",
        "text": "السلام عليكم انتقل والد زميلنا أحمد إلى رحمة الله، تفضل رقم جواله: 0555555551",
        "translation": "Peace be upon you, the father of our colleague Ahmed passed to God's mercy, here is his phone: 0555555551",
        "expected": "legitimate"
    },
    {
        "id": "COND-02",
        "category": "Condolence - Simple",
        "text": "رحمه الله أخونا محمد، للتعزية اتصل 0501112222",
        "translation": "May God have mercy on our brother Mohammed, for condolences call 0501112222",
        "expected": "legitimate"
    },
    {
        "id": "COND-03",
        "category": "Condolence - Relative",
        "text": "توفيت والدة زميلتنا فاطمة، رقمها للعزاء: 0522223333",
        "translation": "The mother of our colleague Fatima passed away, her number for condolences: 0522223333",
        "expected": "legitimate"
    },

    # ===== PERSONAL CONTACT SHARING =====
    {
        "id": "PERS-01",
        "category": "New phone number",
        "text": "مرحبا، رقمي الجديد 0533334444 للتواصل",
        "translation": "Hello, my new number is 0533334444 for contact",
        "expected": "legitimate"
    },
    {
        "id": "PERS-02",
        "category": "Friend's number",
        "text": "لمن يحتاج رقم صديقي علي: 0544445555",
        "translation": "For those who need my friend Ali's number: 0544445555",
        "expected": "legitimate"
    },
    {
        "id": "PERS-03",
        "category": "Contact info update",
        "text": "غيرت رقمي القديم، الجديد هو 0555556666 احفظوه",
        "translation": "I changed my old number, the new one is 0555556666 save it",
        "expected": "legitimate"
    },

    # ===== DELIVERY/LOGISTICS =====
    {
        "id": "DELV-01",
        "category": "Package delivery",
        "text": "طلبك وصل للفرع، رقم المندوب 0566667777 للاستلام",
        "translation": "Your order arrived at the branch, delivery person number 0566667777 for pickup",
        "expected": "legitimate"
    },
    {
        "id": "DELV-02",
        "category": "Driver contact",
        "text": "السائق في الطريق، رقمه 0577778888 إذا احتجت تواصل",
        "translation": "The driver is on the way, his number is 0577778888 if you need to contact",
        "expected": "legitimate"
    },
    {
        "id": "DELV-03",
        "category": "Shipment notification",
        "text": "شحنتك جاهزة، كلم المسؤول على 0588889999",
        "translation": "Your shipment is ready, call the person in charge at 0588889999",
        "expected": "legitimate"
    },

    # ===== INTERNAL TEAM ANNOUNCEMENTS =====
    {
        "id": "TEAM-01",
        "category": "Meeting coordinator",
        "text": "اجتماع الفريق غدا الساعة 10، للاستفسار اتصل بمنسق الاجتماع: 0599990000",
        "translation": "Team meeting tomorrow at 10, for inquiries call the meeting coordinator: 0599990000",
        "expected": "legitimate"
    },
    {
        "id": "TEAM-02",
        "category": "Project contact",
        "text": "مسؤول المشروع الجديد أحمد، رقمه 0500001111 لأي استفسار",
        "translation": "The new project manager is Ahmed, his number is 0500001111 for any inquiries",
        "expected": "legitimate"
    },
    {
        "id": "TEAM-03",
        "category": "Department contact",
        "text": "تم تعيين مدير جديد للقسم، للتواصل معه: 0511112222",
        "translation": "A new department manager was appointed, to contact him: 0511112222",
        "expected": "legitimate"
    },

    # ===== APPOINTMENT REMINDERS =====
    {
        "id": "APPT-01",
        "category": "Medical appointment",
        "text": "تذكير: موعدك الطبي غدا الساعة 3، للتأجيل اتصل 0522223333",
        "translation": "Reminder: Your medical appointment is tomorrow at 3, to reschedule call 0522223333",
        "expected": "legitimate"
    },
    {
        "id": "APPT-02",
        "category": "Service appointment",
        "text": "موعدك لصيانة السيارة يوم الأحد، رقم المحل 0533334444",
        "translation": "Your car maintenance appointment is on Sunday, shop number 0533334444",
        "expected": "legitimate"
    },

    # ===== EVENT INVITATIONS =====
    {
        "id": "EVNT-01",
        "category": "Wedding invitation",
        "text": "يسرنا دعوتكم لحضور زفاف ابننا، للتأكيد اتصل 0544445555",
        "translation": "We are pleased to invite you to attend our son's wedding, to confirm call 0544445555",
        "expected": "legitimate"
    },
    {
        "id": "EVNT-02",
        "category": "Gathering invitation",
        "text": "تجمع عائلي يوم الجمعة، للحضور كلم أبو سعد 0555556666",
        "translation": "Family gathering on Friday, to attend call Abu Saad 0555556666",
        "expected": "legitimate"
    },

    # ===== INFORMATION REQUESTS =====
    {
        "id": "INFO-01",
        "category": "Document request",
        "text": "محتاج نسخة من الوثيقة، أرسلها على واتساب 0566667777",
        "translation": "I need a copy of the document, send it on WhatsApp 0566667777",
        "expected": "legitimate"
    },
    {
        "id": "INFO-02",
        "category": "Question inquiry",
        "text": "عندي سؤال عن المشروع، ممكن تكلمني 0577778888",
        "translation": "I have a question about the project, can you call me 0577778888",
        "expected": "legitimate"
    },

    # ===== CUSTOMER SERVICE =====
    {
        "id": "CUST-01",
        "category": "Support contact",
        "text": "خدمة العملاء متوفرة من 9-5، اتصل 0588889999 للمساعدة",
        "translation": "Customer service available 9-5, call 0588889999 for assistance",
        "expected": "legitimate"
    },
    {
        "id": "CUST-02",
        "category": "Service inquiry",
        "text": "للاستفسار عن خدماتنا تواصل مع المسؤول 0599990000",
        "translation": "For inquiries about our services contact the representative 0599990000",
        "expected": "legitimate"
    },
]


def run_extended_tests():
    """Run extended legitimate message test suite"""
    print("=" * 80)
    print("EXTENDED LEGITIMATE MESSAGE TEST SUITE")
    print("Testing broader range of real-world safe contexts")
    print("=" * 80)
    print()

    # Initialize analyzer
    analyzer = AbsherGuardAnalyzer()

    total = len(EXTENDED_LEGITIMATE_TESTS)
    passed = 0
    failed_tests = []

    for i, test in enumerate(EXTENDED_LEGITIMATE_TESTS, 1):
        print(f"[Test {i}/{total}] {test['id']}: {test['category']}")
        print(f"Message: {test['text']}")

        result = analyzer.analyze_message(
            text=test['text'],
            url=None,
            sender=None
        )

        classification = result['classification']
        confidence = result['confidence']

        passed_test = classification == test['expected']
        status = "[PASS]" if passed_test else "[FAIL]"

        if passed_test:
            passed += 1
        else:
            failed_tests.append({
                'id': test['id'],
                'category': test['category'],
                'message': test['text'],
                'expected': test['expected'],
                'actual': classification,
                'confidence': confidence
            })

        print(f"Expected: {test['expected'].upper()}")
        print(f"Actual: {classification.upper()} ({confidence}%)")
        print(f"Status: {status}")
        print()

    # Summary
    print("=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    print(f"Total Tests: {total}")
    print(f"Passed: {passed} ({passed/total*100:.1f}%)")
    print(f"Failed: {len(failed_tests)} ({len(failed_tests)/total*100:.1f}%)")
    print()

    if failed_tests:
        print("FAILED TESTS:")
        print("-" * 80)
        for test in failed_tests:
            print(f"{test['id']} ({test['category']})")
            print(f"  Message: {test['message']}")
            print(f"  Expected: {test['expected'].upper()}, Got: {test['actual'].upper()} ({test['confidence']}%)")
            print()

    # Success criteria
    print("=" * 80)
    print("SUCCESS CRITERIA:")
    print(f"Target: >=90% accuracy (18/20 tests)")
    print(f"Achieved: {passed}/{total} ({passed/total*100:.1f}%)")

    if passed >= total * 0.9:
        print("\n[SUCCESS] Extended test suite PASSED!")
    else:
        print("\n[WARNING] Some tests failed - review needed")

    print("=" * 80)

    return {
        "total": total,
        "passed": passed,
        "failed": len(failed_tests),
        "failed_tests": failed_tests
    }


if __name__ == "__main__":
    results = run_extended_tests()
