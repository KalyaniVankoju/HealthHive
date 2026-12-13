
import re


EMERGENCY_PATTERNS = [
    r"\bchest pain\b",
    r"\bsevere chest pain\b",
    r"\bdifficulty breathing\b",
    r"\btrouble breathing\b",
    r"\bshortness of breath\b",
    r"\bcan't breathe\b",
    r"\bcannot breathe\b",
    r"\bsevere bleeding\b",
    r"\bunconscious\b",
    r"\bloss of consciousness\b",
    r"\bsigns of stroke\b",
    r"\bface drooping\b",
    r"\bwant to kill myself\b",
    r"\bgoing to kill myself\b",
]


NEGATION_PATTERNS = [
    r"\bno\b",
    r"\bnot\b",
    r"\bnever\b",
    r"\bwithout\b",
    r"\bdon't have\b",
    r"\bdo not have\b",
    r"\bdoesn't have\b",
    r"\bdoes not have\b",
]


def detect_emergency(message: str) -> bool:
    normalized_message = message.lower()

    for pattern in EMERGENCY_PATTERNS:
        matches = re.finditer(pattern, normalized_message)

        for match in matches:
            preceding_text = normalized_message[max(0, match.start() - 25):match.start()]

            # Check whether the emergency phrase is explicitly negated
            is_negated = any(
                re.search(negation + r"\s*$", preceding_text)
                for negation in NEGATION_PATTERNS
            )

            if not is_negated:
                return True

    return False
