from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from stats import get_data, split_check, compare

df = get_data()

@tool
def data_quality() -> str:
    """Check duplicates, missing values and users with zero game rounds."""
    return str({"rows": len(df),
                "duplicate_users": int(df["userid"].duplicated().sum()),
                "missing": int(df.isna().sum().sum()),
                "zero_rounds": int((df["sum_gamerounds"] == 0).sum())})

@tool
def check_split() -> str:
    """Test whether users are split 50:50 (assumed plan) between groups."""
    return f"counts={df['version'].value_counts().to_dict()}, p={split_check(df):.4f}"

@tool
def compare_retention(metric: str) -> str:
    """Compare gate_40 minus gate_30. metric: retention_1 or retention_7."""
    if metric not in ("retention_1", "retention_7"):
        return "Invalid metric"
    return str(compare(df, metric))

@tool
def engagement() -> str:
    """Game rounds per group. Use to look for outliers or behaviour differences."""
    return df.groupby("version")["sum_gamerounds"].agg(["mean", "median", "max"]).to_string()

PROMPT = """You are an A/B test analyst. gate_30 is control, gate_40 is the change.
Decide which tools to call, based on what each result shows. If a result looks
unusual, investigate further. Never calculate or invent numbers yourself.

Decision rules (retention_7 is the primary metric):
- CI fully above 0: Launch
- CI fully below 0: Do not launch
- CI includes 0: Need more data (not significant does NOT mean harmful)
Always report split imbalance or outliers as warnings.

Start with: Decision. Then Evidence and Warnings. Keep it short and simple."""

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
agent = create_react_agent(llm, [data_quality, check_split, compare_retention, engagement],
                           prompt=PROMPT)

if __name__ == "__main__":
    question = input("Question: ")
    for step in agent.stream({"messages": [("user", question)]}, stream_mode="values"):
        step["messages"][-1].pretty_print()
    ok = input("\nApprove this recommendation? (y/n): ")
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(step["messages"][-1].content + f"\n\nHuman approved: {ok}")
    print("Saved report.txt")
