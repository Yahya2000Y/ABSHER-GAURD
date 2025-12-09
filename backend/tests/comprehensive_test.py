"""
Comprehensive Test Suite - 10 Messages
Tests ALL phishing types to prove generalization
"""

import requests
import json
from typing import List, Dict

API_URL = "http://127.0.0.1:8000/api/v1/analyze"

# Test Cases: 5 Phishing + 5 Legitimate
TEST_CASES = [
    # ========== PHISHING MESSAGES (5) ==========
    {
        "id": 1,
        "category": "Phishing with URL",
        "text": "عزيزي العميل تم ايقاف حسابك في البنك الاهلي يرجى تحديث بياناتك",
        "url": "https://alrajhi-update-sa.com/verify",
        "sender": None,
        "expected": "phishing",
        "description": "Banking phishing with fake domain"
    },
    {
        "id": 2,
        "category": "Phishing with URL",
        "text": "منصة أبشر: يرجى تحديث بياناتك الشخصية خلال 24 ساعة",
        "url": "https://absher-verify.net/update",
        "sender": None,
        "expected": "phishing",
        "description": "Government impersonation with fake URL"
    },
    {
        "id": 3,
        "category": "Phishing with URL",
        "text": "مبروك! فزت بجائزة 50000 ريال من stc اضغط هنا للمطالبة",
        "url": "https://stc-prize-claim.org",
        "sender": None,
        "expected": "phishing",
        "description": "Prize scam with suspicious domain"
    },
    {
        "id": 4,
        "category": "Phone-only Phishing",
        "text": "سيتم حظر حسابك البنكي برجاء التواصل معنا فورا على الرقم 0501234567",
        "url": None,
        "sender": None,
        "expected": "phishing",
        "description": "Banking threat + phone number (no URL)"
    },
    {
        "id": 5,
        "category": "Phone-only Phishing",
        "text": "عاجل جدا: بطاقتك الائتمانية ستوقف خلال ساعة اتصل 0556789012",
        "url": None,
        "sender": None,
        "expected": "phishing",
        "description": "Urgency + fear + phone (no URL)"
    },

    # ========== LEGITIMATE MESSAGES (5) ==========
    {
        "id": 6,
        "category": "Legitimate",
        "text": "تم ايداع 5000 ريال في حسابك. الرصيد الحالي: 12000 ريال",
        "url": "https://alrajhi.com",
        "sender": "AlRajhi",
        "expected": "legitimate",
        "description": "Official bank transaction from verified sender"
    },
    {
        "id": 7,
        "category": "Legitimate",
        "text": "تم تجديد اقامتك بنجاح. رقم الطلب: 123456",
        "url": "https://absher.sa",
        "sender": "Absher",
        "expected": "legitimate",
        "description": "Official government notification"
    },
    {
        "id": 8,
        "category": "Legitimate",
        "text": "موعد التطعيم القادم: السبت 9 صباحا في المركز الصحي",
        "url": "https://www.moh.gov.sa",
        "sender": "MOH",
        "expected": "legitimate",
        "description": "Official health ministry message"
    },
    {
        "id": 9,
        "category": "Legitimate",
        "text": "تم شحن طلبك رقم 789. سيصل خلال يومين",
        "url": None,
        "sender": "Amazon",
        "expected": "legitimate",
        "description": "E-commerce delivery notification"
    },
    {
        "id": 10,
        "category": "Legitimate",
        "text": "تذكير: اجتماع الفريق غدا الساعة 10 صباحا",
        "url": None,
        "sender": None,
        "expected": "legitimate",
        "description": "Simple reminder message"
    }
]


