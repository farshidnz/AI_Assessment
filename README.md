# AI Assessment Project

Containerized AI systems implementing various autonomous tasks with monitoring dashboard.

## Tasks Implemented

### Task 3.1: Chat System
- OpenAI-powered chat with conversation history
- Logs latency and API costs per message

### Task 3.2: Retrieval-Augmented QA
- Ingests 47.8MB of text corpus
- FastAPI endpoint with Chroma vector search
- ≤300ms median retrieval time
- Top-5 retrieval accuracy evaluation

### Task 3.3: Autonomous Planning Agent
- LangChain agent with tool calling
- Plans trips using mock APIs (flights, weather, attractions)
- Respects budget constraints
- Outputs structured JSON itineraries

### Task 3.4: Self-Healing Code Assistant
- Generates code from natural language
- Iterative error correction (up to 3 attempts)
- Supports Rust (cargo test) and Python (pytest)
- Streams progress to console

## Dashboard
Streamlit app displaying:
- Latency metrics over time
- Cost metrics over time
- Retrieval accuracy curves
- Agent success/failure breakdown

## Running the Project

1. Ensure Docker and docker-compose are installed
2. Set required environment variables (OPENAI_API_KEY, etc.)
3. Run `docker-compose up`
4. Access dashboard at http://localhost:8501
5. QA endpoint at http://localhost:8002

## Metrics Collection
All tasks log metrics to a shared volume (`/data/metrics.json`) for dashboard visualization.