"""Password Strength Checker — educational local-only assessment."""
import getpass
import string

COMMON_PASSWORDS = {
    "password", "password123", "12345678", "qwerty123",
    "admin123", "letmein", "welcome123"
}

def assess_password(password: str) -> dict:
    """Return a transparent strength assessment without retaining the password."""
    checks = {
        "At least 8 characters": len(password) >= 8,
        "Contains an uppercase letter": any(c.isupper() for c in password),
        "Contains a lowercase letter": any(c.islower() for c in password),
        "Contains a number": any(c.isdigit() for c in password),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Does not contain whitespace": not any(c.isspace() for c in password),
    }
    score = sum(checks.values())
    normalized = password.casefold()
    common = normalized in COMMON_PASSWORDS
    if len(password) < 8 or common:
        level = "WEAK"
    elif score >= 6:
        level = "STRONG"
    else:
        level = "MEDIUM"
    suggestions = [label for label, passed in checks.items() if not passed]
    if common:
        suggestions.append("Avoid common or predictable passwords")
    return {"level": level, "score": score, "total": len(checks),
            "checks": checks, "suggestions": suggestions, "common": common}

def main():
    print("=== PASSWORD STRENGTH CHECKER ===")
    print("Input is assessed locally and is not saved or displayed.")
    try:
        password = getpass.getpass("Enter a test password: ")
    except (EOFError, KeyboardInterrupt):
        print("\nCancelled.")
        return
    if not password:
        print("No password entered.")
        return
    result = assess_password(password)
    print(f"\nStrength: {result['level']} ({result['score']}/{result['total']} checks)")
    for label, passed in result["checks"].items():
        print(f"  [{'PASS' if passed else 'FAIL'}] {label}")
    if result["common"]:
        print("  [FAIL] Password matches a small built-in list of common examples")
    if result["suggestions"]:
        print("\nSuggestions:")
        for item in result["suggestions"]:
            print(f" - {item}")
    print("\nSecurity note: this is a basic educational checker, not a password-cracking or breach-checking service.")
    print("Use a unique passphrase and a password manager; enable MFA where available.")

if __name__ == "__main__":
    main()
