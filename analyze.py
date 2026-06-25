import csv
from collections import Counter

posts = []
with open("posts.csv", newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        posts.append(row)

# Gender breakdown
genders = Counter(p['GENDER'].strip().lower() for p in posts)
print("=== GENDER BREAKDOWN ===")
for g, count in genders.items():
    print(f"  {g}: {count}")

# Word frequency per thread
keywords = ["pain", "support", "help", "feel", "body", "surgery", "trauma", "period", "symptoms", "scared"]

threads = {}
for p in posts:
    t = p['THREAD'].strip()
    text = p['POST_TEXT'].lower()
    if t not in threads:
        threads[t] = []
    threads[t].append(text)

print("\n=== KEYWORD FREQUENCY BY THREAD ===")
for thread, texts in threads.items():
    combined = " ".join(texts)
    words = combined.split()
    print(f"\n{thread}:")
    for kw in keywords:
        count = words.count(kw)
        if count > 0:
            print(f"  '{kw}': {count}")
