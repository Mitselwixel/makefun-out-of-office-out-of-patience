import os

LINE = "Thank you for your email. I am out of the office, having answered my 10,000th absurd prompt: planning a wedding for two Roombas."


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
