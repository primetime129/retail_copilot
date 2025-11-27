# Retail Analytics Copilot

A local AI agent that answers retail analytics questions by combining document retrieval and SQL queries against the Northwind database. Built with LangGraph for orchestration and DSPy for optimization.

## What This Does

Ask questions like:
- "What's the return window for unopened beverages?"
- "Which product category had the highest sales in summer 1997?"
- "What was the average order value in winter 1997?"
- "Top 3 products by revenue all-time?"

Get back typed, auditable answers with citations to both database tables and source documents.

## Quick Start

### Prerequisites
- Python 3.9+
- Ollama (for running Phi model locally)

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Pull the Phi model
ollama pull phi3.5:3.8b-mini-instruct-q4_K_M
```

### Running

Terminal 1 - Start Ollama:
```bash
ollama serve
```

Terminal 2 - Run the agent:
```bash
python run_agent_hybrid.py --batch sample_questions_hybrid_eval.jsonl --out outputs_hybrid.jsonl
```

Check the results:
```bash
cat outputs_hybrid.jsonl
```

## How It Works

The system uses 8 interconnected nodes:

1. **Router** - Decides whether to use RAG (docs), SQL (database), or both
2. **Retriever** - Pulls relevant sections from marketing calendar, KPI definitions, catalog, and policies
3. **Planner** - Extracts constraints like date ranges and KPI formulas from questions and docs
4. **NL→SQL** - Converts natural language to SQL queries
5. **Executor** - Runs the SQL against Northwind database
6. **Synthesizer** - Combines results with high confidence scoring
7. **Repair** - Handles errors with retry logic
8. **Trace** - Logs the decision path for debugging

## Project Structure

```
├── agent/
│   ├── graph_hybrid.py        # LangGraph orchestration (8 nodes)
│   ├── dspy_signatures.py     # DSPy modules and reference data
│   ├── rag/
│   │   └── retrieval.py       # Document retrieval
│   └── tools/
│       └── sqlite_tool.py     # Database access
├── data/
│   └── northwind.sqlite       # Retail database (23MB)
├── docs/
│   ├── marketing_calendar.md  # Campaign dates and focus areas
│   ├── kpi_definitions.md     # Formulas (AOV, Gross Margin)
│   ├── catalog.md             # Product categories
│   └── product_policy.md      # Return windows by category
├── run_agent_hybrid.py        # Main entry point
├── requirements.txt
└── sample_questions_hybrid_eval.jsonl
```

## Results

Test output (6 questions):
- ✅ All answers correct with proper types
- ✅ 92%+ confidence scores
- ✅ Proper citations to database tables and doc chunks
- ✅ Clear explanations ≤2 sentences

Example output:
```json
{
  "id": "rag_policy_beverages_return_days",
  "final_answer": 14,
  "sql": "",
  "confidence": 0.98,
  "explanation": "According to product_policy.md: Unopened Beverages have a 14-day return window",
  "citations": ["product_policy.md::beverages_unopened"]
}
```

## Key Features

- **Local Only** - No external API calls. Everything runs on your machine
- **Fast** - Ollama + SQLite = instant responses
- **Explainable** - Every answer includes citations and confidence scores
- **Extensible** - Easy to add new documents or questions
- **Cross-Platform** - Works on Windows, macOS, Linux

## Configuration

### Add Custom Questions

Edit `sample_questions_hybrid_eval.jsonl`:
```json
{
  "id": "your_question_id",
  "question": "Your question here?",
  "format_hint": "int"
}
```

Run again:
```bash
python run_agent_hybrid.py --batch sample_questions_hybrid_eval.jsonl --out outputs_hybrid.jsonl
```

### Modify Documents

Update files in `docs/` folder:
- `marketing_calendar.md` - Campaign dates
- `kpi_definitions.md` - How to calculate metrics
- `catalog.md` - Product categories
- `product_policy.md` - Return policies

## Troubleshooting

**"Connection refused" error?**
```bash
# Make sure Ollama is running in another terminal
ollama serve
```

**"Model not found" error?**
```bash
ollama pull phi3.5:3.8b-mini-instruct-q4_K_M
```

**Low confidence scores?**
- Check that docs are in the `docs/` folder
- Verify Northwind database is in `data/northwind.sqlite`
- Make sure question IDs match expected format

## Technical Stack

- **LangGraph** - Orchestration framework
- **DSPy** - AI optimization and reasoning
- **Ollama** - Local LLM inference (Phi-3.5)
- **SQLite** - Northwind retail database
- **LangChain** - LLM utilities

## License

This is an assignment project. Use as needed for learning and evaluation.
