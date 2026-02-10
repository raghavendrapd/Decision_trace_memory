# Decision Trace Memory Engine

Hey there! Welcome to the Decision Trace Memory Engine, an agentic AI memory system that leverages **Endee** as its vector database to make smarter decisions based on past experiences.

## What's This All About?
Imagine you're faced with a tough choice—say, launching a new product or investing in a risky venture. Wouldn't it be great if you could instantly recall similar situations from the past and see how they turned out? That's exactly what this system does. Instead of starting from scratch every time, it stores historical decision traces and pulls up relevant ones using semantic similarity. Each trace captures the context, what was done, the reasoning, and the results, helping you make informed choices without repeating old mistakes.

## The Problem We're Solving
In real life, we often make the same decisions over and over without learning from history. Sure, we have logs and documents, but they're hard to search meaningfully. This leads to inefficiencies, inconsistent choices, and missed opportunities because traditional search methods can't grasp the nuances of similar but differently worded scenarios.

## Our Approach
We've built a Decision Trace Memory Engine that turns decision experiences into vector embeddings for easy retrieval via semantic search. Here's how it shines:

- **Smart Storage**: Past decisions become searchable embeddings.
- **Precise Matching**: Endee's vector similarity finds the most relevant historical decisions.
- **Outcome Insights**: Get a clear view of what happened before to guide your next move.
- **Human-Centric Advice**: It's not a black box; it's an advisor that supports your judgment.

## A Real-World Example
Picture this: You're a manager deciding whether to expand your team. The system takes your query, embeds it, searches for similar past expansions, and suggests based on outcomes—like that time a similar move led to great growth or unexpected costs. It's all about learning from experience in an AI-powered way.

**How It Works:**
1. **Feed It Info**: Provide the new decision details.
2. **Turn to Vectors**: Convert text into embeddings.
3. **Hunt for Matches**: Search Endee for similar past cases.
4. **Pull Insights**: Retrieve and review historical outcomes.
5. **Get Advice**: Receive recommendations drawn from experience.

## Tech Under the Hood
- **Python**: The backbone of our code.
- **Endee**: Our go-to vector database for memory.
- **Sentence Transformers**: Using `all-MiniLM-L6-v2` to create those embeddings.
- **Streamlit**: A simple, interactive frontend.
- **Docker & Compose**: Easy local setup for Endee.

## Project Layout
```
Decision_trace_memory/
├── .gitignore
├── app.py                  # The Streamlit interface
├── data                    # Where we store data
├── ingest_decision.py      # Loads decision traces into Endee
├── recall_logic.py         # Handles the core recall and insights
├── README.md               # You're reading this!
└── requirements.txt        # All the Python goodies you need
```

---

## Let's Get You Started

### What You'll Need
- Docker 20.10+ and Docker Compose v2
- Python 3.9 or newer
- At least 2GB RAM free
- Port 8080 open and ready

### Step 1: Fire Up Endee Locally
First, create a `docker-compose.yml` file with this content:

```yaml
services:
  endee:
    image: endeeio/endee-server:latest
    container_name: endee-server
    ports:
      - "8080:8080"
    environment:
      NDD_AUTH_TOKEN: ""
    volumes:
      - endee-data:/data
    restart: unless-stopped

volumes:
  endee-data:
```

Then, launch it:
```bash
docker compose up -d
```

Quick check:
- Head to [http://localhost:8080](http://localhost:8080) for the dashboard.
- Hit [http://localhost:8080/api/v1/health](http://localhost:8080/api/v1/health) for the health check.

### Step 2: Grab the Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Load Up Some Memory
Run this once to populate the system with sample decision traces:
```bash
python ingest_decision.py
```

### Step 4: Launch the App
```bash
streamlit run app.py
```
Visit `http://localhost:8501` to start exploring!

---

## Why Endee?
Endee is the heart of this system—it's where all decision traces live as vector embeddings. Without it, we'd be stuck with basic searches that miss the deeper connections. Every time you recall something, it's Endee doing the heavy lifting with its similarity search.

## What's Next?
We're excited about the future! Ideas include adding time-based fading for old decisions, auto-learning patterns, hooking up large language models for better summaries, and expanding to multiple domains. Stay tuned!

## Wrapping Up
This project is a fun dive into how vector databases can create AI that's truly aware of its history. By drawing on past decisions, we can avoid pitfalls and build more reliable systems. Give it a try, and let us know what you think!
