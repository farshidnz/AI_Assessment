# Task 3.3 Autonomous Planning Agent with Tool Calling

## Overview
An autonomous agent that plans trips by calling external tools/APIs, maintaining visible scratch-pad reasoning, respecting constraints, and outputting structured JSON itineraries.

## Features
- **Tool Calling**: At least two mock APIs (flights, weather, attractions)
- **Reasoning Logs**: Verbose agent logs show step-by-step planning
- **Constraint Respect**: Enforces budget, dates, etc.
- **JSON Output**: Structured itinerary schema

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Set `OPENAI_API_KEY` environment variable
3. Run the agent: `python agent.py`

## Files
- `tools.py`: Mock tool implementations
- `agent.py`: Main agent script using LangChain
- `requirements.txt`: Dependencies

## Example
Prompt: "Plan a 2-day trip to Auckland for under NZ$500"

Output: JSON itinerary with days, activities, costs.