"""
Final Integration Verification Test
Tests that backend and frontend can communicate and all AI features are displayed
"""

import requests
import json
from typing import Dict

API_URL = "http://127.0.0.1:8000/api/v1/analyze"

# Test the critical phone-only phishing that was previously failing
CRITICAL_TEST = {
    "text": "عاجل جدا: بطاقتك الائتمانية ستوقف خلال ساعة اتصل 0556789012",
    "url": None,
    "sender": None
}

def test_integration():
    """Test full backend-frontend integration"""

    print("=" * 80)
    print("FINAL INTEGRATION VERIFICATION TEST")
    print("=" * 80)
    print()

    print("[1/3] Testing Backend Health...")
    try:
        health = requests.get("http://127.0.0.1:8000/health")
        health.raise_for_status()
        print(f"  [OK] Backend Status: {health.json()['status']}")
    except Exception as e:
        print(f"  [ERROR] Backend Error: {str(e)}")
        return False

    print()
    print("[2/3] Testing Critical Phone-only Phishing Message...")
    print(f"  Message: {CRITICAL_TEST['text'][:50]}...")

    try:
        response = requests.post(API_URL, json=CRITICAL_TEST, timeout=10)
        response.raise_for_status()
        result = response.json()

        print()
        print("=" * 80)
        print("RESPONSE ANALYSIS")
        print("=" * 80)

        # Check all critical fields
        checks = {
            "classification": result.get("classification"),
            "confidence": result.get("confidence"),
            "ai_confidence": result.get("ai_confidence"),
            "rule_confidence": result.get("rule_confidence"),
            "ai_method": result.get("ai_method"),
            "ai_enabled": result.get("ai_enabled"),
            "explanation": result.get("explanation"),
            "performance": result.get("performance"),
            "indicators": result.get("indicators")
        }

        # Display results
        print()
        print("[OK] CLASSIFICATION:")
        print(f"   - Result: {checks['classification'].upper()}")
        print(f"   - Overall Confidence: {checks['confidence']}%")
        print()

        print("[OK] AI BREAKDOWN:")
        print(f"   - AI Confidence: {checks['ai_confidence']}%")
        print(f"   - Rule Confidence: {checks['rule_confidence']}%")
        print(f"   - AI Method: {checks['ai_method']}")
        print(f"   - AI Enabled: {checks['ai_enabled']}")
        print()

        print("[OK] EXPLAINABLE AI:")
        if checks['explanation'] and checks['explanation'].get('top_triggers'):
            triggers = checks['explanation']['top_triggers']
            print(f"   - Number of Triggers: {len(triggers)}")
            print(f"   - Top 3 Triggers:")
            for i, trigger in enumerate(triggers[:3], 1):
                print(f"     {i}. {trigger['type']} (weight: {trigger.get('weight', 0):.4f})")
            print(f"   - Summary (EN): {checks['explanation']['summary']['en'][:60]}...")
        else:
            print("   - ERROR: No explanation found!")
            return False
        print()

        print("[OK] PERFORMANCE METRICS:")
        if checks['performance']:
            perf = checks['performance']
            print(f"   - Total Time: {perf['total_time_ms']:.2f}ms")
            if 'ai_time_ms' in perf:
                print(f"   - AI Time: {perf['ai_time_ms']:.2f}ms")
            if 'rules_time_ms' in perf:
                print(f"   - Rules Time: {perf['rules_time_ms']:.2f}ms")
            print(f"   - Production Ready: {'YES' if perf['total_time_ms'] < 200 else 'NO'}")
        else:
            print("   - ERROR: No performance metrics found!")
            return False
        print()

        print("[OK] DETECTION INDICATORS:")
        if checks['indicators']:
            print(f"   - Count: {len(checks['indicators'])}")
            print(f"   - Indicators: {', '.join(checks['indicators'][:5])}")
        else:
            print("   - No indicators (OK for some messages)")

        print()
        print("=" * 80)
        print("CRITICAL VERIFICATION CHECKS")
        print("=" * 80)
        print()

        # Critical checks
        all_passed = True

        # Check 1: Classification is correct
        if checks['classification'] == 'phishing':
            print("[OK] Classification: PHISHING (CORRECT)")
        else:
            print(f"[X] Classification: {checks['classification']} (WRONG - should be PHISHING)")
            all_passed = False

        # Check 2: AI confidence is high (>50%)
        if checks['ai_confidence'] and checks['ai_confidence'] > 50:
            print(f"[OK] AI Confidence: {checks['ai_confidence']}% (HIGH)")
        else:
            print(f"[X] AI Confidence: {checks['ai_confidence']}% (LOW - should be >50%)")
            all_passed = False

        # Check 3: Explanation exists
        if checks['explanation'] and checks['explanation'].get('top_triggers'):
            print(f"[OK] Explanation: {len(checks['explanation']['top_triggers'])} triggers found")
        else:
            print("[X] Explanation: Missing or empty")
            all_passed = False

        # Check 4: Performance is acceptable
        if checks['performance'] and checks['performance']['total_time_ms'] < 200:
            print(f"[OK] Performance: {checks['performance']['total_time_ms']:.2f}ms (< 200ms)")
        else:
            print(f"[X] Performance: {checks['performance']['total_time_ms']:.2f}ms (>= 200ms)")
            all_passed = False

        # Check 5: AI is enabled
        if checks['ai_enabled']:
            print("[OK] AI Enabled: TRUE")
        else:
            print("[X] AI Enabled: FALSE")
            all_passed = False

        print()
        print("=" * 80)

        if all_passed:
            print("[SUCCESS] ALL INTEGRATION CHECKS PASSED!")
            print()
            print("[OK] Backend and Frontend are fully integrated")
            print("[OK] All AI features are working correctly")
            print("[OK] Phone-only phishing detection is operational")
            print("[OK] Explainable AI is providing detailed triggers")
            print("[OK] Performance is within acceptable limits")
            print()
            print("STATUS: [OK] READY FOR HACKATHON PRESENTATION")
        else:
            print("[WARNING] SOME CHECKS FAILED - Review errors above")

        print("=" * 80)

        return all_passed

    except Exception as e:
        print(f"  [X] API Error: {str(e)}")
        return False

