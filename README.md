# 🚀 Startup Idea Validator

**Turn startup ideas into research-backed business decisions using AI-powered multi-agent research.**

Startup Idea Validator is an AI-powered application that evaluates startup ideas through a team of specialized AI agents. It researches market opportunities, analyzes competitors, identifies potential customers, evaluates business feasibility, and creates actionable validation strategies.

Instead of relying on a single AI response, the application uses six specialized agents to produce a structured startup evaluation report.

## ✨ Features

### 🤖 Six-Agent AI Research Pipeline

Each agent focuses on a different aspect of startup validation:

| Agent | Responsibility |
|---|---|
| Market Researcher | Analyzes market trends, demand signals, market size and opportunities. |
| Competitor Analyst | Identifies direct and indirect competitors, competitive gaps and differentiation strategies. |
| Customer Researcher | Identifies target customers, pain points, customer behaviour and willingness to pay. |
| Business Analyst | Evaluates business models, revenue streams, pricing strategies and financial feasibility. |
| Validation Strategist | Designs customer interviews, MVP experiments and validation metrics. |
| Report Generator | Synthesizes all findings into a comprehensive startup evaluation report. |

### 📊 Interactive Analytics Dashboard

- Overall startup score and confidence level.
- Startup scorecard with radar chart.
- Market intelligence dashboard.
- Competitor comparison and analysis.
- Customer segmentation and pain-point analysis.
- Business model and revenue analysis.
- Validation experiment recommendations.
- Major risks and recommended actions.

### 🔎 Web Research

Uses Tavily to gather relevant web information and support AI-generated market and competitor research.

### 📁 Report Management

- Save generated reports locally.
- Load previously generated analyses without rerunning the AI pipeline.
- Download individual reports as JSON.
- Export the complete startup analysis.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application and agent logic |
| Streamlit | Interactive web dashboard |
| OpenRouter | Access to LLM models |
| Tavily | Web search and research |
| Pydantic | Structured AI outputs and validation |
| Plotly | Interactive charts and visualizations |
| Pandas | Data processing |
| python-dotenv | Environment variable management |

## 🏗️ Project Architecture

```text
startup-idea-validator/
│
├── agents/
│   ├── __init__.py
│   ├── market_researcher.py
│   ├── competitor_analyst.py
│   ├── customer_researcher.py
│   ├── business_analyst.py
│   ├── validation_strategist.py
│   └── report_generator.py
│
├── tools/
│   ├── __init__.py
│   ├── llm.py
│   └── tavily_search.py
│
├── models/
│   ├── __init__.py
│   └── schemas.py
│
├── config/
│   ├── __init__.py
│   └── config.py
│
├── components/
│   ├── __init__.py
│   ├── shared.py
│   ├── styles.py
│   ├── sidebar.py
│   ├── input_panel.py
│   ├── pipeline.py
│   ├── overview.py
│   ├── market_dashboard.py
│   ├── competitor_dashboard.py
│   ├── customer_dashboard.py
│   ├── business_dashboard.py
│   ├── validation_dashboard.py
│   ├── final_report.py
│   └── exports.py
│
├── outputs/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/startup-idea-validator.git

cd startup-idea-validator
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the root directory:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=your_model_name
TAVILY_API_KEY=your_tavily_api_key
```

Get your API keys:

- [OpenRouter](https://openrouter.ai/)
- [Tavily](https://tavily.com/)

**Important:** Never commit your `.env` file or expose your API keys publicly.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔄 How It Works

```text
        Startup Idea
              |
              v
       Market Researcher
              |
              v
       Competitor Analyst
              |
              v
       Customer Researcher
              |
              v
        Business Analyst
              |
              v
      Validation Strategist
              |
              v
        Report Generator
              |
              v
      Final Startup Report
              |
              v
       Interactive Dashboard
```

The six agents execute sequentially, passing relevant findings to subsequent agents to build a more complete evaluation.

## 📈 Startup Evaluation

The final report evaluates the idea across five dimensions:

- Market Opportunity
- Customer Demand
- Competitive Position
- Business Feasibility
- Validation Readiness

The application also generates an overall score and one of the following verdicts:

- **Promising** — Worth validating further.
- **Needs Refinement** — Significant assumptions remain.
- **High Risk** — Major problems need to be addressed.
- **Insufficient Evidence** — Not enough information for a reliable assessment.

Scores are analytical assessments, not probabilities of startup success.

## 🔮 Future Improvements

- [ ] Evidence verification and source reliability scoring.
- [ ] Risk prioritization matrix.
- [ ] Financial scenario simulator.
- [ ] Validation experiment tracking.
- [ ] Save and compare multiple startup ideas.
- [ ] User authentication and cloud-based report storage.
- [ ] Deploy as a publicly accessible web application.

## ⚠️ Disclaimer

Startup Idea Validator is an AI-assisted research and decision-support tool. Its outputs may contain inaccuracies, incomplete information, or unsupported assumptions.

Market estimates, financial projections, and recommendations should be independently verified before making business decisions.

## 👨‍💻 Author

Built as a hands-on project exploring:

- Multi-agent AI systems
- LLM-powered applications
- AI-assisted web research
- Structured AI outputs
- Interactive data visualization
- Business and startup validation

**If you find this project interesting, consider giving the repository a ⭐!**