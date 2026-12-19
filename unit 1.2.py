text = input("Enter a paragraph: ")
password = input("Enter password: ")

words = text.split()
sentences = text.count('.') + text.count('!') + text.count('?')

upper = sum(c.isupper() for c in text)
lower = sum(c.islower() for c in text)
digits = sum(c.isdigit() for c in text)
spaces = text.count(' ')
special = sum(not c.isalnum() and not c.isspace() for c in text)

print("\n--- Text Report ---")
print("Word count:", len(words))
print("Sentence count:", sentences)
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

print("Palindrome words:",
      [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()])

print("Reversed words:", [w[::-1] for w in words])

print("Masked preview:", text[:3] + "***")

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    ' ' not in password
]

score = sum(rules)

print("\n--- Password Report ---")
print("Rules passed:", score, "/ 5")
print("Password Strength:",
      "Strong" if score == 5 else "Medium" if score >= 3 else "Weak")