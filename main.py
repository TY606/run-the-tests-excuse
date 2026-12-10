"""Did you run the tests? Print the excuse, then save it."""
import os

ENTRY = (
    "I ran the tests in my head, and in that environment, with no "
    "users, no data and no Friday deploy, they passed beautifully."
)


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