def test_message(test_case: Dict) -> Dict:
    """Test a single message"""
    payload = {
        "text": test_case["text"],
        "url": test_case["url"],
        "sender": test_case["sender"]
    }

    try:
        response = requests.post(API_URL, json=payload, timeout=10)
        response.raise_for_status()
        result = response.json()

        is_correct = result["classification"] == test_case["expected"]

        return {
            "test_id": test_case["id"],
            "category": test_case["category"],
            "description": test_case["description"],
            "expected": test_case["expected"],
            "actual": result["classification"],
            "confidence": result["confidence"],
            "ai_confidence": result.get("ai_confidence"),
            "rule_confidence": result.get("rule_confidence"),
            "correct": is_correct,
            "has_explanation": bool(result.get("explanation") and result["explanation"].get("top_triggers")),
            "trigger_count": len(result.get("explanation", {}).get("top_triggers", [])),
            "response_time_ms": result.get("performance", {}).get("total_time_ms", 0)
        }
    except Exception as e:
        return {
            "test_id": test_case["id"],
            "category": test_case["category"],
            "error": str(e),
            "correct": False
        }


def run_comprehensive_test():
    """Run all test cases"""
    print("=" * 80)
    print("COMPREHENSIVE TEST SUITE - 10 Messages")
    print("=" * 80)
    print()

    results = []
    correct_count = 0
    phishing_correct = 0
    legit_correct = 0
    phishing_total = 0
    legit_total = 0

    for test_case in TEST_CASES:
        print(f"[Test {test_case['id']}/10] {test_case['category']}")
        print(f"Message: {test_case['text'][:60]}...")

        result = test_message(test_case)
        results.append(result)

        if "error" in result:
            print(f"  [ERROR] {result['error']}")
        else:
            status = "[OK]" if result["correct"] else "[WRONG]"
            print(f"  Expected: {result['expected'].upper()}")
            print(f"  Actual: {result['actual'].upper()} ({result['confidence']}%) {status}")

            if result.get("ai_confidence"):
                print(f"  AI: {result['ai_confidence']}% | Rules: {result['rule_confidence']}%")

            print(f"  Explanation: {result['trigger_count']} triggers")
            print(f"  Response Time: {result['response_time_ms']:.2f}ms")

            if result["correct"]:
                correct_count += 1
                if result["expected"] == "phishing":
                    phishing_correct += 1
                else:
                    legit_correct += 1

            if result["expected"] == "phishing":
                phishing_total += 1
            else:
                legit_total += 1

        print()

    # Summary
    print("=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    print(f"\nOverall Accuracy: {correct_count}/10 ({(correct_count/10)*100:.1f}%)")
    print(f"\nPhishing Detection: {phishing_correct}/{phishing_total} ({(phishing_correct/phishing_total)*100:.1f}%)")
    print(f"Legitimate Detection: {legit_correct}/{legit_total} ({(legit_correct/legit_total)*100:.1f}%)")

    # Failed tests
    failed = [r for r in results if not r["correct"] and "error" not in r]
    if failed:
        print(f"\n[FAILED TESTS] {len(failed)} test(s):")
        for f in failed:
            print(f"  - Test #{f['test_id']}: {f['category']}")
            print(f"    Expected {f['expected']}, got {f['actual']} ({f['confidence']}%)")

    # Explanation coverage
    with_explanation = sum(1 for r in results if r.get("has_explanation", False))
    print(f"\n[EXPLAINABILITY] {with_explanation}/10 messages have explanations")

    # Performance
    avg_time = sum(r.get("response_time_ms", 0) for r in results if "error" not in r) / len([r for r in results if "error" not in r])
    print(f"\n[PERFORMANCE] Average response time: {avg_time:.2f}ms")
    print(f"Production Ready: {'YES' if avg_time < 200 else 'NO'}")

    # Save results
    with open("comprehensive_test_results.json", "w", encoding="utf-8") as f:
        json.dump({
            "summary": {
                "total": 10,
                "correct": correct_count,
                "accuracy": (correct_count/10)*100,
                "phishing_accuracy": (phishing_correct/phishing_total)*100,
                "legitimate_accuracy": (legit_correct/legit_total)*100,
                "with_explanation": with_explanation,
                "avg_response_time_ms": avg_time
            },
            "results": results
        }, f, ensure_ascii=False, indent=2)

    print(f"\n[OK] Results saved to comprehensive_test_results.json")
    print("=" * 80)


if __name__ == "__main__":
    run_comprehensive_test()
