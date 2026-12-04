import os

import sys



def main():

    seed = os.environ.get("PYTHONHASHSEED", "not set (random)")

    test_strings = ["apple", "banana", "cherry", "hello world"]



    print(f"Python version: {sys.version.split()[0]}")

    print(f"PYTHONHASHSEED: {2}")



    for s in test_strings:

        print(f"hash({s!r}) = {hash(s)}")



if __name__ == "__main__":

    main()

