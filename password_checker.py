"""
Password Strength Checker
Evaluates password strength based on length, character variety, and common
weaknesses, then gives a rating with actionable feedback.

Author: Arpit Sharma
License: MIT
"""

import re
import getpass
import string

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123", "letmein",
    "monkey", "111111", "iloveyou", "admin", "welcome", "password1",
    "123123", "1234567890", "dragon", "football", "master", "login",
}


def check_length(password):
    """Return a score contribution and feedback for password length."""
    length = len(password)
    if length >= 16:
        return 2, None
    if length >= 12:
        return 1.5, None
    if length >= 8:
        return 1, None
    return 0, "Use at least 8 characters (12+ is recommended)."


def has_uppercase(password):
    return any(c.isupper() for c in password)


def has_lowercase(password):
    return any(c.islower() for c in password)


def has_digit(password):
    return any(c.isdigit() for c in password)


def has_special_char(password):
    specials = string.punctuation
    return any(c in specials for c in password)


def has_common_pattern(password):
    """Detect common weak patterns: sequences, repeats, common passwords."""
    lowered = password.lower()

    if lowered in COMMON_PASSWORDS:
        return True

    # Repeated character, e.g. "aaaa" or "1111"
    if re.search(r"(.)\1{3,}", password):
        return True

    # Simple ascending/descending numeric or alphabetic sequences
    sequences = ["0123456789", "abcdefghijklmnopqrstuvwxyz"]
    for seq in sequences:
        for i in range(len(seq) - 3):
            chunk = seq[i:i + 4]
            if chunk in lowered or chunk[::-1] in lowered:
                return True

    return False


def check_password_strength(password):
    """
    Analyse a password and return a dict with:
      - score: numeric score (0-6)
      - rating: 'Very Weak' | 'Weak' | 'Moderate' | 'Strong' | 'Very Strong'
      - feedback: list of improvement suggestions
    """
    feedback = []
    score = 0

    length_score, length_feedback = check_length(password)
    score += length_score
    if length_feedback:
        feedback.append(length_feedback)

    if has_uppercase(password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if has_lowercase(password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if has_digit(password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    if has_special_char(password):
        score += 1
    else:
        feedback.append("Add at least one special character (e.g. ! @ # $ %).")

    if has_common_pattern(password):
        score = max(0, score - 2)
        feedback.append("Avoid common passwords, repeated characters, or simple sequences.")

    rating = _rating_from_score(score)

    return {
        "score": round(score, 1),
        "max_score": 6,
        "rating": rating,
        "feedback": feedback,
    }


def _rating_from_score(score):
    if score <= 1:
        return "Very Weak"
    if score <= 2.5:
        return "Weak"
    if score <= 4:
        return "Moderate"
    if score <= 5:
        return "Strong"
    return "Very Strong"


def print_result(password, result):
    bar_length = 20
    filled = int(bar_length * (result["score"] / result["max_score"]))
    bar = "█" * filled + "░" * (bar_length - filled)

    print(f"\nPassword: {'*' * len(password)}")
    print(f"Strength: [{bar}] {result['rating']} ({result['score']}/{result['max_score']})")

    if result["feedback"]:
        print("\nSuggestions to improve:")
        for tip in result["feedback"]:
            print(f"  - {tip}")
    else:
        print("\nGreat job! This is a strong password.")
    print()


def main():
    print("========== Password Strength Checker ==========")
    print("Your password is not stored or transmitted anywhere.\n")

    try:
        password = getpass.getpass("Enter a password to check (input hidden): ")
    except Exception:
        # Fallback for environments where hidden input isn't supported
        password = input("Enter a password to check: ")

    if not password:
        print("No password entered. Exiting.")
        return

    result = check_password_strength(password)
    print_result(password, result)


if __name__ == "__main__":
    main()
