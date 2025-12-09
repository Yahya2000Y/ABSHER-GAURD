"""
Quick script to verify AI model loads correctly
"""
import os
import sys
import joblib

def verify_model():
    """Verify the AI model can be loaded"""
    model_path = os.path.join(os.path.dirname(__file__), 'models', 'ai_phishing_model.pkl')

    print("=" * 60)
    print("AI Model Verification")
    print("=" * 60)

    # Check if file exists
    if not os.path.exists(model_path):
        print(f"[ERROR] Model file not found at: {model_path}")
        return False

    print(f"[OK] Model file exists: {model_path}")
    file_size = os.path.getsize(model_path) / 1024  # KB
    print(f"[OK] Model size: {file_size:.2f} KB")

    # Try to load the model
    try:
        print("\nLoading model...")
        model_data = joblib.load(model_path)
        print("[OK] Model loaded successfully!")

        # Check what's in the model
        if isinstance(model_data, dict):
            print(f"\n[OK] Model data is a dictionary with keys: {list(model_data.keys())}")

            # Check for expected components
            expected_keys = ['ensemble', 'vectorizer', 'training_date', 'model_version']
            for key in expected_keys:
                if key in model_data:
                    print(f"[OK] Found '{key}' in model")
                else:
                    print(f"[WARNING] Missing '{key}' in model")
        else:
            print(f"\n[INFO] Model data type: {type(model_data)}")

        print("\n" + "=" * 60)
        print("[SUCCESS] Model verification complete!")
        print("=" * 60)
        return True

    except Exception as e:
        print(f"\n[ERROR] Failed to load model: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = verify_model()
    sys.exit(0 if success else 1)
