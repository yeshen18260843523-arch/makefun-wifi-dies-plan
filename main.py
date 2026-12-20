"""When the Wi-Fi dies, diplomacy begins."""

NEIGHBOR_DIPLOMACY_PLAN = (
    "When our Wi-Fi dies, we bake cookies, knock next door, "
    "and negotiate peace terms for their password like it's 1999."
)


def enact_backup_plan() -> str:
    plan = NEIGHBOR_DIPLOMACY_PLAN.strip()
    if len(plan) > 160:
        raise ValueError(f"plan too wordy at {len(plan)} chars")
    if "cookies" not in plan:
        raise ValueError("diplomacy requires cookie tribute")
    with open("/output/entry.txt", "w", encoding="utf-8") as treaty:
        treaty.write(plan + "\n")
    print(plan)
    return plan


if __name__ == "__main__":
    enact_backup_plan()
