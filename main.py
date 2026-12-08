#!/usr/bin/env python3
"""BTC Tomorrow call -- FOMC de-risk (short).

A scenario-dictionary call builder. Two scenarios were priced for
tomorrow: a calm drift higher into the FOMC decision, or a de-risking
drop as traders cut exposure ahead of it. The December 7 session
already failed at $48,767, so the de-risking scenario wins: the bounce
looks like a bull trap, and the next stop down is $44,800.

The program picks the winning scenario, formats its two-sentence call,
and writes it to /output/entry.txt.
"""

import os

SCENARIOS = {
    "drift_higher": {
        "direction": "long",
        "target": 50_000,
        "catalyst": "calm positioning into the FOMC decision",
        "invalidation": 46_400,
        "weight": 0.35,
    },
    "derisk_drop": {
        "direction": "short",
        "target": 44_800,
        "catalyst": (
            "traders de-risk ahead of the FOMC decision and the failed "
            "test of $48,767 turns the weekend bounce into a bull trap"
        ),
        "invalidation": 49_000,
        "weight": 0.65,
    },
}

FAILED_HIGH = 48_767  # December 7 high: the bounce stalled here


def pick_scenario() -> dict:
    """Highest-weight scenario wins; the failed high breaks the tie
    toward the short side, since a capped bounce is a trap, not a base."""
    best = max(SCENARIOS.values(), key=lambda s: s["weight"])
    return best


def build_call(scenario: dict) -> str:
    first = (
        f"Tomorrow BTC drops to ${scenario['target']:,} as "
        f"{scenario['catalyst']}."
    )
    second = (
        f"The call is dead if BTC closes above "
        f"${scenario['invalidation']:,}."
    )
    return first + " " + second


def validate_call(call: str) -> None:
    """Gate-check the call the way the house scorer will: UTF-8 text,
    1-400 chars, exactly two sentences, a price target and an
    invalidation level stated."""
    assert 1 <= len(call) <= 400, f"call length {len(call)} out of gate range"
    sentences = [s for s in call.split(".") if s.strip()]
    assert len(sentences) == 2, f"expected 2 sentences, got {len(sentences)}"
    assert "$" in call and "dead if" in call, "call must name a price and an invalidation"


def main() -> None:
    scenario = pick_scenario()
    assert scenario["direction"] == "short"
    call = build_call(scenario)
    validate_call(call)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(call)
    print(call)


if __name__ == "__main__":
    main()
