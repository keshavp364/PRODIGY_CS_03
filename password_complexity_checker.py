import re

def check_password_strength(password):
    strength_points = 0
    feedback = []

    # Criteria checks
    if len(password) >= 8:
        strength_points += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if re.search(r'[A-Z]', password):
        strength_points += 1
    else:
        feedback.append("Include at least one uppercase letter.")

    if re.search(r'[a-z]', password):
        strength_points += 1
    else:
        feedback.append("Include at least one lowercase letter.")

    if re.search(r'\d', password):
        strength_points += 1
    else:
        feedback.append("Include at least one number.")

    if re.search(r'[@$!%*?&^#_+=-]', password):
        strength_points += 1
    else:
        feedback.append("Include at least one special character (@$!%*?&^#_+=-).")

    # Strength assessment
    if strength_points == 5:
        strength = "Very Strong"
    elif strength_points == 4:
        strength = "Strong"
    elif strength_points == 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    return strength, feedback


# Example usage
if __name__ == "__main__":
    pwd = input("Enter a password to check: ")
    strength, tips = check_password_strength(pwd)

    print(f"\nPassword Strength: {strength}")
    if tips:
        print("Suggestions to improve:")
        for t in tips:
            print(f" - {t}")
