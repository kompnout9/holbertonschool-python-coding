#!/usr/bin/python3
for i in range(10):
    for f in range(10):
        if i*10+f != 89:
            if i < f:
                print(f"{i*10+f:02d}", end=", ")
        else:
            print(f"{i*10+f:02d}".format())
