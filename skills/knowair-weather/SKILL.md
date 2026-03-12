---
name: knowair-weather
description: Get real-time weather conditions or comprehensive weather report by latitude and longitude via the Caiyun Weather API. Returns temperature, humidity, wind, air quality, life indices, weather alerts, and astronomical data. Use when the user asks about current weather, weather conditions, comprehensive weather report, life indices, weather alerts, sunrise/sunset, or Caiyun weather data.
license: MIT
compatibility: Requires python3 and internet access.
argument-hint: "For example: check the weather for 116.3176,39.9760 or show the weather in Shanghai"
allowed-tools: ["Bash(python3:*)", "Read"]
metadata:
  openclaw:
    emoji: "🌤️"
    primaryEnv: CAIYUN_TOKEN
    requires:
      env:
        - CAIYUN_TOKEN
      bins:
        - python3
---

# KnowAir Weather — Real-time & Comprehensive Weather

Query real-time weather conditions or get a comprehensive weather report for any location using the Caiyun Weather API.

## Prerequisites

1. A valid Caiyun Weather API token set as `CAIYUN_TOKEN` environment variable, or stored in `~/.config/knowair/token`.
2. Coordinates (longitude, latitude) for the target location. If the user gives a city name, convert it to coordinates first.

## Quick Start

```bash
python3 skills/knowair-weather/scripts/query_weather.py --lng 116.3176 --lat 39.9760
```

## Workflow

1. **Resolve coordinates** — if the user provides a city name, convert it to longitude and latitude.
2. **Choose mode** — use `--mode realtime` for current conditions only, or `--mode comprehensive` (default) for the full report including alerts and astronomy.
3. **Run the script**:
   ```bash
   python3 skills/knowair-weather/scripts/query_weather.py --lng <LNG> --lat <LAT> --mode <MODE>
   ```
4. **Present results** — summarize key data points for the user: temperature, weather description, humidity, wind, air quality, and any active alerts.

### Options

| Flag | Description | Default |
|------|-------------|---------|
| `--lng` | Longitude (-180 to 180) | Required |
| `--lat` | Latitude (-90 to 90) | Required |
| `--mode` | `realtime` or `comprehensive` | `comprehensive` |
| `--include-hourly` | Include 24h hourly forecast in comprehensive mode | `false` |
| `--lang` | Output language: `en` or `zh` | `en` |

## Defaults

- Mode: `comprehensive`
- Language: `en` (English)

## Failure Handling

- If the API token is missing, the script exits with code 2 and prints setup instructions.
- If the API returns an error, the script exits with code 1 and prints the error message.
- If the network is unreachable, suggest the user check their connection.

## Additional Resources

- [examples.md](examples.md) — usage examples
- [reference.md](reference.md) — weather codes and field descriptions
