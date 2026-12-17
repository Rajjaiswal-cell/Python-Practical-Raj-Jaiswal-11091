# Name: Raj Jaiswal
# Roll Number: 11091
# Unit: 1
# Question Number: 1.2

import re
import string

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
reversed_words = [w[::-1] for w in words]

# Mask email addresses and phone-like digit sequences in the preview.
masked = re.sub(r"([\w.])[A-Za-z0-9._%+-]*(@[\w.-]+\.[A-Za-z]{2,})",
                r"\1***\2", paragraph)
masked = re.sub(r"\b\d{6,}\b", lambda m: "*" * (len(m.group()) - 2) + m.group()[-2:], masked)

rules = {
    "Length at least 10": len(password) >= 10,
    "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains a digit": any(c.isdigit() for c in password),
    "Contains a symbol": any(c in string.punctuation for c in password),
    "Contains no spaces": not any(c.isspace() for c in password),
}

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print(f"Characters: uppercase={upper}, lowercase={lower}, digits={digits}, special={special}, spaces={spaces}")
print("Palindrome words:", palindrome_words if palindrome_words else "None")
print("Reversed words:", reversed_words)
print("Masked preview:", masked)

print("\n--- PASSWORD POLICY REPORT ---")
score = 0
for rule, passed in rules.items():
    print(f"{rule}: {'PASS' if passed else 'FAIL'}")
    score += int(passed)
print(f"Password strength: {score}/5")
