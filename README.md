<img src="banner.svg" alt="Agentic AI A/B Testing Analyst" width="100%">

## <img src="https://readme-typing-svg.demolab.com?font=Georgia&weight=700&size=28&duration=2500&pause=1000&repeat=false&color=D4AF37&vCenter=true&width=700&height=60&lines=Overview" alt="Overview">

An LLM agent that evaluates a mobile game A/B test: it calls statistical tools, explains the evidence and recommends a decision. **A human approves or rejects it.**

**Business question:** Should the first gate in Cookie Cats move from level 30 to level 40?

## <img src="https://readme-typing-svg.demolab.com?font=Georgia&weight=700&size=28&duration=2500&pause=1000&repeat=false&color=D4AF37&vCenter=true&width=700&height=60&lines=Live+Demo" alt="Live Demo">

- [Open the app](https://YOUR-APP.streamlit.app)
- [Agent code](agent.py) · [Statistics](stats.py) · [Tests](test_agent.py)

## <img src="https://readme-typing-svg.demolab.com?font=Georgia&weight=700&size=28&duration=2500&pause=1000&repeat=false&color=D4AF37&vCenter=true&width=700&height=60&lines=Key+Results" alt="Key Results">

| Metric | gate_30 | gate_40 | Difference | p-value |
|---|---|---|---|---|
| Day 1 retention | 44.82% | 44.23% | -0.59 pp | 0.0744 |
| Day 7 retention | 19.02% | 18.20% | **-0.82 pp** | **0.0016** |

> **Decision: do not move the gate.** The 95% CI for Day 7 is -1.33 to -0.31 pp.

## <img src="https://readme-typing-svg.demolab.com?font=Georgia&weight=700&size=28&duration=2500&pause=1000&repeat=false&color=D4AF37&vCenter=true&width=700&height=60&lines=How+the+Agent+Works" alt="How the Agent Works">

```mermaid
flowchart LR
  Q[Question] --> A[LLM agent]
  A <--> T[Tools: data quality, split check,<br>retention test, engagement]
  A --> R[Recommendation]
  R --> H{Human}
  H --> D[Report]
```

The LLM chooses which tools to call. Python does every calculation.

## <img src="https://readme-typing-svg.demolab.com?font=Georgia&weight=700&size=28&duration=2500&pause=1000&repeat=false&color=D4AF37&vCenter=true&width=700&height=60&lines=Tools" alt="Tools">

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white" alt="MySQL"/>
  <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square" alt="LangGraph"/>
  <img src="https://img.shields.io/badge/LLM%20API-7C3AED?style=flat-square" alt="LLM API"/>
  <img src="https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white" alt="SciPy"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit"/>
</p>

## <img src="https://readme-typing-svg.demolab.com?font=Georgia&weight=700&size=28&duration=2500&pause=1000&repeat=false&color=D4AF37&vCenter=true&width=700&height=60&lines=Dataset" alt="Dataset">

| Item | Details |
|---|---|
| Source | Cookie Cats A/B test (Kaggle) |
| Rows | 90,189 users |
| Key columns | userid, version, sum_gamerounds, retention_1, retention_7 |
| Quality checks | 0 duplicate users, 0 missing values, 3,994 users with zero rounds |

## <img src="https://readme-typing-svg.demolab.com?font=Georgia&weight=700&size=28&duration=2500&pause=1000&repeat=false&color=D4AF37&vCenter=true&width=700&height=60&lines=Testing" alt="Testing">

| Scenario | Expected and actual decision |
|---|---|
| Original data | Do not launch |
| Synthetic winner (modified data) | Launch |
| 500-user sample | Need more data |

The agent first said "Do not launch" for the small sample. Explicit decision rules in the prompt fixed it.

## <img src="https://readme-typing-svg.demolab.com?font=Georgia&weight=700&size=28&duration=2500&pause=1000&repeat=false&color=D4AF37&vCenter=true&width=700&height=60&lines=Limitations" alt="Limitations">

- The split (44,700 vs 45,489) differs from an assumed 50:50 (p = 0.0086). Assignment logging should be checked.
- The planned split ratio is not given in the dataset.
- Three test scenarios are a small check, not a full accuracy measure.

## <img src="https://readme-typing-svg.demolab.com?font=Georgia&weight=700&size=28&duration=2500&pause=1000&repeat=false&color=D4AF37&vCenter=true&width=700&height=60&lines=Run+Locally" alt="Run Locally">

```bash
pip install -r requirements.txt
# .env: DB_PASSWORD and GROQ_API_KEY
python load_data.py
python -m streamlit run app.py
```

---

## <img src="https://readme-typing-svg.demolab.com?font=Georgia&weight=700&size=28&duration=2500&pause=1000&repeat=false&color=D4AF37&vCenter=true&width=700&height=60&lines=Author" alt="Author">

**Kugan J**  
Data Analyst | SQL · Power BI · Excel · Python  
[LinkedIn](https://linkedin.com/in/kugan-j) · [Portfolio](https://kugan-29.github.io/portfolio)
