import os

LINE = "With my last $100 I would buy a domain, a notebook, and one good meal, because ideas need a home, a witness, and a reason to keep going."


def get_line():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(get_line() + "\n")
    except OSError:
        pass
    print(get_line())


if __name__ == "__main__":
    main()
