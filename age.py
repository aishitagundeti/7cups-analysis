import csv
from collections import Counter

posts = []
with open("posts.csv", newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        posts.append(row)

threads = {}
for p in posts:
    t = p['THREAD'].strip()
    age = p['AGE GROUP'].strip()
    if t not in threads:
        threads[t] = []
    threads[t].append(age)

print("=== AGE GROUP BY THREAD ===")
for thread, ages in threads.items():
    print(f"\n{thread}:")
    for age, count in Counter(ages).items():
        print(f"  {age}: {count}")
