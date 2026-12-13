import os

LINE = "★★☆☆☆ He froze me in a block of ice to stop impulse buys, then microwaved me at 2 a.m. for a flash sale. Discipline: excellent. Thaw time: four minutes. Would be defrosted again."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
