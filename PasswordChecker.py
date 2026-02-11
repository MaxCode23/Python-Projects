def has_digit(s: str) -> bool:
    for ch in s:
        if ch.isdigit():
            return True
    return False

def has_upper(s: str) -> bool:
    for ch in s:
        if ch.isupper():
            return True
    return False

def password_strength(password: str) -> str:
    length_ok = len(password) >= 8
    digit_ok = has_digit(password)
    upper_ok = has_upper(password)

    # Rules (simple and clear)
    if not length_ok:
        return "Weak"
    if length_ok and digit_ok and upper_ok:
        return "Strong"
    if length_ok and digit_ok:
        return "Medium"
    return "Weak"

if __name__ == "__main__":
    pw = input("Enter a password: ")
    print(password_strength(pw))
