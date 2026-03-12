# Examples — knowair-weather

## Check weather in Beijing

**User:** What's the weather like in Beijing right now?

**Command:**
```bash
python3 skills/knowair-weather/scripts/query_weather.py --lng 116.3176 --lat 39.9760
```

**Response style:** "Currently in Beijing: 22°C, Partly Cloudy, humidity 45%, wind NW at 12.3 km/h. AQI 78 (Moderate). UV index is moderate."

## Real-time only (Shanghai)

**User:** 上海现在什么天气？

**Command:**
```bash
python3 skills/knowair-weather/scripts/query_weather.py --lng 121.4737 --lat 31.2304 --mode realtime --lang zh
```

**Response style:** "上海当前：25°C，多云，湿度 62%，东南风 8.5 km/h。AQI 55（良）。"

## Comprehensive weather with hourly forecast

**User:** Give me a full weather report for Shenzhen, including the next 24 hours.

**Command:**
```bash
python3 skills/knowair-weather/scripts/query_weather.py --lng 114.0579 --lat 22.5431 --mode comprehensive --include-hourly
```

**Response style:** Summarize realtime conditions, list any active alerts, mention the 3-day outlook, and highlight key hourly changes (e.g., "Rain expected starting at 3 PM").

## Check for weather alerts

**User:** Are there any weather warnings for Guangzhou?

**Command:**
```bash
python3 skills/knowair-weather/scripts/query_weather.py --lng 113.2644 --lat 23.1291
```

**Response style:** If alerts exist, present each warning title, status, and description. If none: "No active weather alerts for Guangzhou."
