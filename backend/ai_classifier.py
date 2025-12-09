"""
AI-Powered Phishing Classifier
Machine Learning system using TF-IDF + Random Forest + Logistic Regression
"""

import re
import os
import joblib
import numpy as np
from typing import Dict, List, Tuple, Optional
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score


class AIPhishingClassifier:
    """
    AI-Powered Phishing Detection using Machine Learning
    - TF-IDF feature extraction (300 dimensions)
    - Random Forest Classifier (100 trees)
    - Logistic Regression (L2 regularization)
    - Soft voting ensemble
    """

    def __init__(self):
        # TF-IDF Vectorizer for Arabic text
        self.vectorizer = TfidfVectorizer(
            max_features=300,
            ngram_range=(1, 2),  # Unigrams + bigrams
            analyzer='word',
            min_df=1,
            stop_words=self._get_arabic_stopwords()
        )

        # Random Forest Model
        self.rf_model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            n_jobs=-1  # Use all CPU cores
        )

        # Logistic Regression Model
        self.lr_model = LogisticRegression(
            C=1.0,
            max_iter=1000,
            random_state=42
        )

        # Ensemble (Soft Voting)
        self.ensemble = VotingClassifier(
            estimators=[
                ('random_forest', self.rf_model),
                ('logistic_regression', self.lr_model)
            ],
            voting='soft',  # Use probabilities
            weights=[0.6, 0.4]  # RF gets slightly more weight
        )

        self.is_trained = False

    def _get_arabic_stopwords(self) -> List[str]:
        """Get common Arabic stop words"""
        return [
            'في', 'من', 'على', 'إلى', 'هذا', 'هذه', 'ذلك',
            'التي', 'الذي', 'ان', 'أن', 'كان', 'قد', 'لم',
            'لن', 'عن', 'مع', 'او', 'أو', 'و', 'ل', 'ب'
        ]

    def _extract_phone_numbers(self, text: str) -> List[str]:
        """
        Extract Saudi phone numbers from text (STRICT validation)

        Valid formats:
        - 05XXXXXXXX (10 digits starting with 05)
        - +966 5XXXXXXXX
        - 00966 5XXXXXXXX
        - 9665XXXXXXXX
        """
        patterns = [
            r'\+966\s?5\d{8}',      # +966 5XXXXXXXX (must start with 5)
            r'\b05\d{8}\b',          # 05XXXXXXXX (word boundary, must be exactly 10 digits)
            r'\b9665\d{8}\b',        # 9665XXXXXXXX (word boundary)
            r'00966\s?5\d{8}',      # 00966 5XXXXXXXX (must start with 5)
        ]

        phone_numbers = []
        seen = set()  # Prevent duplicates

        for pattern in patterns:
            matches = re.findall(pattern, text)
            for match in matches:
                # Normalize: remove spaces and leading zeros/country codes
                normalized = match.replace(' ', '').replace('+', '')
                if normalized.startswith('00966'):
                    normalized = '0' + normalized[5:]  # 009665XXXXXXXX -> 05XXXXXXXX
                elif normalized.startswith('966'):
                    normalized = '0' + normalized[3:]   # 9665XXXXXXXX -> 05XXXXXXXX

                # Only add if starts with 05 and is exactly 10 digits
                if normalized.startswith('05') and len(normalized) == 10 and normalized not in seen:
                    phone_numbers.append(normalized)
                    seen.add(normalized)

        return phone_numbers

    def _has_contact_request(self, text: str) -> bool:
        """Check if text contains contact request phrases"""
        contact_phrases = [
            "اتصل", "تواصل", "راسلنا", "للتواصل",
            "contact", "call", "reach"
        ]
        return any(phrase in text.lower() for phrase in contact_phrases)

    def _count_urgency_words(self, text: str) -> int:
        """Count urgency words in text"""
        urgency_words = [
            "عاجل", "فوري", "حالا", "الآن", "فورا",
            "مستعجل", "urgent", "immediately"
        ]
        return sum(1 for word in urgency_words if word in text.lower())

    def _count_fear_words(self, text: str) -> int:
        """Count fear/threat words in text"""
        fear_words = [
            "ايقاف", "تعليق", "حظر", "حذف", "الغاء", "منع",
            "غرامة", "مخالفة", "عقوبة", "حضر", "blocked", "suspended"
        ]
        return sum(1 for word in fear_words if word in text.lower())

    def _detect_safe_context(self, text: str) -> bool:
        """
        OPTION A: Detect safe/legitimate contexts where phone numbers are expected
        Returns True if message contains safe context patterns

        Safe contexts:
        - Condolence messages (تعزية, وفاة, توفى)
        - Personal sharing (صديقي, زميل, أخي, للتواصل الشخصي)
        - Delivery/logistics (توصيل, الطلب, الشحن, السائق)
        - Contact information (رقم جوالي, رقمي, للتواصل)
        - Informational/friendly (لمن أراد, إذا احتجت, في حال)
        """
        text_lower = text.lower()

        # Condolence context (flexible patterns)
        condolence_patterns = [
            "تعزية", "وفاة", "توفى", "توفي",
            "رحمه الله", "رحمة الله",  # Added flexible variant
            "انتقل", "فقيد", "عزاء", "العزاء",
            "والد زميل", "والدة زميل",  # Added colleague's parent
            "condolence", "passed away", "rest in peace", "god's mercy"
        ]

        # Personal sharing context (FLEXIBLE - catches all possessive forms)
        personal_patterns = [
            # Friend variations (my friend, our friend, his friend, etc.)
            "صديق", "صديقة",  # Root words catch all: صديقي، صديقنا، صديقه، etc.
            # Colleague variations (my colleague, our colleague, his colleague, etc.)
            "زميل", "زميلة",  # Root words catch all: زميلي، زميلنا، زميله، زميلتي، etc.
            # Family variations
            "أخي", "أخت", "أختي", "قريب", "قريبة",
            # Sharing/offering phrases
            "لمن أراد", "لمن يحتاج", "إذا احتجت", "في حال احتجت", "تفضل",
            # English
            "my friend", "colleague", "if you need", "here is"
        ]

        # Delivery/logistics context
        delivery_patterns = [
            "توصيل", "طلبك", "الطلب", "الشحن", "السائق", "المندوب",
            "delivery", "order", "shipment", "driver"
        ]

        # Contact info sharing context (EXPANDED - all forms of number sharing)
        contact_patterns = [
            # Sharing phone numbers
            "رقم جوال", "رقم هاتف", "رقم", "جوال",  # Flexible root words
            "رقمي", "رقمه", "رقمها", "رقمنا",  # Possessive forms
            "الرقم", "للتواصل", "للاتصال",
            # Contact phrases
            "تواصل", "كلمني", "اتصل", "احفظ", "خذ الرقم",
            # English
            "number", "contact", "phone", "call me"
        ]

        # Informational/neutral context
        neutral_patterns = [
            "للاستفسار", "للمزيد من المعلومات", "خدمة العملاء",
            "for inquiries", "for more information", "customer service"
        ]

        # Check all safe patterns
        all_safe_patterns = (
            condolence_patterns +
            personal_patterns +
            delivery_patterns +
            contact_patterns +
            neutral_patterns
        )

        for pattern in all_safe_patterns:
            if pattern in text_lower:
                return True

        return False

    def _detect_threat_context(self, text: str) -> bool:
        """
        OPTION A: Detect threat/phishing contexts where phone numbers are suspicious
        Returns True if message contains threat context patterns

        Threat contexts:
        - Account threats (ايقاف حسابك, حظر حسابك, تعليق)
        - Urgency + action (عاجل + اتصل, فوري + تواصل)
        - Fear + deadline (خلال ساعة, قبل يوم, توقف خدمتك)
        - Financial threats (غرامة, مخالفة, رسوم)
        - Credential requests (تحديث بياناتك, تأكيد الهوية)
        """
        text_lower = text.lower()

        # Account threat detection (flexible - checks for account + threat combination)
        account_keywords = ["حسابك", "حسابك في", "بطاقتك", "خدمتك", "account"]
        threat_keywords = ["ايقاف", "سيتم إيقافه", "ستوقف", "تعليق", "حظر", "حذف", "الغاء", "suspended", "blocked"]

        has_account = any(keyword in text_lower for keyword in account_keywords)
        has_threat_word = any(keyword in text_lower for keyword in threat_keywords)

        if has_account and has_threat_word:
            return True

        # Financial threat patterns
        financial_threats = [
            "غرامة", "مخالفة", "رسوم متأخرة", "دين مستحق",
            "fine", "penalty", "overdue"
        ]

        for threat in financial_threats:
            if threat in text_lower:
                return True

        # Urgency + action (combination is suspicious)
        has_urgency = any(word in text_lower for word in ["عاجل", "فوري", "حالا", "الآن", "urgent"])
        has_action = any(word in text_lower for word in ["اتصل", "تواصل", "call", "contact"])

        if has_urgency and has_action:
            return True

        # Fear + deadline (combination is suspicious)
        has_fear = any(word in text_lower for word in ["ايقاف", "تعليق", "حظر", "منع", "blocked"])
        has_deadline = re.search(r'خلال\s*\d+|قبل\s*\d+|within\s*\d+', text_lower)

        if has_fear and has_deadline:
            return True

        # Credential request patterns
        credential_patterns = [
            "تحديث بياناتك", "تأكيد الهوية", "ادخل بياناتك",
            "update your information", "verify your identity"
        ]

        for pattern in credential_patterns:
            if pattern in text_lower:
                return True

        return False

    def _extract_numeric_features(self, text: str, url: Optional[str], sender: Optional[str]) -> np.ndarray:
        """
        Extract numeric/categorical features with CONTEXT-AWARE phone weighting

        OPTION A: Dynamic phone weight based on message context:
        - Safe context (condolence, personal, delivery): phone_count × 1.0 (normal)
        - Threat context (urgency + fear + account threats): phone_count × 2.5 (high)
        - Unknown context: phone_count × 1.5 (moderate)
        """
        # Extract counts
        phone_count = len(self._extract_phone_numbers(text))
        urgency_count = self._count_urgency_words(text)
        fear_count = self._count_fear_words(text)
        contact_request = self._has_contact_request(text)

        # OPTION A: Context-aware phone weight adjustment
        if phone_count > 0:
            # Detect context
            is_safe_context = self._detect_safe_context(text)
            is_threat_context = self._detect_threat_context(text)

            if is_safe_context:
                # Safe context: phone is expected and legitimate
                phone_weight = 1.0
            elif is_threat_context:
                # Threat context: phone with threats is highly suspicious
                phone_weight = 2.5
            else:
                # Unknown context: moderate suspicion
                phone_weight = 1.5

            weighted_phone_count = phone_count * phone_weight
        else:
            weighted_phone_count = 0

        # Apply scaling to critical features for better phone-only phishing detection
        features = [
            1 if url else 0,  # Has URL
            weighted_phone_count,  # Context-aware phone count (dynamic: 1.0-2.5x)
            len(text),  # Message length
            2 if contact_request else 0,  # Contact request (increased from 1 to 2)
            urgency_count * 2.0,  # Urgency words (increased weight from 1x to 2x)
            fear_count * 2.0,  # Fear words (increased weight from 1x to 2x)
        ]
        return np.array(features).reshape(1, -1)

    def _extract_features(self, text: str, url: Optional[str] = None, sender: Optional[str] = None) -> np.ndarray:
        """
        Extract combined features for ML model
        Returns: Combined feature vector (TF-IDF + numeric)
        """
        # 1. TF-IDF features (300 dimensions)
        tfidf_features = self.vectorizer.transform([text])

        # 2. Numeric features (6 dimensions)
        numeric_features = self._extract_numeric_features(text, url, sender)

        # 3. Combine (306 dimensions total)
        combined = np.hstack([tfidf_features.toarray(), numeric_features])

        return combined

    def train(self, texts: List[str], labels: List[int],
              urls: Optional[List[str]] = None,
              senders: Optional[List[str]] = None) -> Dict:
        """
        Train the AI model on labeled data

        Args:
            texts: List of SMS messages
            labels: List of labels (0=legitimate, 1=phishing)
            urls: Optional list of URLs
            senders: Optional list of senders

        Returns:
            Training metrics dictionary
        """
        print("[*] Training AI model...")

        # Prepare data
        if urls is None:
            urls = [None] * len(texts)
        if senders is None:
            senders = [None] * len(texts)

        # Fit TF-IDF vectorizer on all texts
        self.vectorizer.fit(texts)

        # Extract features for all samples
        X = []
        for text, url, sender in zip(texts, urls, senders):
            features = self._extract_features(text, url, sender)
            X.append(features[0])

        X = np.array(X)
        y = np.array(labels)

        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        # Train ensemble
        self.ensemble.fit(X_train, y_train)
        self.is_trained = True

        # Evaluate on test set
        y_pred = self.ensemble.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)

        # Cross-validation on training set
        cv_scores = cross_val_score(self.ensemble, X_train, y_train, cv=5)

        # Classification report
        report = classification_report(y_test, y_pred,
                                      target_names=['Legitimate', 'Phishing'],
                                      output_dict=True)

        # Confusion matrix
        cm = confusion_matrix(y_test, y_pred)

        print(f"[OK] Model trained successfully!")
        print(f"   - Test Accuracy: {accuracy:.2%}")
        print(f"   - Cross-Validation: {cv_scores.mean():.2%} +/- {cv_scores.std():.2%}")
        print(f"   - Precision (Phishing): {report['Phishing']['precision']:.2%}")
        print(f"   - Recall (Phishing): {report['Phishing']['recall']:.2%}")

        return {
            'accuracy': accuracy,
            'cv_mean': cv_scores.mean(),
            'cv_std': cv_scores.std(),
            'classification_report': report,
            'confusion_matrix': cm.tolist(),
            'test_size': len(y_test)
        }

    def predict(self, text: str, url: Optional[str] = None, sender: Optional[str] = None) -> Dict:
        """
        Predict phishing probability for a message

        Args:
            text: SMS message text
            url: Optional URL in message
            sender: Optional sender info

        Returns:
            Dictionary with classification and confidence
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first or load a trained model.")

        # Extract features
        features = self._extract_features(text, url, sender)

        # Get prediction probabilities
        proba = self.ensemble.predict_proba(features)[0]

        # Get individual model predictions for explainability
        # Access fitted models from ensemble
        rf_estimator = self.ensemble.named_estimators_['random_forest']
        lr_estimator = self.ensemble.named_estimators_['logistic_regression']
        rf_proba = rf_estimator.predict_proba(features)[0][1]
        lr_proba = lr_estimator.predict_proba(features)[0][1]

        # Get explanation (top contributing features)
        explanation = self._explain_prediction(text, url, sender, features)

        return {
            "classification": "phishing" if proba[1] >= 0.5 else "legitimate",
            "confidence": float(proba[1]),  # Phishing probability
            "ai_method": "Random Forest + Logistic Regression Ensemble",
            "probabilities": {
                "legitimate": float(proba[0]),
                "phishing": float(proba[1])
            },
            "model_breakdown": {
                "random_forest": float(rf_proba),
                "logistic_regression": float(lr_proba)
            },
            "explanation": explanation  # NEW: Explainable AI
        }

    def _explain_prediction(self, text: str, url: Optional[str], sender: Optional[str], features: np.ndarray) -> Dict:
        """
        Explain WHY the message was classified as phishing/legitimate
        Returns top contributing features and human-readable explanation
        """
        # Get feature importance from Random Forest
        rf_estimator = self.ensemble.named_estimators_['random_forest']
        feature_importances = rf_estimator.feature_importances_

        # Get feature names
        feature_names = self.vectorizer.get_feature_names_out().tolist()
        feature_names += ['has_url', 'phone_count', 'text_length', 'contact_request', 'urgency_words', 'fear_words']

        # Get feature values for this specific message
        feature_values = features[0]

        # Calculate feature contributions (importance * value)
        contributions = []
        for i, (name, value, importance) in enumerate(zip(feature_names, feature_values, feature_importances)):
            # Include ALL active features, regardless of importance
            # This ensures phone_count, contact_request, etc. are always considered
            if value > 0:  # REMOVED importance threshold
                contributions.append({
                    'feature': name,
                    'value': float(value),
                    'importance': float(importance),
                    'contribution': float(value * importance)
                })

        # Sort by contribution
        contributions.sort(key=lambda x: x['contribution'], reverse=True)

        # Get top features, but ensure we include numeric features if present
        top_features = contributions[:10]  # Get top 10 first

        # Prioritize numeric features for better explainability
        numeric_features = [f for f in top_features if f['feature'] in ['has_url', 'phone_count', 'contact_request', 'urgency_words', 'fear_words']]
        keyword_features = [f for f in top_features if f['feature'] not in ['has_url', 'phone_count', 'text_length', 'contact_request', 'urgency_words', 'fear_words']]

        # Combine: numeric features first, then top keywords
        top_features = (numeric_features + keyword_features)[:5]  # Final top 5

        # Build human-readable explanation
        triggers = []
        reasons = []

        for feat in top_features:
            name = feat['feature']

            # TF-IDF word features (Arabic words)
            if name not in ['has_url', 'phone_count', 'text_length', 'contact_request', 'urgency_words', 'fear_words']:
                triggers.append({
                    'type': 'keyword',
                    'value': name,
                    'weight': round(feat['contribution'], 3),
                    'description_ar': f"الكلمة: {name}",
                    'description_en': f"Keyword: {name}"
                })

            # Numeric features
            elif name == 'has_url':
                if feat['value'] > 0:
                    triggers.append({
                        'type': 'url_present',
                        'value': url,
                        'weight': round(feat['contribution'], 3),
                        'description_ar': "يحتوي على رابط مشبوه",
                        'description_en': "Contains suspicious URL"
                    })
                    reasons.append("Message contains URL")

            elif name == 'phone_count':
                if feat['value'] > 0:
                    phone_nums = self._extract_phone_numbers(text)
                    triggers.append({
                        'type': 'phone_number',
                        'value': phone_nums[0] if phone_nums else 'detected',
                        'weight': round(feat['contribution'], 3),
                        'description_ar': "يحتوي على رقم هاتف",
                        'description_en': "Contains phone number"
                    })
                    reasons.append(f"Contains {int(feat['value'])} phone number(s)")

            elif name == 'contact_request':
                if feat['value'] > 0:
                    triggers.append({
                        'type': 'contact_request',
                        'value': True,
                        'weight': round(feat['contribution'], 3),
                        'description_ar': "يطلب الاتصال أو التواصل",
                        'description_en': "Requests contact/callback"
                    })
                    reasons.append("Asks user to contact/call")

            elif name == 'urgency_words':
                if feat['value'] > 0:
                    triggers.append({
                        'type': 'urgency',
                        'value': int(feat['value']),
                        'weight': round(feat['contribution'], 3),
                        'description_ar': f"كلمات استعجال ({int(feat['value'])})",
                        'description_en': f"Urgency words ({int(feat['value'])})"
                    })
                    reasons.append(f"Uses {int(feat['value'])} urgency word(s)")

            elif name == 'fear_words':
                if feat['value'] > 0:
                    triggers.append({
                        'type': 'fear_tactics',
                        'value': int(feat['value']),
                        'weight': round(feat['contribution'], 3),
                        'description_ar': f"كلمات تخويف ({int(feat['value'])})",
                        'description_en': f"Fear/threat words ({int(feat['value'])})"
                    })
                    reasons.append(f"Uses {int(feat['value'])} fear/threat word(s)")

        # Generate summary explanation (context-aware, not classification-specific)
        if len(reasons) > 0:
            summary_en = "Detected signals: " + ", ".join(reasons[:3])
            summary_ar = "إشارات مكتشفة: " + " و ".join([
                "رابط مشبوه" if "URL" in r else
                "رقم هاتف" if "phone" in r else
                "طلب اتصال" if "contact" in r else
                "استعجال" if "urgency" in r else
                "تخويف" if "fear" in r else r
                for r in reasons[:3]
            ])
        else:
            summary_en = "Analysis based on text patterns and semantic features"
            summary_ar = "التحليل بناءً على أنماط النص والمعاني"

        return {
            'top_triggers': triggers[:5],
            'summary': {
                'en': summary_en,
                'ar': summary_ar
            },
            'confidence_factors': {
                'feature_count': len(triggers),
                'strongest_signal': triggers[0]['type'] if triggers else None,
                'strongest_weight': triggers[0]['weight'] if triggers else 0
            }
        }

    def predict_batch(self, texts: List[str],
                     urls: Optional[List[str]] = None,
                     senders: Optional[List[str]] = None) -> List[str]:
        """Batch prediction for validation"""
        if urls is None:
            urls = [None] * len(texts)
        if senders is None:
            senders = [None] * len(texts)

        predictions = []
        for text, url, sender in zip(texts, urls, senders):
            result = self.predict(text, url, sender)
            predictions.append(result['classification'])

        return predictions

    def get_feature_importance(self, top_n: int = 20) -> List[Tuple[str, float]]:
        """
        Get top important features from Random Forest

        Returns:
            List of (feature_name, importance) tuples
        """
        if not self.is_trained:
            raise ValueError("Model not trained yet")

        # Get feature names from TF-IDF
        feature_names = self.vectorizer.get_feature_names_out().tolist()

        # Add numeric feature names
        feature_names += [
            'has_url', 'phone_count', 'text_length',
            'contact_request', 'urgency_words', 'fear_words'
        ]

        # Get importance scores from Random Forest (access from ensemble)
        # The ensemble stores the fitted estimators
        rf_estimator = self.ensemble.named_estimators_['random_forest']
        importances = rf_estimator.feature_importances_

        # Sort by importance
        feature_importance = sorted(
            zip(feature_names, importances),
            key=lambda x: x[1],
            reverse=True
        )

        return feature_importance[:top_n]

    def save_model(self, path: str = "models/ai_phishing_model.pkl"):
        """Save trained model to disk"""
        if not self.is_trained:
            raise ValueError("Cannot save untrained model")

        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(path), exist_ok=True)

        # Save model and vectorizer
        joblib.dump({
            'ensemble': self.ensemble,
            'vectorizer': self.vectorizer,
            'rf_model': self.rf_model,
            'lr_model': self.lr_model,
            'is_trained': True
        }, path)

        print(f"[OK] Model saved to {path}")

    def load_model(self, path: str = "models/ai_phishing_model.pkl"):
        """Load trained model from disk"""
        if not os.path.exists(path):
            raise FileNotFoundError(f"Model file not found: {path}")

        data = joblib.load(path)

        self.ensemble = data['ensemble']
        self.vectorizer = data['vectorizer']
        self.rf_model = data['rf_model']
        self.lr_model = data['lr_model']
        self.is_trained = data['is_trained']

        print(f"[OK] Model loaded from {path}")


# Global classifier instance
classifier = AIPhishingClassifier()
