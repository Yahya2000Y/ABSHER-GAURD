"""
Data Augmentation for AI Training
Generates synthetic training samples from existing dataset
"""

import random
import re
from typing import List, Dict, Tuple
from saudi_dataset import PHISHING_SAMPLES, LEGITIMATE_SAMPLES


class ArabicDataAugmenter:
    """Generate augmented Arabic SMS samples for training"""

    def __init__(self):
        # Arabic synonyms for augmentation
        self.urgency_synonyms = {
            "فوري": ["عاجل", "مستعجل", "سريع", "حالا"],
            "عاجل": ["فوري", "مستعجل", "الآن"],
            "الآن": ["حالا", "فورا", "عاجل"],
            "فورا": ["الآن", "حالا", "عاجل"],
        }

        self.fear_synonyms = {
            "ايقاف": ["تعليق", "حظر", "حذف", "إيقاف"],
            "تعليق": ["ايقاف", "حظر", "إيقاف"],
            "حظر": ["ايقاف", "تعليق", "منع", "حضر"],
            "حذف": ["الغاء", "ازالة", "إلغاء"],
        }

        self.contact_synonyms = {
            "اتصل": ["تواصل", "راسل", "اتصال"],
            "تواصل": ["اتصل", "راسل", "للتواصل"],
            "راسل": ["اتصل", "تواصل", "للمراسلة"],
        }

        self.banking_synonyms = {
            "حسابك": ["حسابك البنكي", "الحساب", "حسابكم"],
            "بنكي": ["المصرفي", "البنكي"],
            "مبلغ": ["مبلغ", "رصيد", "قيمة"],
        }

    def augment_text(self, text: str, num_variations: int = 3) -> List[str]:
        """
        Generate variations of a text using synonym replacement
        """
        variations = [text]  # Original

        for _ in range(num_variations):
            new_text = text

            # Replace urgency words
            for word, synonyms in self.urgency_synonyms.items():
                if word in new_text:
                    new_text = new_text.replace(word, random.choice(synonyms), 1)

            # Replace fear words
            for word, synonyms in self.fear_synonyms.items():
                if word in new_text:
                    new_text = new_text.replace(word, random.choice(synonyms), 1)

            # Replace contact words
            for word, synonyms in self.contact_synonyms.items():
                if word in new_text:
                    new_text = new_text.replace(word, random.choice(synonyms), 1)

            # Replace banking words
            for word, synonyms in self.banking_synonyms.items():
                if word in new_text:
                    new_text = new_text.replace(word, random.choice(synonyms), 1)

            if new_text != text and new_text not in variations:
                variations.append(new_text)

        return variations

    def augment_phone_number(self, text: str) -> str:
        """Replace phone numbers with variations"""
        # Saudi phone patterns
        patterns = [
            (r'05\d{8}', lambda: f"05{random.randint(10000000, 99999999)}"),
            (r'\+966\d{9}', lambda: f"+966{random.randint(500000000, 599999999)}"),
            (r'9665\d{8}', lambda: f"9665{random.randint(10000000, 99999999)}"),
        ]

        for pattern, generator in patterns:
            if re.search(pattern, text):
                text = re.sub(pattern, str(generator()), text, count=1)

        return text

    def augment_url(self, url: str) -> str:
        """Generate variations of URLs"""
        if not url:
            return url

        variations = [
            url.replace("https://", "http://"),
            url.replace(".com", ".net"),
            url.replace(".net", ".org"),
            url.replace("-", "_"),
            url + "/secure",
            url + "/verify",
        ]

        return random.choice([url] + variations)


def augment_phishing_samples(target_count: int = 200) -> List[Dict]:
    """
    Generate augmented phishing samples
    Target: 200 samples from 50 originals
    """
    augmenter = ArabicDataAugmenter()
    augmented = []

    # Start with originals
    for sample in PHISHING_SAMPLES:
        augmented.append({
            'text': sample['text_ar'],
            'url': sample.get('url'),
            'sender': sample.get('sender'),
            'label': 1  # Phishing
        })

    # Generate variations until we reach target
    while len(augmented) < target_count:
        # Pick random original sample
        original = random.choice(PHISHING_SAMPLES)
        text = original['text_ar']

        # Generate text variations
        text_variations = augmenter.augment_text(text, num_variations=2)

        for variation in text_variations[1:]:  # Skip original
            if len(augmented) >= target_count:
                break

            # Add phone number variation
            if random.random() > 0.5:
                variation = augmenter.augment_phone_number(variation)

            # Add URL variation
            url = augmenter.augment_url(original.get('url'))

            augmented.append({
                'text': variation,
                'url': url,
                'sender': original.get('sender'),
                'label': 1  # Phishing
            })

    return augmented[:target_count]


def augment_legitimate_samples(target_count: int = 100) -> List[Dict]:
    """
    Generate augmented legitimate samples
    Target: 100 samples from 20 originals
    """
    augmenter = ArabicDataAugmenter()
    augmented = []

    # Start with originals
    for sample in LEGITIMATE_SAMPLES:
        augmented.append({
            'text': sample['text_ar'],
            'url': sample.get('url'),
            'sender': sample.get('sender'),
            'label': 0  # Legitimate
        })

    # Generate variations
    while len(augmented) < target_count:
        original = random.choice(LEGITIMATE_SAMPLES)
        text = original['text_ar']

        # Legitimate messages: less variation (just phone/transaction numbers)
        new_text = augmenter.augment_phone_number(text)

        # Change transaction amounts
        new_text = re.sub(r'\d{3,5}\s*ريال',
                         f"{random.randint(100, 9999)} ريال",
                         new_text)

        if new_text != text:
            augmented.append({
                'text': new_text,
                'url': original.get('url'),
                'sender': original.get('sender'),
                'label': 0  # Legitimate
            })

    return augmented[:target_count]


def generate_full_dataset() -> Tuple[List[str], List[int]]:
    """
    Generate complete augmented dataset
    Returns: (texts, labels)
    """
    print("[*] Generating augmented dataset...")

    # Generate augmented samples
    phishing = augment_phishing_samples(target_count=200)
    legitimate = augment_legitimate_samples(target_count=100)

    # Combine
    all_samples = phishing + legitimate
    random.shuffle(all_samples)

    # Extract texts and labels
    texts = [s['text'] for s in all_samples]
    labels = [s['label'] for s in all_samples]

    print(f"[OK] Generated {len(texts)} samples:")
    print(f"   - Phishing: {sum(labels)} samples")
    print(f"   - Legitimate: {len(labels) - sum(labels)} samples")

    return texts, labels, all_samples


def get_metadata_features(samples: List[Dict]) -> List[Dict]:
    """Extract metadata features for training"""
    features = []

    for sample in samples:
        features.append({
            'has_url': 1 if sample.get('url') else 0,
            'has_sender': 1 if sample.get('sender') else 0,
            'text_length': len(sample['text']),
        })

    return features


if __name__ == "__main__":
    # Test augmentation
    texts, labels, samples = generate_full_dataset()

    print("\n[*] Sample augmented phishing message:")
    phishing_sample = [s for s in samples if s['label'] == 1][5]
    print(f"   {phishing_sample['text'][:100]}...")

    print("\n[*] Sample augmented legitimate message:")
    legit_sample = [s for s in samples if s['label'] == 0][5]
    print(f"   {legit_sample['text'][:100]}...")
