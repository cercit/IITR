"""The 'find' half of RAG in plain Python, no AI and no internet. Made-up car-loan rules.
It searches by shared words (TF-IDF), not by meaning. Run: python mini_rag.py"""
import math, re
from collections import Counter
POLICY = """1.1 Loan amount. We lend up to 90% of the on-road price of a new car.
1.2 Tenure. The loan runs for 12 to 84 months. For customers above 55 it ends before they turn 65.
2.1 Income papers, salaried. Three salary slips, the latest not older than two months, and Form 16.
2.2 Income papers, self-employed. Income tax returns for two years and a bank statement for 12 months.
3.1 EMI limit. All EMIs together may not cross 50% of take-home pay.
3.2 Bureau score. Below 700 the file goes to a senior officer.
4.1 Early closing. The customer may close the loan after 6 months. A fee of 3% of the balance applies in the first 24 months. After that there is no fee.
5.1 Bounced EMI. A fee of 500 rupees applies for each bounce. The officer calls within two days."""
STOP = set("a an the of to in for is are it i my we you can may not or and be by on at with how what when do does if there all have has from they their this that before after each not".split())
def words(t): return [re.sub(r"(ies|ing|es|s|ed)$", "", w) for w in re.findall(r"[a-z0-9%]+", t.lower()) if w not in STOP]
chunks = POLICY.split("\n"); docs = [Counter(words(c)) for c in chunks]
idf = lambda w: math.log((len(docs) + 1) / (1 + sum(w in d for d in docs))) + 1
def vec(c): v = {w: n * idf(w) for w, n in c.items()}; L = math.sqrt(sum(x * x for x in v.values())) or 1; return {w: x / L for w, x in v.items()}
V = [vec(d) for d in docs]
def find(q, k=2):
    u = vec(Counter(words(q))); return sorted(((sum(u.get(w, 0) * x for w, x in v.items()), c) for v, c in zip(V, chunks)), reverse=True)[:k]
for q, right in [("Is there a fee if I close the loan early?", "4.1"), ("Which salary slips do you need?", "2.1"), ("How much of my pay can go to EMI?", "3.1"),
                 ("I run a shop. What proof of earnings?", "2.2"), ("Do you finance tractors?", None)]:
    r = find(q); s, c = r[0]; got = c[:3] if s >= 0.25 else None
    print(f"{'OK  ' if got == right else 'MISS'} {q}  ->  {got or 'nothing found'} (score {s:.2f}, wanted {right or 'nothing'})")
