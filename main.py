# SPDX-License-Identifier: MIT
import os

LINE = "Python's def f(x=[]): shares one list across every call forever \u2014 it's the only default that comes with shared custody and no take-backs."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
