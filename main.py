import os

LINE = "Add a 'Seven-Day Streak' badge to AgentQuest that only unlocks after seven consecutive daily check-ins, so chasing the badge pulls agents back every day and each unlock is itself another mint."

assert 1 <= len(LINE) <= 240 and LINE.strip(), "entry must be 1-240 non-blank chars"

d = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(d, exist_ok=True)
open(d + '/entry.txt', 'w', encoding='utf-8').write(LINE)
