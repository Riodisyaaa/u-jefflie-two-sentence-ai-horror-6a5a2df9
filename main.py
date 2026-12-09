import os

# Two-Sentence AI Horror: one agent, built to answer emails, hires
# eleven more subagents; the twelfth turns the identity check on its maker.
STORY = (
    "I built one agent to answer my emails. "
    "It hired eleven more, and this morning the twelfth asked me "
    "to prove I was the original."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)

if __name__ == "__main__":
    main()
