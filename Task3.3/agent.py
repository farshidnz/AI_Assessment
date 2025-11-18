from langchain.agents import initialize_agent, AgentType
from langchain.chat_models import ChatOpenAI
from tools import search_flights, get_weather, get_attractions
import os
import json
import time

# Assume OPENAI_API_KEY is set in environment
llm = ChatOpenAI(temperature=0, model="gpt-3.5-turbo")

tools = [search_flights, get_weather, get_attractions]

agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.OPENAI_FUNCTIONS,
    verbose=True,  # This provides scratch-pad reasoning in logs
    max_iterations=10
)

def plan_trip(prompt):
    # Enhanced prompt with assumptions and schema
    full_prompt = f"""
{prompt}

Assumptions:
- Origin city: Wellington (for flights)
- Travel dates: Starting tomorrow (2023-11-01 for day 1, 2023-11-02 for day 2) - adjust if needed
- Currency: NZD
- Respect the budget constraint strictly

Use the available tools to gather information on flights, weather, and attractions.

Output the final itinerary in valid JSON format with the following schema:
{{
  "destination": "string",
  "duration_days": number,
  "budget": number,
  "total_cost": number,
  "days": [
    {{
      "day": number,
      "date": "YYYY-MM-DD",
      "activities": [
        {{
          "time": "string (e.g., morning, afternoon, evening)",
          "activity": "string",
          "cost": number,
          "details": "string"
        }}
      ]
    }}
  ]
}}

Ensure total_cost <= budget.
"""
    result = agent.run(full_prompt)
    # The result should be the JSON string
    try:
        itinerary = json.loads(result)
        return itinerary
    except json.JSONDecodeError:
        return {"error": "Failed to parse JSON", "raw_output": result}

if __name__ == "__main__":
    prompt = "Plan a 2-day trip to Auckland for under NZ$500"
    itinerary = plan_trip(prompt)
    print(json.dumps(itinerary, indent=2))

    status = 'success' if 'error' not in itinerary else 'failure'
    metrics_file = '/data/metrics.json'
    try:
        with open(metrics_file, 'r') as f:
            metrics_list = json.load(f)
    except FileNotFoundError:
        metrics_list = []
    metrics_list.append({
        'task': '3.3',
        'timestamp': time.time(),
        'status': status
    })
    with open(metrics_file, 'w') as f:
        json.dump(metrics_list, f, indent=2)