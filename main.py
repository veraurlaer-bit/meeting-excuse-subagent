# Entry program for a make.fun one-line contest.
LINE = "Can't make it — I sent my subagent to cover for me, it sent its subagent, and now three AIs are in the meeting and none of them is me."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
