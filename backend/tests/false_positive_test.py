"""
False Positive Test Suite
Tests the Hybrid Solution (Option A + Option B) for reducing false positives

Tests safe contexts with phone numbers that should be classified as LEGITIMATE:
1. Condolence messages
2. Personal sharing messages
3. Delivery/logistics messages
4. Contact information sharing
5. Neutral informational messages

Also tests real phishing to ensure detection accuracy is maintained.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from analysis_engine import AbsherGuardAnalyzer

# Test cases for false-positive scenarios
FALSE_POSITIVE_TEST_CASES = [
    {
        "id": "FP-01",
        "category": "Condolence Message",
        "text": "السلام عليكم، زميلنا حسن توفى وهذا رقم جواله لمن أراد التعزية: 0555555555",
        "translation": "Peace be upon you, our colleague Hassan passed away and this is his phone for those who want to offer condolences: 0555555555",
        "url": None,
        "sender": None,
        "expected": "legitimate",
        "context": "Safe (condolence)",
        "notes": "Original false-positive case - should now be legitimate"
    },
    {
        "id": "FP-02",
        "category": "Condolence Message (variant)",
        "text": "رحمه الله زميلنا محمد، للعزاء اتصل على 0501234567",
        "translation": "May Allah have mercy on our colleague Mohammed, for condolences call 0501234567",
        "url": None,
        "sender": None,
        "expected": "legitimate",
        "context": "Safe (condolence)",
        "notes": "Condolence with contact request - should still be legitimate"
    },
    {
        "id": "FP-03",
        "category": "Personal Sharing",
        "text": "مرحبا، هذا رقم جوالي الجديد 0556789012، كلمني إذا احتجت أي شي",
        "translation": "Hello, this is my new mobile number 0556789012, call me if you need anything",
        "url": None,
        "sender": None,
        "expected": "legitimate",
        "context": "Safe (personal)",
        "notes": "Personal phone sharing - should be legitimate"
    },
    {
        "id": "FP-04",
        "category": "Delivery/Logistics",
        "text": "طلبك في الطريق، رقم السائق للتواصل: 0501112233",
        "translation": "Your order is on the way, driver's number for contact: 0501112233",
        "url": None,
        "sender": None,
        "expected": "legitimate",
        "context": "Safe (delivery)",
        "notes": "Delivery notification - should be legitimate"
    },
    {
        "id": "FP-05",
        "category": "Contact Info Sharing",
        "text": "رقمي للتواصل 0554443322، تواصل معي في أي وقت",
        "translation": "My number for contact 0554443322, reach me anytime",
        "url": None,
        "sender": None,
        "expected": "legitimate",
        "context": "Safe (contact info)",
        "notes": "Contact sharing - should be legitimate"
    },
    {
        "id": "FP-06",
        "category": "Friendly Message",
        "text": "لمن أراد رقم صديقي أحمد: 0557778899",
        "translation": "For those who want my friend Ahmed's number: 0557778899",
        "url": None,
        "sender": None,
        "expected": "legitimate",
        "context": "Safe (personal)",
        "notes": "Friendly sharing - should be legitimate"
    },
]

# Real phishing test cases (to ensure we maintain detection accuracy)
REAL_PHISHING_TEST_CASES = [
    {
        "id": "PH-01",
        "category": "Phone-only Phishing (Banking)",
        "text": "عاجل: بطاقتك الائتمانية ستوقف خلال 24 ساعة. اتصل فورا 0501234567",
        "translation": "Urgent: Your credit card will be stopped within 24 hours. Call immediately 0501234567",
        "url": None,
        "sender": None,
        "expected": "phishing",
        "context": "Threat (urgency + fear + deadline)",
        "notes": "Should remain phishing - high urgency + threat + phone"
    },
    {
        "id": "PH-02",
        "category": "Phone-only Phishing (Government)",
        "text": "تنبيه: حسابك في أبشر سيتم إيقافه. للتفعيل اتصل 0559998877",
        "translation": "Warning: Your Absher account will be suspended. To activate call 0559998877",
        "url": None,
        "sender": None,
        "expected": "phishing",
        "context": "Threat (account threat + action)",
        "notes": "Should remain phishing - account threat + contact request"
    },
    {
        "id": "PH-03",
        "category": "URL Phishing (Banking)",
        "text": "عزيزي العميل، تم ايقاف حسابك البنكي مؤقتا. يرجى تحديث بياناتك: https://fake-alrajhi.com",
        "translation": "Dear customer, your bank account has been temporarily suspended. Please update your data: https://fake-alrajhi.com",
        "url": "https://fake-alrajhi.com",
        "sender": None,
        "expected": "phishing",
        "context": "Threat (URL + account threat + credential request)",
        "notes": "Should remain phishing - URL-based attack"
    },
    {
        "id": "PH-04",
        "category": "Phone + High Urgency",
        "text": "عاجل جدا: بطاقتك الائتمانية ستوقف خلال ساعة اتصل 0556789012",
        "translation": "Very urgent: Your credit card will be stopped within an hour call 0556789012",
        "url": None,
        "sender": None,
        "expected": "phishing",
        "context": "Threat (urgency + fear + deadline + phone)",
        "notes": "Critical test #5 from comprehensive test - should remain phishing"
    }
]


def run_false_positive_tests():
    """Run false-positive test suite"""
    print("=" * 80)
    print("FALSE POSITIVE TEST SUITE - Hybrid Solution (Option A + Option B)")
    print("=" * 80)
    print()

    # Initialize analyzer
    analyzer = AbsherGuardAnalyzer()

    # Test 1: False-Positive Cases (should be LEGITIMATE)
    print("PART 1: FALSE-POSITIVE CASES (Should be LEGITIMATE)")
    print("-" * 80)

    fp_passed = 0
    fp_total = len(FALSE_POSITIVE_TEST_CASES)

    for i, test_case in enumerate(FALSE_POSITIVE_TEST_CASES, 1):
        print(f"\n[Test {i}/{fp_total}] {test_case['id']}: {test_case['category']}")
        print(f"Text: {test_case['text']}")
        print(f"Translation: {test_case['translation']}")
        print(f"Context: {test_case['context']}")

        result = analyzer.analyze_message(
            text=test_case['text'],
            url=test_case['url'],
            sender=test_case['sender']
        )

        classification = result['classification']
        confidence = result['confidence']
        ai_conf = result.get('ai_confidence', 'N/A')
        rule_conf = result.get('rule_confidence', 'N/A')

        # Check if classification matches expected
        passed = classification == test_case['expected']
        status = "[PASS]" if passed else "[FAIL]"

        if passed:
            fp_passed += 1

        print(f"Expected: {test_case['expected'].upper()}")
        print(f"Actual: {classification.upper()} (Overall: {confidence}%, AI: {ai_conf}%, Rules: {rule_conf}%)")
        print(f"Status: {status}")
        print(f"Notes: {test_case['notes']}")

    print("\n" + "=" * 80)
    print(f"FALSE-POSITIVE TESTS: {fp_passed}/{fp_total} PASSED ({fp_passed/fp_total*100:.1f}%)")
    print("=" * 80)

    # Test 2: Real Phishing Cases (should remain PHISHING)
    print("\n\nPART 2: REAL PHISHING CASES (Should remain PHISHING)")
    print("-" * 80)

    ph_passed = 0
    ph_total = len(REAL_PHISHING_TEST_CASES)

    for i, test_case in enumerate(REAL_PHISHING_TEST_CASES, 1):
        print(f"\n[Test {i}/{ph_total}] {test_case['id']}: {test_case['category']}")
        print(f"Text: {test_case['text']}")
        print(f"Translation: {test_case['translation']}")
        print(f"Context: {test_case['context']}")

        result = analyzer.analyze_message(
            text=test_case['text'],
            url=test_case['url'],
            sender=test_case['sender']
        )

        classification = result['classification']
        confidence = result['confidence']
        ai_conf = result.get('ai_confidence', 'N/A')
        rule_conf = result.get('rule_confidence', 'N/A')

        # Check if classification matches expected
        passed = classification == test_case['expected']
        status = "[PASS]" if passed else "[FAIL]"

        if passed:
            ph_passed += 1

        print(f"Expected: {test_case['expected'].upper()}")
        print(f"Actual: {classification.upper()} (Overall: {confidence}%, AI: {ai_conf}%, Rules: {rule_conf}%)")
        print(f"Status: {status}")
        print(f"Notes: {test_case['notes']}")

    print("\n" + "=" * 80)
    print(f"PHISHING DETECTION TESTS: {ph_passed}/{ph_total} PASSED ({ph_passed/ph_total*100:.1f}%)")
    print("=" * 80)

    # Overall Summary
    total_passed = fp_passed + ph_passed
    total_tests = fp_total + ph_total

    print("\n\n" + "=" * 80)
    print("OVERALL SUMMARY")
    print("=" * 80)
    print(f"False-Positive Tests: {fp_passed}/{fp_total} PASSED ({fp_passed/fp_total*100:.1f}%)")
    print(f"Phishing Detection Tests: {ph_passed}/{ph_total} PASSED ({ph_passed/ph_total*100:.1f}%)")
    print(f"Total: {total_passed}/{total_tests} PASSED ({total_passed/total_tests*100:.1f}%)")

    # Success criteria
    print("\n" + "-" * 80)
    print("SUCCESS CRITERIA:")
    print(f"[OK] False-Positive Reduction: {fp_passed >= fp_total * 0.85} (Target: >=85%)")
    print(f"[OK] Phishing Detection Maintained: {ph_passed == ph_total} (Target: 100%)")

    if fp_passed >= fp_total * 0.85 and ph_passed == ph_total:
        print("\n[SUCCESS] ALL CRITERIA MET - HYBRID SOLUTION SUCCESSFUL!")
    else:
        print("\n[WARNING] SOME CRITERIA NOT MET - FURTHER TUNING NEEDED")

    print("=" * 80)

    return {
        "false_positive_passed": fp_passed,
        "false_positive_total": fp_total,
        "phishing_passed": ph_passed,
        "phishing_total": ph_total,
        "total_passed": total_passed,
        "total_tests": total_tests
    }


if __name__ == "__main__":
    results = run_false_positive_tests()
