import re

with open("sample.log", "w") as f:
    f.write("INFO Start\nERROR Something failed\n")

with open("sample.log") as f:
    for line in f:
        if "ERROR" in line:
            print(line.strip())
