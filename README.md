# Decision Trace Memory Engine

An agentic AI memory system built using **Endee** as a vector database.

## Overview
The Decision Trace Memory Engine is an AI/ML system designed to help future decisions by recalling relevant past experiences. Instead of treating each decision as a fresh event, the system stores historical decision traces and retrieves similar past decisions using semantic similarity.

Each decision trace includes the context, the action taken, the reasoning behind it, and the eventual outcome. When a new decision is evaluated, the system searches for similar past situations and surfaces their outcomes to support better decision-making.

## Problem Statement
In many real-world scenarios, decisions are repeated over time without learning from previous outcomes. Although historical data may exist, it is often stored as logs or documents that cannot be meaningfully searched.

* **Repeated Mistakes**: Failing to learn from the past leads to inefficiency.
* **Inconsistency**: A lack of long-term organizational memory results in inconsistent choices.
* **Search Limitations**: Traditional keyword search or relational databases are ineffective for comparing decision contexts that are similar in meaning but different in wording.

## Solution
This project introduces a Decision Trace Memory Engine that stores decision experiences as vector embeddings and retrieves them using semantic similarity search.

* **Semantic Memory**: Stores past decisions as searchable embeddings.
* **Vector Similarity**: Uses Endee to find relevant historical decisions.
* **Outcome Awareness**: Surfaces past results to guide new decisions.
* **Decision Support**: Acts as an advisor rather than a fully automated black box.

## Practical Use Case
This project demonstrates an agentic AI workflow where memory directly influences future behavior.

**Workflow:**
1. **Input**: New decision text is provided.
2. **Embed**: Text is converted into vector embeddings.
3. **Search**: Vector similarity search is performed using Endee.
4. **Retrieve**: Similar past decisions are pulled from the database.
5. **Analyze**: Outcomes are reviewed.
6. **Recommend**: A recommendation is provided based on past experience.

## Technology Stack
* **Python**: Core programming language.
* **Endee**: Vector database used as the core memory layer.
* **Sentence Transformers**: `all-MiniLM-L6-v2` for embedding generation.
* **Streamlit**: Lightweight demonstration interface.
* **Docker & Docker Compose**: For running Endee locally.

## Project Structure
```
Decision_trace_memory/
├── .gitignore
├── app.py                  # Streamlit frontend
├── data                    # Directory for data storage
├── ingest_decision.py      # Stores decision traces in Endee
├── recall_logic.py         # Core recall and insight logic
├── README.md               # Project documentation
└── requirements.txt        # Project dependencies
```

---

## Getting Started

### Prerequisites
* Docker version 20.10 or later
* Docker Compose v2
* Python 3.9 or later
* At least 2GB of available RAM
* Port 8080 available

### 1. Running Endee Locally
Create a file named `docker-compose.yml`:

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

Start the server:
```bash
docker compose up -d
```

**Verify:**
* **Dashboard**: [http://localhost:8080](http://localhost:8080)
* **Health endpoint**: [http://localhost:8080/api/v1/health](http://localhost:8080/api/v1/health)

### 2. Installing Dependencies
```bash
pip install -r requirements.txt
```

### 3. Ingesting Decision Memory
Run this once to store historical decision traces:
```bash
python ingest_decision.py
```

### 4. Running the Application
```bash
streamlit run app.py
```
Open the application at: `http://localhost:8501`

---

## Role of Endee
Endee serves as the primary memory system for the application. All decision traces are stored as vector embeddings in Endee. Every recall operation relies on Endee’s vector similarity search to retrieve relevant past experiences. The system cannot function without Endee, as semantic comparison is not possible using traditional databases.

## Future Improvements
* Introduce **time-based decay** for older decisions.
* Learn **outcome patterns** automatically instead of using keyword rules.
* Integrate **LLMs** for richer reasoning summaries.
* Support **multiple decision domains**.

## Conclusion
The Decision Trace Memory Engine shows how vector databases like Endee can be used to build experience-aware AI systems. By recalling and learning from past decisions, the system helps prevent repeated mistakes and supports more consistent decision-making.
