with open("releases.csv") as f:
    rows = [line.strip().split(",") for line in f if line.strip()][1:]

lines = ["# Release Notes Summary\n"]
for ver, status, note in rows:
    lines.append(f"- **{ver}** ({status}): {note}\n")

with open("RELEASE_SUMMARY.MD", "w") as out:
    out.writelines(lines)

print("Generated RELEASE_SUMMARY.md for", len(rows), "releases")
