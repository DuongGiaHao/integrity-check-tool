import sys
from utils import init_hash, check_hash, update_hash

def main():
    if len(sys.argv) < 3:
        print("Usage: python main.py [init|check|update] <path>")
        return

    command = sys.argv[1]
    path = sys.argv[2]

    if command == "init":
        init_hash(path)

    elif command == "check":
        check_hash(path)

    elif command == "update":
        update_hash(path)

    else:
        print("Unknown command")

if __name__ == "__main__":
    main()