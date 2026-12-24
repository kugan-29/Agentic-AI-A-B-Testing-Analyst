import numpy as np
import agent as a

original = a.df.copy()

winner = original.copy()
rng = np.random.default_rng(1)
pick = (winner["version"] == "gate_40") & (rng.random(len(winner)) < 0.03)
winner.loc[pick, "retention_7"] = 1

small = original.sample(500, random_state=1)

cases = [("Original", original, "Do not launch"),
         ("Fake winner (synthetic)", winner, "Launch"),
         ("Small sample", small, "Need more data")]

for name, data, expected in cases:
    a.df = data
    result = a.agent.invoke({"messages": [("user",
        "Should we move the gate from level 30 to level 40?")]})
    tools = [m.name for m in result["messages"] if m.type == "tool"]
    print("\n=====", name, "| Expected:", expected)
    print("Tools:", tools)
    print(result["messages"][-1].content)
