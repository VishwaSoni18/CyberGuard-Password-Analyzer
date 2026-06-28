password = input("Enter your password: ")

length = len(password)
score = 0

has_upper = False
has_lower = False
has_number = False
has_special = False

# Check each character
for char in password:
    if char.isupper():
        has_upper = True

    if char.islower():
        has_lower = True

    if char.isdigit():
        has_number = True

    if not char.isalnum():
        has_special = True

# Display basic information
print("\n----- Password Analysis -----")
print("Password Length:", length)

if length < 8:
    print("❌ Weak Password - Too Short")
else:
    print("✅ Good Password Length")

if has_upper:
    print("✅ Contains an uppercase letter")
else:
    print("❌ No uppercase letter found")

if has_lower:
    print("✅ Contains a lowercase letter")
else:
    print("❌ No lowercase letter found")

if has_number:
    print("✅ Contains a number")
else:
    print("❌ No number found")

if has_special:
    print("✅ Contains a special character")
else:
    print("❌ No special character found")

# Calculate score
if length >= 8:
    score += 1

if has_upper:
    score += 1

if has_lower:
    score += 1

if has_number:
    score += 1

if has_special:
    score += 1

# Display score
print("\nPassword Score:", score, "/5")

# Display strength
if score <= 2:
    print("🔴 Password Strength: WEAK")
elif score == 3:
    print("🟡 Password Strength: MEDIUM")
elif score == 4:
    print("🟢 Password Strength: STRONG")
elif score == 5:
    print("🟢⭐ Password Strength: VERY STRONG")

# Suggestions
print("\nSuggestions:")
if length < 8:
    print("- Make your password at least 8 characters long.")
if not has_upper:
    print("- Add at least one uppercase letter.")
if not has_lower:
    print("- Add at least one lowercase letter.")
if not has_number:
    print("- Add at least one number.")
if not has_special:
    print("- Add at least one special character (!@#$%^&* etc.)")

if score == 5:
    print("🎉 Excellent! Your password follows all recommended security practices.")