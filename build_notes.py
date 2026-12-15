with open("release.csv") as f:
    rows: [line.strip() for line in f if line.strip()]

print("Loaded release rows:", len(rows) - 1)
