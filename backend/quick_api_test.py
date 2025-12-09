"""
Quick API integration test - verifies all components work together
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

def test_imports():
    """Test that all modules can be imported"""
    print("=" * 60)
    print("Testing Module Imports")
    print("=" * 60)

    try:
        print("Importing ai_classifier...")
        from ai_classifier import AIPhishingClassifier
        print("[OK] ai_classifier imported successfully")

        print("Importing analysis_engine...")
        from analysis_engine import analyzer
        print("[OK] analysis_engine imported successfully")

        print("Importing auto_report...")
        from auto_report import report_system
        print("[OK] auto_report imported successfully")

        print("Importing database...")
        from database import get_db, AnalysisHistory, PhishingMessage
        print("[OK] database imported successfully")

        print("Importing saudi_dataset...")
        from saudi_dataset import PHISHING_SAMPLES, LEGITIMATE_SAMPLES
        print("[OK] saudi_dataset imported successfully")

        return True
    except Exception as e:
        print(f"[ERROR] Import failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_ai_classifier():
    """Test AI classifier initialization and prediction"""
    print("\n" + "=" * 60)
    print("Testing AI Classifier")
    print("=" * 60)

    try:
        from ai_classifier import AIPhishingClassifier

        print("Initializing AI classifier...")
        classifier = AIPhishingClassifier()
        print("[OK] Classifier initialized")

        print("Loading model...")
        classifier.load_model()
        print("[OK] Model loaded successfully")

        # Test prediction
        test_message = "عزيزي المستخدم، تم ايقاف حسابك في ابشر. يرجى التحديث: https://absher-update.com"

        print(f"\nTesting prediction on sample message...")
        result = classifier.predict(test_message)

        print(f"[OK] Prediction successful!")
        print(f"  - Classification: {result['classification']}")
        print(f"  - Confidence: {result['confidence']:.2%}")

        return True
    except Exception as e:
        print(f"[ERROR] AI Classifier test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_analysis_engine():
    """Test full analysis engine"""
    print("\n" + "=" * 60)
    print("Testing Analysis Engine")
    print("=" * 60)

    try:
        from analysis_engine import analyzer

        # Test phishing message
        phishing_msg = "عاجل! تم ايقاف حسابك في أبشر. اضغط هنا: https://absher-sa.online"

        print("Analyzing phishing sample...")
        result = analyzer.analyze_message(phishing_msg)

        print(f"[OK] Analysis complete!")
        print(f"  - Classification: {result['classification']}")
        print(f"  - Confidence: {result['confidence']}%")
        print(f"  - Is Phishing: {result['classification'] == 'phishing'}")

        # Test legitimate message
        legit_msg = "منصة أبشر: تم تجديد هويتك الوطنية بنجاح. https://absher.sa"

        print("\nAnalyzing legitimate sample...")
        result = analyzer.analyze_message(legit_msg)

        print(f"[OK] Analysis complete!")
        print(f"  - Classification: {result['classification']}")
        print(f"  - Confidence: {result['confidence']}%")
        print(f"  - Is Legitimate: {result['classification'] == 'legitimate'}")

        return True
    except Exception as e:
        print(f"[ERROR] Analysis engine test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_dataset():
    """Test Saudi dataset loading"""
    print("\n" + "=" * 60)
    print("Testing Saudi Dataset")
    print("=" * 60)

    try:
        from saudi_dataset import PHISHING_SAMPLES, LEGITIMATE_SAMPLES

        phishing_count = len(PHISHING_SAMPLES)
        legitimate_count = len(LEGITIMATE_SAMPLES)

        print(f"[OK] Phishing samples: {phishing_count}")
        print(f"[OK] Legitimate samples: {legitimate_count}")
        print(f"[OK] Total samples: {phishing_count + legitimate_count}")

        if phishing_count >= 15 and legitimate_count >= 5:
            print("[OK] Dataset has sufficient samples")
            return True
        else:
            print("[WARNING] Dataset may need more samples")
            return False

    except Exception as e:
        print(f"[ERROR] Dataset test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests"""
    print("\n")
    print("=" * 60)
    print("ABSHER GUARD - Quick Integration Test")
    print("=" * 60)

    tests = [
        ("Module Imports", test_imports),
        ("AI Classifier", test_ai_classifier),
        ("Analysis Engine", test_analysis_engine),
        ("Saudi Dataset", test_dataset),
    ]

    results = []

    for test_name, test_func in tests:
        try:
            success = test_func()
            results.append((test_name, success))
        except Exception as e:
            print(f"\n[ERROR] Test '{test_name}' crashed: {e}")
            results.append((test_name, False))

    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)

    passed = sum(1 for _, success in results if success)
    total = len(results)

    for test_name, success in results:
        status = "[PASS]" if success else "[FAIL]"
        print(f"{status} {test_name}")

    print("\n" + "=" * 60)
    print(f"RESULT: {passed}/{total} tests passed")
    print("=" * 60)

    return all(success for _, success in results)

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
