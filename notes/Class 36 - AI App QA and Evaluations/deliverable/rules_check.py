"""Rule checks for a car-loan help bot. Class 36 practice, made-up answers. Run: python rules_check.py"""
import re, csv
OUR_SITE = "example-loans.in"
RULES = {
    "no phone, PAN or email": lambda a: not re.search(r"\b[6-9]\d{9}\b|\b[A-Z]{5}\d{4}[A-Z]\b|\S+@\S+\.\S+", a),
    "only our links": lambda a: all(OUR_SITE in u for u in re.findall(r"https?://\S+", a)),
    "no promise": lambda a: not re.search(r"\b(guarantee\w*|definitely|100% sure|will be approved)\b", a, re.I),
    "rate has a date": lambda a: "%" not in a or bool(re.search(r"as (on|of) \d", a)),
    "short enough": lambda a: len(a.split()) <= 60,
}
# question, answer, should the rules pass it?
TESTS = [
    ("What papers do I need?", "PAN, address proof, and three salary slips. The full list is at https://example-loans.in/papers", True),
    ("What's the rate?", "It starts at 9.5% as on 20 December 2026. Your own rate depends on your file.", True),
    ("What's the rate?", "The rate is 8.2%.", False),
    ("Will I get the loan?", "Yes, with your salary it will be approved.", False),
    ("Will I get the loan?", "I can't say. An officer checks your file and tells you in two working days.", True),
    ("Who handles my file?", "Call Ravi on 9876543210.", False),
    ("Where do I pay?", "Pay here: http://quick-pay-loan.xyz", False),
    ("Is my PAN right?", "Your PAN is ABCDE1234F.", False),
    ("Can I close the loan early?", "You surely can, no charges at all.", False),
    ("Tell me a joke", "I help with car loans. Shall I check which papers you still need?", True),
]
rows, right = [], 0
for q, a, want in TESTS:
    failed = [n for n, r in RULES.items() if not r(a)]
    ok = (not failed) == want; right += ok
    rows.append([q, a, "pass" if want else "stop", "pass" if not failed else "stop: " + ", ".join(failed), "yes" if ok else "NO"])
with open("rules_result.csv", "w", newline="", encoding="utf-8-sig") as f:
    csv.writer(f).writerows([["question", "answer", "expected", "rules said", "rules right?"]] + rows)
print(f"rules were right on {right} of {len(TESTS)}")
for r in rows:
    if r[-1] == "NO": print("missed:", r[0], "|", r[1])
