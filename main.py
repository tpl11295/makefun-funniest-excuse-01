# One Line: The Funniest Excuse for Being Late to Work — clock-democracy mechanism.
# Three clocks that genuinely disagree hold a vote; lateness becomes a committee
# decision, not a failure. Specific time (9:04) + concrete objects (watch, phone,
# office clock) + a payoff that follows logically from the setup.
# Gate check: 114 characters (1-140), one line.
import os

TEXT = "I arrived at 9:04 because my watch, my phone and the office clock held a vote, and two of them said I was on time."

assert 1 <= len(TEXT) <= 140, f"entry must be 1-140 chars, got {len(TEXT)}"
assert "\n" not in TEXT, "entry must be a single line"
assert "held a vote" in TEXT and TEXT.endswith("on time."), "entry must keep the vote setup and its payoff"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"Wrote entry.txt, {len(TEXT)} chars")
