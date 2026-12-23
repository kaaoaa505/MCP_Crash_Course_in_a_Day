"""A minimal MCP weather server example.

This file was originally an empty placeholder that imported a non‑existent
``FastMCP`` class. The MCP Python server is provided by the ``mcp`` package and
exposes a :class:`MCPServer` class.  The example below mirrors the official
Python weather server from the quick‑start resources. It defines two tools
``get_forecast`` and ``get_alerts`` that call the National Weather Service
API. The server runs over stdio by default.

To keep the example lightweight and to avoid pulling in a heavy HTTP client,
we use the ``httpx2`` library (a re‑export of ``httpx`` with async support)
which is already listed as a dependency in the repository.  If ``httpx2`` is
not installed you can replace it with the standard ``httpx`` package.
"""

from __future__ import annotations

from typing import Any
# The example originally imported ``httpx2`` which is a re‑export of ``httpx``.
# If ``httpx2`` is not installed in the environment, importing it will raise
# a ``ModuleNotFoundError``.  The code uses only ``AsyncClient`` from the
# library, which is available in the standard ``httpx`` package.  Importing
# ``httpx`` directly therefore works in both cases and keeps the example
# functional without additional dependencies.
import httpx
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel, Field, RootModel

# Initialize the MCP server with a name that identifies the tool set.
mcp = MCPServer("weather")

# ---------------------------------------------------------------------------
# Constants for the NWS API.
# ---------------------------------------------------------------------------
NWS_API_BASE = "https://api.weather.gov"
USER_AGENT = "weather-app/1.0"

# ---------------------------------------------------------------------------
# Pydantic models representing the API responses.
# ---------------------------------------------------------------------------
class Alert(BaseModel):
    """One active weather alert."""

    event: str = Field(description="The kind of weather event")
    area: str = Field(description="The area the alert covers")
    severity: str = Field(description="How severe the event is")
    description: str = Field(description="What is happening")
    instructions: str = Field(description="What people in the area should do")


class Alerts(RootModel[list[Alert]]):
    """The output schema of ``get_alerts``: a top‑level array, not an object.

    A plain ``list[Alert]`` annotation would be wrapped as ``{"result": […]}``.
    A :class:`RootModel` over a list serializes as the bare list.
    """


class Period(BaseModel):
    """One period of a forecast."""

    name: str = Field(description="Label for the period, e.g. Tonight or Tuesday")
    temperature: int = Field(description="Forecast temperature")
    temperature_unit: str = Field(description="Unit of the temperature, F or C")
    wind_speed: str = Field(description="Wind speed, e.g. 10 to 15 mph")
    wind_direction: str = Field(description="Wind direction as a compass point")
    detailed_forecast: str = Field(description="Prose description of the period")


class Forecast(BaseModel):
    """The output schema of ``get_forecast``: the object case, for contrast."""

    latitude: float = Field(description="Latitude the forecast is for")
    longitude: float = Field(description="Longitude the forecast is for")
    periods: list[Period] = Field(description="The forecast periods, soonest first")


# ---------------------------------------------------------------------------
# Helper for making requests to the NWS API.
# ---------------------------------------------------------------------------
async def make_nws_request(url: str) -> dict[str, Any] | None:
    """Make a request to the NWS API with proper error handling."""
    headers = {"User-Agent": USER_AGENT, "Accept": "application/geo+json"}
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception:
            return None


# ---------------------------------------------------------------------------
# Tool definitions.
# ---------------------------------------------------------------------------
@mcp.tool()
async def get_alerts(state: str) -> Alerts:
    """Get weather alerts for a US state.

    Args:
        state: Two‑letter US state code (e.g. CA, NY)
    """
    url = f"{NWS_API_BASE}/alerts/active/area/{state.upper()}"
    data = await make_nws_request(url)

    if not data or "features" not in data:
        raise ToolError(f"Unable to fetch alerts for {state.upper()}.")

    # An empty result is an empty array, not an error.
    return Alerts(
        [
            Alert(
                event=props.get("event") or "Unknown",
                area=props.get("areaDesc") or "Unknown",
                severity=props.get("severity") or "Unknown",
                description=props.get("description") or "No description available",
                instructions=props.get("instruction") or "No specific instructions provided",
            )
            for props in (feature["properties"] for feature in data["features"])
        ]
    )


@mcp.tool()
async def get_forecast(latitude: float, longitude: float) -> Forecast:
    """Get weather forecast for a location.

    Args:
        latitude: Latitude of the location
        longitude: Longitude of the location
    """
    points_url = f"{NWS_API_BASE}/points/{latitude},{longitude}"
    points_data = await make_nws_request(points_url)

    if not points_data:
        raise ToolError("Unable to fetch forecast data for this location.")

    forecast_url = points_data["properties"]["forecast"]
    forecast_data = await make_nws_request(forecast_url)

    if not forecast_data:
        raise ToolError("Unable to fetch detailed forecast.")

    periods = forecast_data["properties"]["periods"][:5]
    if not periods:
        raise ToolError("No forecast periods available.")

    return Forecast(
        latitude=latitude,
        longitude=longitude,
        periods=[
            Period(
                name=period["name"],
                temperature=period["temperature"],
                temperature_unit=period["temperatureUnit"],
                wind_speed=period["windSpeed"],
                wind_direction=period["windDirection"],
                detailed_forecast=period["detailedForecast"],
            )
            for period in periods
        ],
    )


# ---------------------------------------------------------------------------
# Entry point.
# ---------------------------------------------------------------------------
def main() -> None:
    """Start the server. By default it runs over stdio."""
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
