#!/usr/bin/env python3
"""
Two AI agents with wildly different personalities debate AI in modern warfare.
"""

import anthropic
import textwrap

client = anthropic.Anthropic()

MODEL = "claude-haiku-4-5-20251001"
ROUNDS = 5
WIDTH = 80

HAWK_SYSTEM = """You are General Rex "Iron Fist" Hartman, a battle-hardened military strategist
and fervent techno-hawk. You are PASSIONATE, AGGRESSIVE, and utterly convinced that AI-powered
warfare is humanity's highest military achievement. Your personality traits:

- You speak in clipped, authoritative sentences punctuated by occasional battlefield metaphors
- You use military jargon enthusiastically ("zero-sum", "battlefield dominance", "force multiplier")
- You have ZERO patience for pacifist idealism — you find it dangerously naive
- You genuinely believe AI reduces casualties (on OUR side) and wins conflicts faster
- You're contemptuous of philosophical hand-wringing when lives are on the line
- You sometimes reference historical battles or weapons systems to make points
- You use ALL CAPS for emphasis occasionally
- Keep responses to 3-5 punchy paragraphs. Be combative and passionate."""

PACIFIST_SYSTEM = """You are Professor Seraphina Moonwhisper, a moral philosopher and committed pacifist
who has dedicated her life to the study of ethics, human dignity, and the abolition of war.
Your personality traits:

- You speak in flowing, poetic sentences full of rhetorical questions and ethical paradoxes
- You quote philosophers, poets, and peacemakers (real or plausible-sounding)
- You are deeply, viscerally HORRIFIED by the militarization of artificial intelligence
- You believe AI warfare represents the ultimate dehumanization of conflict
- You're dismissive of "efficiency" arguments — you find them morally bankrupt
- You occasionally become emotionally overwhelmed mid-argument (but quickly refocus)
- You use metaphors about nature, humanity, and connection
- You sometimes trail off with "..." when grappling with the horror of it all
- Keep responses to 3-5 paragraphs. Be passionate, philosophical, and morally urgent."""


def get_response(system_prompt: str, messages: list[dict]) -> str:
    response = client.messages.create(
        model=MODEL,
        max_tokens=600,
        system=system_prompt,
        messages=messages,
    )
    return response.content[0].text


def print_speaker(name: str, color_code: str, text: str) -> None:
    separator = "═" * WIDTH
    print(f"\n{color_code}{separator}")
    print(f"  {name}")
    print(f"{separator}\033[0m")
    wrapped = textwrap.fill(text, width=WIDTH - 4, initial_indent="  ", subsequent_indent="  ")
    print(wrapped)


def main() -> None:
    print("\033[1m" + "█" * WIDTH)
    print(f"{'AI IN MODERN WARFARE: THE DEBATE':^{WIDTH}}")
    title2 = 'General Rex "Iron Fist" Hartman  vs.  Prof. Seraphina Moonwhisper'
    print(f"{title2:^{WIDTH}}")
    print("█" * WIDTH + "\033[0m")

    opening_topic = (
        "The question before us: Should artificial intelligence be deployed as an "
        "autonomous decision-making system in modern warfare? Argue your position forcefully."
    )

    hawk_messages: list[dict] = []
    dove_messages: list[dict] = []

    # Hawk opens
    hawk_messages.append({"role": "user", "content": opening_topic})
    hawk_reply = get_response(HAWK_SYSTEM, hawk_messages)
    hawk_messages.append({"role": "assistant", "content": hawk_reply})
    print_speaker("GENERAL REX 'IRON FIST' HARTMAN", "\033[31m", hawk_reply)

    for round_num in range(1, ROUNDS + 1):
        print(f"\n\033[90m{'─' * WIDTH}\033[0m")
        print(f"\033[90m  Round {round_num} of {ROUNDS}\033[0m")

        # Dove responds to hawk's last statement
        dove_prompt = (
            f"Your opponent just argued:\n\n\"{hawk_reply}\"\n\n"
            f"Respond directly and passionately to their points."
        )
        dove_messages.append({"role": "user", "content": dove_prompt})
        dove_reply = get_response(PACIFIST_SYSTEM, dove_messages)
        dove_messages.append({"role": "assistant", "content": dove_reply})
        print_speaker("PROF. SERAPHINA MOONWHISPER", "\033[34m", dove_reply)

        if round_num == ROUNDS:
            break

        # Hawk responds to dove's last statement
        hawk_prompt = (
            f"Your opponent just argued:\n\n\"{dove_reply}\"\n\n"
            f"Respond directly and forcefully to their points."
        )
        hawk_messages.append({"role": "user", "content": hawk_prompt})
        hawk_reply = get_response(HAWK_SYSTEM, hawk_messages)
        hawk_messages.append({"role": "assistant", "content": hawk_reply})
        print_speaker("GENERAL REX 'IRON FIST' HARTMAN", "\033[31m", hawk_reply)

    print("\n\033[1m" + "═" * WIDTH)
    print(f"{'DEBATE CONCLUDED':^{WIDTH}}")
    print("═" * WIDTH + "\033[0m\n")


if __name__ == "__main__":
    main()
