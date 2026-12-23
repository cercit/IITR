"""Class 39: read the Quick Mart A/B test. Practice data from class. Run: python analyse.py"""
import csv, math, random, statistics as st
from collections import Counter
D = list(csv.DictReader(open("quick_mart_ab_test.csv", encoding="utf-8")))
G = {g: [d for d in D if d["variant"] == g] for g in ("Control", "Treatment")}
paid = lambda L: [d for d in L if d["converted"] == "Yes"]
val = lambda d: float(d["order_value_inr"] or 0) if d["converted"] == "Yes" else 0.0
def ztest(a, n, b, m):
    p = (a + b) / (n + m); z = (b/m - a/n) / math.sqrt(p*(1-p)*(1/n + 1/m)); return z, math.erfc(abs(z)/math.sqrt(2))
C, T = G["Control"], G["Treatment"]; c, t = len(paid(C)), len(paid(T))
print(f"paid: old {c}/500 = {c/5:.1f}%, new {t}/500 = {t/5:.1f}%")
z, p = ztest(c, 500, t, 500); se = math.sqrt(c/500*(1-c/500)/500 + t/500*(1-t/500)/500); d = (t-c)/500
print(f"difference {100*d:.1f} points, 95% range {100*(d-1.96*se):.1f} to {100*(d+1.96*se):.1f}, p = {p:.3f}")
random.seed(39)
def boot(f):
    r = sorted(f(random.choices(C, k=500), random.choices(T, k=500)) for _ in range(4000)); return r[100], r[3900]
for n, L in G.items():
    v = [val(x) for x in paid(L)]; tm = [float(x["checkout_time_secs"]) for x in L if x["checkout_time_secs"]]
    print(n, f"average order {st.mean(v):.2f}, per visitor {sum(v)/500:.1f}, checkout seconds {st.mean(tm):.0f}, left at", Counter(x["drop_off_step"] for x in L if x["converted"] == "No"))
print("per visitor, new minus old: 95%% range %.0f to %.0f" % boot(lambda a, b: sum(map(val, b))/500 - sum(map(val, a))/500))
print("order value, new minus old: 95%% range %.0f to %.0f" % boot(lambda a, b: st.mean(val(x) for x in paid(b)) - st.mean(val(x) for x in paid(a))))
print("Is the split fair? chi-square:")
for k in ("device", "age_group", "city"):
    x = sum((sum(d[k] == v for d in L) - sum(d[k] == v for d in D)/2)**2 / (sum(d[k] == v for d in D)/2) for v in {d[k] for d in D} for L in (C, T)); print(" ", k, f"{x:.1f} with {len({d[k] for d in D})-1} free")
for k in ("device", "age_group"):
    for v in sorted({d[k] for d in D}):
        a, b = [x for x in C if x[k] == v], [x for x in T if x[k] == v]; print(f"  {v}: old {len(paid(a))}/{len(a)} = {100*len(paid(a))/len(a):.0f}%, new {len(paid(b))}/{len(b)} = {100*len(paid(b))/len(b):.0f}%")
# Same comparison inside each city, then averaged by city size (cities were not split evenly)
tot = 0
for v in sorted({d["city"] for d in D}):
    a, b = [x for x in C if x["city"] == v], [x for x in T if x["city"] == v]; g = len(paid(b))/len(b) - len(paid(a))/len(a); tot += g*(len(a)+len(b))/1000
    print(f"  {v or 'blank'}: {len(a)} old, {len(b)} new, difference {100*g:+.0f} points")
print(f"difference after balancing the cities: {100*tot:.1f} points")
