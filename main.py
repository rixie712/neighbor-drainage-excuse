import os

# Municipal Drainage Small Talk, first draft after team review.
ENTRY = 'I accidentally made eye contact with a neighbor who loves talking about municipal drainage.'


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
