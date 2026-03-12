[English](README.md) | [中文](README.zh-CN.md)

<p align="center">
  <img src="knowair_logo.png" alt="KnowAir Logo" width="400"/>
</p>

<h1 align="center">KnowAir Skills</h1>

<p align="center">
  <b>明气 — AI Agent Skills for Weather Data</b><br/>
  Powered by <a href="https://caiyunapp.com">Caiyun Weather API</a>
</p>

---

A collection of AI agent skills for querying weather data. Built for [Claude Code](https://claude.com/claude-code) and compatible with [ClawhHub](https://clawhub.ai).

KnowAir (明气) uses the [Caiyun Weather API](https://caiyunapp.com) under the hood to provide accurate weather data for locations worldwide, with the best coverage in China. Based on the [KnowAir Weather-MCP](https://github.com/shuowang-ai/Weather-MCP) server, repackaged as self-contained skills.

## Skills

| Skill | Description |
|-------|-------------|
| [knowair-weather](skills/knowair-weather/) | Real-time weather conditions including temperature, humidity, wind, air quality, and life indices |
| [knowair-forecast](skills/knowair-forecast/) | Hourly (up to 360h) and daily (up to 15d) weather forecasts with configurable detail levels |
| [knowair-minutely](skills/knowair-minutely/) | Minute-level precipitation forecast for the next 2 hours (China) |
| [knowair-air-quality](skills/knowair-air-quality/) | Air quality forecast from monitoring stations with 15-day coverage |
| [knowair-historical](skills/knowair-historical/) | Historical weather data up to 72 hours back |

## Installation

```bash
# Install a single skill
npx skills add https://github.com/shuowang-ai/weather-skills/skills/knowair-weather

# Or install all skills
npx skills add https://github.com/shuowang-ai/weather-skills/skills/knowair-weather
npx skills add https://github.com/shuowang-ai/weather-skills/skills/knowair-forecast
npx skills add https://github.com/shuowang-ai/weather-skills/skills/knowair-minutely
npx skills add https://github.com/shuowang-ai/weather-skills/skills/knowair-air-quality
npx skills add https://github.com/shuowang-ai/weather-skills/skills/knowair-historical
```

## Configuration

All skills require a **Caiyun Weather API** token. Set it as an environment variable:

```bash
export CAIYUN_TOKEN="your_api_token_here"
```

Or create a config file at `~/.config/knowair/token`:

```bash
mkdir -p ~/.config/knowair
echo "your_api_token_here" > ~/.config/knowair/token
```

Get your free API token at [https://platform.caiyunapp.com](https://platform.caiyunapp.com).

## Requirements

- Python 3.8+ (stdlib only, no pip dependencies)
- Internet access
- Caiyun Weather API token

## License

[MIT](LICENSE)
