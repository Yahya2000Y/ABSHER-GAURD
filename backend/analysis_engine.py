"""
Absher Guard - Analysis Engine
Hybrid AI + Rule-Based System
- AI: 70% weight (TF-IDF + Random Forest + Logistic Regression)
- Rules: 30% weight (Official domain/sender verification)
"""

import re
import os
from urllib.parse import urlparse
from typing import Dict, List, Optional, Tuple
from saudi_dataset import (
    OFFICIAL_DOMAINS,
    OFFICIAL_SENDERS,
    CONTACT_REQUEST_PHRASES,
    URGENCY_WORDS_HIGH,
    URGENCY_WORDS_MEDIUM,
    FEAR_WORDS,
    FINANCIAL_THREAT_WORDS,
    CREDENTIAL_REQUEST_WORDS,
    PHISHING_SAMPLES
)

# Import AI classifier
try:
    from ai_classifier import AIPhishingClassifier
    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False
    print("[WARNING] AI classifier not available - using rules only")


class AbsherGuardAnalyzer:
    """
    Saudi-specific phishing detection engine
    HYBRID SYSTEM: AI (70%) + Rules (30%)
    """

    def __init__(self):
        self.official_domains = set(OFFICIAL_DOMAINS)
        self.official_senders = set(OFFICIAL_SENDERS)
        self.known_phishing_patterns = self._load_known_patterns()

        # Load AI model
        self.ai_classifier = None
        self.ai_enabled = False

        if AI_AVAILABLE:
            try:
                self.ai_classifier = AIPhishingClassifier()
                model_path = "models/ai_phishing_model.pkl"

                if os.path.exists(model_path):
                    self.ai_classifier.load_model(model_path)
                    self.ai_enabled = True
                    print("[OK] AI model loaded - Hybrid mode enabled (AI 70% + Rules 30%)")
                else:
                    print(f"[WARNING] AI model not found at {model_path}")
                    print("[WARNING] Run 'python train_model.py' to train the AI model")
                    print("[WARNING] Falling back to rules-only mode")
            except Exception as e:
                print(f"[ERROR] Failed to load AI model: {e}")
                print("[WARNING] Falling back to rules-only mode")
                self.ai_enabled = False
        else:
            print("[WARNING] AI libraries not installed - using rules only")

    def _load_known_patterns(self) -> List[Dict]:
        """Load known phishing patterns from dataset"""
        return PHISHING_SAMPLES

    def analyze_message(
        self,
        text: str,
        url: Optional[str] = None,
        sender: Optional[str] = None
    ) -> Dict:
        """
        HYBRID AI + RULE-BASED ANALYSIS
        - AI: 70% weight (primary classifier)
        - Rules: 30% weight (official verification)

        Returns: {
            "classification": "legitimate" or "phishing",
            "confidence": int (0-100),
            "ai_confidence": int (0-100) or None,
            "rule_confidence": int (0-100),
            "indicators": List[str],
            "recommendation": str,
            "performance": Dict (timing metrics)
        }
        """
        import time

        # Start timing
        start_time = time.time()

        # Extract URL from text if not provided
        if not url:
            url = self._extract_url(text)

        # STAGE 1: Official Domain/Sender Check (Rules - Quick Exit)
        is_official_sender = False
        if sender:
            for official in self.official_senders:
                if official.lower() in sender.lower():
                    is_official_sender = True
                    break

        # Official sender + no suspicious URL = trusted
        if is_official_sender and (not url or url == ""):
            return {
                "classification": "legitimate",
                "confidence": 0,
                "ai_confidence": None,
                "rule_confidence": 0,
                "ai_method": None,
                "ai_enabled": False,
                "explanation": None,
                "performance": None,
                "indicators": [],
                "recommendation": self._get_recommendation(False, url),
                "extracted_url": url,
                "sender": sender
            }

        # Check if domain is official
        is_official_domain = False
        if url:
            try:
                parsed = urlparse(url)
                domain = parsed.netloc.lower()
                if domain in self.official_domains:
                    is_official_domain = True
            except:
                pass

        # Official domain = trusted
        if is_official_domain:
            return {
                "classification": "legitimate",
                "confidence": 0,
                "ai_confidence": None,
                "rule_confidence": 0,
                "ai_method": None,
                "ai_enabled": False,
                "explanation": None,
                "performance": None,
                "indicators": [],
                "recommendation": self._get_recommendation(False, url),
                "extracted_url": url,
                "sender": sender
            }

        # STAGE 2: Rule-Based Scoring (for fusion)
        rules_start = time.time()
        rule_confidence = self._calculate_rule_confidence(text, url, sender)
        rules_time = (time.time() - rules_start) * 1000

        # STAGE 3: AI Prediction (PRIMARY METHOD - 70% weight)
        ai_result = None
        ai_confidence = 0.0
        ai_method = None
        ai_time = 0.0

        if self.ai_enabled and self.ai_classifier:
            try:
                ai_start = time.time()
                ai_result = self.ai_classifier.predict(text, url, sender)
                ai_time = (time.time() - ai_start) * 1000
                ai_confidence = ai_result["confidence"]
                ai_method = ai_result.get("ai_method", "AI Model")
                ai_explanation = ai_result.get("explanation", None)  # NEW: Get explanation
            except Exception as e:
                print(f"[ERROR] AI prediction failed: {e}")
                # Fallback to rules
                ai_confidence = rule_confidence
                ai_explanation = None
        else:
            # No AI available - use rules only
            ai_confidence = rule_confidence
            ai_explanation = None

        # STAGE 4: Ensemble Fusion (AI 70% + Rules 30%)
        final_confidence = (ai_confidence * 0.70) + (rule_confidence * 0.30)

        # OPTION B: Confidence Calibration - Reduce false positives for phone-only messages
        # If message contains phone number but lacks strong threat signals, apply penalty
        phone_numbers = self._extract_phone_numbers(text)
        if phone_numbers and not self._has_strong_threat_signals(text, url):
            # Apply 30% penalty for phone without strong threats
            # This helps legitimate messages (condolences, personal sharing, delivery)
            final_confidence = final_confidence * 0.70
            # Track that calibration was applied (for debugging)
            calibration_applied = True
        else:
            calibration_applied = False

        # Binary classification
        is_phishing = final_confidence >= 0.50

        # Collect indicators
        indicators = self._collect_indicators(text, url, sender)

        # Calculate total time
        total_time = (time.time() - start_time) * 1000

        return {
            "classification": "phishing" if is_phishing else "legitimate",
            "confidence": int(final_confidence * 100),  # User-facing (0-100)

            # AI/Rule breakdown (for judges/debugging)
            "ai_confidence": int(ai_confidence * 100) if ai_result else None,
            "rule_confidence": int(rule_confidence * 100),
            "ai_method": ai_method,
            "ai_enabled": self.ai_enabled,

            # NEW: Explainable AI
            "explanation": ai_explanation if ai_explanation else None,

            # NEW: Performance Metrics
            "performance": {
                "total_time_ms": round(total_time, 2),
                "ai_time_ms": round(ai_time, 2) if ai_time > 0 else None,
                "rules_time_ms": round(rules_time, 2),
                "message_length": len(text),
                "has_url": 1 if url else 0
            },

            "indicators": indicators,
            "recommendation": self._get_recommendation(is_phishing, url),
            "extracted_url": url,
            "sender": sender
        }

    def _calculate_rule_confidence(self, text: str, url: Optional[str], sender: Optional[str]) -> float:
        """
        Calculate rule-based confidence score (0.0 to 1.0)
        This is the old 7-layer system
        """
        domain_score = self._analyze_domain(url) if url else 0
        language_score = self._analyze_arabic_language(text)
        urgency_score = self._analyze_urgency(text)
        fear_score = self._analyze_fear_tactics(text)
        credential_score = self._analyze_credential_requests(text)
        pattern_score = self._analyze_known_patterns(text, url)
        sender_score = self._analyze_sender_and_contact(text, sender)

        # Weighted scoring
        if url:
            total_score = (
                domain_score * 3 +
                language_score * 2 +
                urgency_score * 1.5 +
                fear_score * 2 +
                credential_score * 1.5 +
                pattern_score * 2 +
                sender_score * 1.5
            )
            max_possible = 13.5
        else:
            total_score = (
                language_score * 2.5 +
                urgency_score * 2 +
                fear_score * 2.5 +
                credential_score * 2 +
                pattern_score * 2 +
                sender_score * 3
            )
            max_possible = 14

        return min(total_score / max_possible, 1.0)

    def _collect_indicators(self, text: str, url: Optional[str], sender: Optional[str]) -> List[str]:
        """Collect threat indicators"""
        indicators = []

        if url and self._analyze_domain(url) > 0:
            indicators.append("fake_domain")
        if self._analyze_arabic_language(text) > 0.5:
            indicators.append("suspicious_language")
        if self._analyze_urgency(text) > 0.5:
            indicators.append("urgency_tactics")
        if self._analyze_fear_tactics(text) > 0.5:
            indicators.append("fear_tactics")
        if self._analyze_credential_requests(text) > 0.5:
            indicators.append("credential_request")
        if self._analyze_known_patterns(text, url) > 0:
            indicators.append("known_scam_pattern")
        if self._analyze_sender_and_contact(text, sender) > 0.5:
            indicators.append("suspicious_sender_or_contact")

        return indicators

    def _extract_url(self, text: str) -> Optional[str]:
        """Extract URL from message text"""
        url_pattern = r'https?://[^\s\u0600-\u06FF]+'
        matches = re.findall(url_pattern, text)
        return matches[0] if matches else None

    def _analyze_domain(self, url: str) -> float:
        """
        Layer 1: Domain Analysis
        Returns 0-1 score (1 = definitely fake)
        """
        if not url:
            return 0

        try:
            parsed = urlparse(url)
            domain = parsed.netloc.lower()

            # Check if official domain
            if domain in self.official_domains:
                return 0  # Legitimate

            # Check for typosquatting
            typosquatting_score = self._check_typosquatting(domain)
            if typosquatting_score > 0.7:
                return 1  # Definitely fake

            # Non-official but not obvious typosquatting
            return 0.6

        except Exception:
            return 0.5

    def _check_typosquatting(self, domain: str) -> float:
        """
        Check if domain is similar to official domains (typosquatting)
        Returns similarity score 0-1
        """
        suspicious_keywords = [
            "absher", "abcher", "ابشر", "moi", "gov", "saudi",
            "stc", "rajhi", "ahli", "zatca", "nafath", "iqama"
        ]

        domain_lower = domain.lower()

        # Check if domain contains official keywords but isn't official
        for keyword in suspicious_keywords:
            if keyword in domain_lower:
                # Check if it's NOT in official domains
                if domain not in self.official_domains:
                    return 0.95  # Very high typosquatting probability

        # Check for suspicious TLDs with Saudi keywords
        if any(keyword in domain_lower for keyword in ["absher", "moi", "gov"]):
            if not domain_lower.endswith('.sa'):
                return 0.9  # Suspicious - Saudi service should use .sa

        return 0

    def _analyze_arabic_language(self, text: str) -> float:
        """
        Layer 2: Arabic Language Pattern Analysis
        Returns 0-1 score (1 = very suspicious language)
        """
        text_lower = text.lower()
        suspicious_score = 0

        # Check for common phishing phrases
        phishing_phrases = [
            "تم ايقاف حسابك",
            "يرجى تحديث بياناتك",
            "حسابك معرض للايقاف",
            "تم تعليق",
            "يرجى التحقق",
            "اعد التفعيل",
            "قد يتم حذف",
            "مطلوب منك",
            "يجب عليك"
        ]

        for phrase in phishing_phrases:
            if phrase in text:
                suspicious_score += 0.3

        return min(suspicious_score, 1.0)

    def _analyze_urgency(self, text: str) -> float:
        """
        Layer 3: Urgency Detection
        Returns 0-1 score
        """
        score = 0

        # High urgency words
        for word in URGENCY_WORDS_HIGH:
            if word in text:
                score += 0.3

        # Medium urgency words
        for word in URGENCY_WORDS_MEDIUM:
            if word in text:
                score += 0.15

        # Time pressure patterns
        time_patterns = [
            r'\d+\s*(ساعة|ساعات|يوم|يومين|ايام)',
            r'خلال\s*\d+',
            r'قبل\s*\d+'
        ]

        for pattern in time_patterns:
            if re.search(pattern, text):
                score += 0.2

        return min(score, 1.0)

    def _analyze_fear_tactics(self, text: str) -> float:
        """
        Layer 4: Fear Tactics Detection
        Returns 0-1 score
        """
        score = 0

        for word in FEAR_WORDS:
            if word in text:
                score += 0.2

        # Extreme fear phrases
        extreme_phrases = [
            "ترحيل", "سحب رخصة", "حذف نهائي", "قرار قضائي",
            "بلاغ ضدك", "منع سفر"
        ]

        for phrase in extreme_phrases:
            if phrase in text:
                score += 0.4

        return min(score, 1.0)

    def _analyze_credential_requests(self, text: str) -> float:
        """
        Layer 5: Credential/Data Request Detection
        Returns 0-1 score
        """
        score = 0

        for word in CREDENTIAL_REQUEST_WORDS:
            if word in text:
                score += 0.2

        for word in FINANCIAL_THREAT_WORDS:
            if word in text:
                score += 0.2

        return min(score, 1.0)

    def _analyze_known_patterns(self, text: str, url: Optional[str]) -> float:
        """
        Layer 6: Known Pattern Matching
        Check against database of known scams
        Returns 0-1 score
        """
        # Check if URL matches known phishing URLs
        if url:
            for pattern in self.known_phishing_patterns:
                if pattern.get("url") and pattern["url"] in url:
                    return 1.0

        # Check for text similarity (simple keyword matching)
        text_lower = text.lower()
        match_count = 0

        for pattern in self.known_phishing_patterns:
            pattern_text = pattern.get("text_ar", "").lower()
            # Count common words (simple similarity)
            pattern_words = set(pattern_text.split())
            text_words = set(text_lower.split())
            common_words = pattern_words.intersection(text_words)

            if len(common_words) >= 5:  # At least 5 common words
                match_count += 1

        if match_count > 0:
            return min(match_count * 0.3, 1.0)

        return 0

    def _analyze_sender_and_contact(self, text: str, sender: Optional[str]) -> float:
        """
        Layer 7: Sender and Contact Request Analysis
        Returns 0-1 score (1 = very suspicious sender/contact request)
        """
        score = 0.0

        # Check 1: Sender validation
        if sender:
            # If sender is official, return 0 (this should have been caught earlier)
            for official in self.official_senders:
                if official.lower() in sender.lower():
                    return 0.0  # Official sender

            # Check if sender looks suspicious
            # Unknown/long phone numbers without official name
            if re.match(r'^\+?\d{10,15}$', sender):
                # Just a phone number, no name - slightly suspicious
                score += 0.3
        else:
            # No sender provided - slightly suspicious for important messages
            score += 0.2

        # Check 2: Extract phone numbers from message text
        phone_numbers = self._extract_phone_numbers(text)
        if phone_numbers:
            score += 0.3  # Message contains phone number(s)

        # Check 3: Contact request phrases
        text_lower = text.lower()
        for phrase in CONTACT_REQUEST_PHRASES:
            if phrase in text:
                score += 0.4  # Asking user to call/contact is suspicious

        # Check 4: WhatsApp/Telegram mentions (common in scams)
        if any(word in text_lower for word in ["whatsapp", "واتساب", "telegram", "تلجرام"]):
            score += 0.3

        return min(score, 1.0)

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

    def _has_strong_threat_signals(self, text: str, url: Optional[str]) -> bool:
        """
        Check if message has strong threat signals (for Option B calibration)
        Strong threats indicate likely phishing, even with phone number

        Returns True if ANY of these are present:
        - Has URL (phishing often includes links)
        - Multiple urgency words (≥2)
        - Multiple fear words (≥2)
        - Account threat keywords
        - Deadline/time pressure patterns
        """
        # 1. Has URL = strong signal
        if url:
            return True

        text_lower = text.lower()

        # 2. Count urgency words
        urgency_count = 0
        for word in URGENCY_WORDS_HIGH:
            if word in text_lower:
                urgency_count += 1
        for word in URGENCY_WORDS_MEDIUM:
            if word in text_lower:
                urgency_count += 0.5

        if urgency_count >= 2:
            return True

        # 3. Count fear/threat words
        fear_count = 0
        for word in FEAR_WORDS:
            if word in text_lower:
                fear_count += 1

        if fear_count >= 2:
            return True

        # 4. Account threat keywords (direct threats to account/service)
        # Check for account-related + threat combination (more flexible)
        account_keywords = ["حسابك", "حسابك في", "بطاقتك", "خدمتك", "account"]
        threat_keywords = ["ايقاف", "سيتم إيقافه", "ستوقف", "تعليق", "حظر", "حذف", "الغاء", "suspended", "blocked"]

        has_account = any(keyword in text_lower for keyword in account_keywords)
        has_threat = any(keyword in text_lower for keyword in threat_keywords)

        if has_account and has_threat:
            return True

        # 5. Deadline patterns (strong time pressure)
        deadline_patterns = [
            r'خلال\s*\d+\s*(ساعة|ساعات|يوم)',  # within X hours/days
            r'قبل\s*\d+\s*(ساعة|ساعات|يوم)',  # before X hours/days
            r'في\s*غضون\s*\d+',  # within X
            r'لديك\s*\d+\s*(ساعة|ساعات|يوم)',  # you have X hours/days
        ]
        for pattern in deadline_patterns:
            if re.search(pattern, text):
                return True

        # No strong threat signals found
        return False

    def _get_recommendation(self, is_phishing: bool, url: Optional[str]) -> str:
        """Generate recommendation based on classification"""
        if is_phishing:
            return (
                "⚠️ هذه الرسالة مشبوهة - لا تتفاعل معها\n"
                "This message is suspicious - Do not interact with it\n\n"
                "• لا تضغط على أي روابط / Do not click any links\n"
                "• لا تشارك معلوماتك الشخصية / Do not share personal information\n"
                "• احذف الرسالة فورا / Delete the message immediately"
            )
        else:
            return (
                "✅ هذه الرسالة تبدو آمنة\n"
                "This message appears safe\n\n"
                "• تأكد دائما من المصدر / Always verify the source\n"
                "• في حال الشك، تواصل مع الجهة مباشرة / If in doubt, contact the entity directly"
            )


# Initialize analyzer instance
analyzer = AbsherGuardAnalyzer()
