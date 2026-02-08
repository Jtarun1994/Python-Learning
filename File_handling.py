import os
import csv
import json
print("CWD", os.getcwd())

with open("data.txt") as f:
    for line in f:
        print(line.strip())

with open("output.txt", "w") as f:
    f.write("Hello\n")
    f.write("World\n")

with open("data.txt", "a") as f:
    f.write("\nNew Line")

with open("details.csv", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

with open("outfile.csv","w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["id","name","age"])
    writer.writerow([1,"Tarun", 31])

with open("sample.json") as f:
    data = json.load(f)
    for k,v in data.items():
        print(k,v)

d = {"id":1, "name": "Tarun"}
with open("outsample.json", "w") as f:
    json.dump(d, f , indent=4)