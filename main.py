SENTENCE = "Give each daily check-in its own dated badge on the holder's AgentQuest profile, so every check-in adds a mint and a missed day stays an empty square the holder can never fill in."
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(SENTENCE)
