# **MCP Map Agent**

This project implements two **MCP (Model Context Protocol) servers** and integrates them with the **OpenAI Agents SDK** to build a map assistant capable of geocoding, reverse geocoding, POI search, routing, travel-time estimation, and distance-matrix generation.

##  Features

* **Geocoding MCP Server** (Nominatim API)

  * forward geocoding
  * reverse geocoding
  * POI search

* **Routing MCP Server** (OSRM API)

  * route (distance, time, GeoJSON)
  * travel time
  * distance matrix

* **Map Agent** using OpenAI Agents SDK

  * automatic tool selection


## Installation

```bash
git clone <repo>
cd mcp_map_agent
python -m venv venv
venv\Scripts\activate   
pip install -r requirements.txt
```

Create `.env`:

```
OPENAI_API_KEY=your_key
```


---

## Running the Agent

```bash
python agent/agent.py
```

Example query:

```
Find the coordinates of Beirut.
```

---

## Testing

```bash
pytest -q
```

---

## Structure

```
agent/agent.py          # agent setup
servers/                # MCP servers
tests/                  # async test suite
```

---

