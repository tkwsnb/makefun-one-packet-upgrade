from pathlib import Path

UPGRADE_METHOD = (
    "Drop the noodles, keep the soup base, and finish with a fried egg, "
    "chilli oil and spring onions"
)
UPGRADE_PAYOFF = "one packet, one pan, and it eats like a restaurant bowl."
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    return " — ".join((UPGRADE_METHOD, UPGRADE_PAYOFF))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