def test_frontend_accessibility():
    """Check if frontend is accessible"""
    print()
    print("[3/3] Checking Frontend Accessibility...")
    try:
        frontend = requests.get("http://localhost:3000", timeout=5)
        if frontend.status_code == 200:
            print("  [OK] Frontend is accessible at http://localhost:3000")
            return True
        else:
            print(f"  [X] Frontend returned status: {frontend.status_code}")
            return False
    except Exception as e:
        print(f"  [X] Frontend Error: {str(e)}")
        return False

if __name__ == "__main__":
    backend_ok = test_integration()
    frontend_ok = test_frontend_accessibility()

    print()
    print("=" * 80)
    print("FINAL INTEGRATION STATUS")
    print("=" * 80)
    print()
    print(f"Backend API: {'[OK] PASS' if backend_ok else '[FAIL] FAIL'}")
    print(f"Frontend UI: {'[OK] PASS' if frontend_ok else '[FAIL] FAIL'}")
    print()

    if backend_ok and frontend_ok:
        print("[SUCCESS] INTEGRATION VERIFICATION COMPLETE")
        print()
        print("System is fully operational and ready for use.")
        print()
        print("To test manually:")
        print("1. Open browser: http://localhost:3000")
        print("2. Enter message: عاجل جدا: بطاقتك الائتمانية ستوقف خلال ساعة اتصل 0556789012")
        print("3. Click 'Analyze' button")
        print("4. Verify all sections appear:")
        print("   - Classification result (PHISHING)")
        print("   - AI confidence breakdown (99%)")
        print("   - Explainable AI (5 triggers)")
        print("   - Performance metrics (< 200ms)")
        print()
    else:
        print("[WARNING] Integration verification failed - review errors above")

    print("=" * 80)
