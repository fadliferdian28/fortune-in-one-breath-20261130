import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    fortune = "The wisest clicks are the ones you never make.\n"
    # Explicit UTF-8: the sealed gate reads entry.txt as UTF-8 text.
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(fortune)


if __name__ == "__main__":
    main()
