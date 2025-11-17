MCP Map Agent – Geocoding & Routing with OpenAI Agents SDK

This project implements two custom MCP (Model Context Protocol) servers for geocoding and routing, and integrates them into a single intelligent Map Assistant Agent using the OpenAI Agents SDK.
The agent can answer natural-language questions, automatically invoke the appropriate MCP tools, and return structured geospatial information.


Agent Features:

1) Two MCP Servers

Geocoding Server (OpenStreetMap Nominatim API)

Forward geocoding (address → lat/lon)

Reverse geocoding (lat/lon → address)

POI search (restaurants, pharmacies, etc.)

Routing Server (OSRM API)

Compute driving route (distance, time, GeoJSON path)

Compute travel time only

Generate distance & duration matrices

2) OpenAI Agents SDK Integration

Both MCP servers are registered via MCPServerStdio

Agent runs a model (e.g., gpt-4o-mini) that selects tools automatically

Fully interactive command-line interface

3) Async HTTP

httpx used for real API calls

Fully non-blocking operations

4) Complete Test Suite

Async tests for all MCP tool implementations

100% test pass rate