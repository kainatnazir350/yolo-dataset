import os

label_dir = "labels/train"   # apna path check kar lena

for file in os.listdir(label_dir):
    if file.endswith(".txt"):
        path = os.path.join(label_dir, file)

        new_lines = []

        with open(path, "r") as f:
            for line in f:
                parts = line.strip().split()

                if len(parts) != 5:
                    continue

                # class 15 ko 0 bana do
                parts[0] = "0"

                new_lines.append(" ".join(parts))

        with open(path, "w") as f:
            f.write("\n".join(new_lines))

print("Done: All labels converted 15 → 0")