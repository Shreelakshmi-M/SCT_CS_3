import string
COMMON_PASSWORDS = {
    "password", "123456", "qwerty", "letmein", "admin",
    "password123", "12345678", "iloveyou", "abc123"
}

def assess_password_strength(password):
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)
    length = len(password)

    score = 0
    if length >= 8:
        score += 1
    if length >= 12:
        score += 1  
    score += has_upper + has_lower + has_digit + has_special
  
    unique_chars = len(set(password))
    repetition_ratio = unique_chars / len(password) if len(password) else 0
    if repetition_ratio < 0.7:
        score -= 1  

    is_common = password.lower() in COMMON_PASSWORDS
  
    char_variety = sum([
        bool(set(password) & set(string.ascii_lowercase)),
        bool(set(password) & set(string.ascii_uppercase)),
        bool(set(password) & set(string.digits)),
        bool(set(password) & set(string.punctuation))
    ])
    if char_variety == 4 and length >= 12:
        score += 1  

    score = max(0, min(score, 7))

    print("\nPassword Analysis:")
    print(f"- Length: {length} characters")
    print(f"- Contains uppercase: {'Yes' if has_upper else 'No'}")
    print(f"- Contains lowercase: {'Yes' if has_lower else 'No'}")
    print(f"- Contains digits: {'Yes' if has_digit else 'No'}")
    print(f"- Contains special characters: {'Yes' if has_special else 'No'}")
    print(f"- Repetition ratio: {repetition_ratio:.2f}")
    print(f"- Common password: {'Yes' if is_common else 'No'}")

    return score, is_common

def display_strength(score, is_common):
    print("\nPassword Strength:", end=" ")
    if is_common:
        print("Very Weak (Common password)")
    elif score >= 6:
        print("Excellent ")
    elif score >= 5:
        print("Very Strong ")
    elif score >= 4:
        print("Strong ")
    elif score >= 3:
        print("Moderate ️")
    else:
        print("Weak ")

def main():
    password = input("Enter your password: ").strip()
    score, is_common = assess_password_strength(password)
    display_strength(score, is_common)

    print("\n🔧 Suggestions:")
    if len(password) < 12:
        print("- Use at least 12 characters for better security.")
    if not any(c.isupper() for c in password):
        print("- Add uppercase letters.")
    if not any(c.islower() for c in password):
        print("- Add lowercase letters.")
    if not any(c.isdigit() for c in password):
        print("- Include some numbers.")
    if not any(c in string.punctuation for c in password):
        print("- Use special characters like @, #, $, etc.")
    if is_common:
        print("- Avoid common passwords like 'password123'.")

# Run the tool
if __name__ == "__main__":
    main()
