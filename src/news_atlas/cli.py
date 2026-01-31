import argparse


def main() -> None:
    parser = argparse.ArgumentParser(prog="news-atlas")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("collect", help="Collect new items from RSS sources")
    sub.add_parser("export-obsidian", help="Write items to Obsidian vault as markdown")

    args = parser.parse_args()

    if args.cmd == "collect":
        raise SystemExit("collect: not implemented yet")
    if args.cmd == "export-obsidian":
        raise SystemExit("export-obsidian: not implemented yet")


if __name__ == "__main__":
    main()
