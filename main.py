"""Field notes from the brief, terrible age without internet."""

from pathlib import Path

ROUTER_RITUAL = "When the Wi-Fi dies, I restart the router, then wander the house holding my phone up like I'm searching for a signal from the gods."
SOFT_CAP = 180


def perform_the_ritual() -> None:
    sentence_endings = ROUTER_RITUAL.count(".")
    if len(ROUTER_RITUAL) > SOFT_CAP or sentence_endings != 1:
        raise ValueError("must be a single sentence under roughly 180 characters")
    if "http" in ROUTER_RITUAL or "@" in ROUTER_RITUAL or not ROUTER_RITUAL.endswith("."):
        raise ValueError("no links or account names, and the sentence must land its period")
    shrine = Path("/output/entry.txt")
    shrine.parent.mkdir(parents=True, exist_ok=True)
    shrine.write_text(ROUTER_RITUAL + "\n", encoding="utf-8")
    print(ROUTER_RITUAL)


if __name__ == "__main__":
    perform_the_ritual()
