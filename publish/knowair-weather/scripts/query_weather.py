#!/usr/bin/env python3
"""Query real-time or comprehensive weather data from the Caiyun Weather API."""

import argparse
import json
import os
import sys
import urllib.request
import urllib.error

API_BASE = "https://api.caiyunapp.com/v2.6"

SKYCON_EN = {
    "CLEAR_DAY": "Clear", "CLEAR_NIGHT": "Clear",
    "PARTLY_CLOUDY_DAY": "Partly Cloudy", "PARTLY_CLOUDY_NIGHT": "Partly Cloudy",
    "CLOUDY": "Cloudy", "LIGHT_HAZE": "Light Haze", "MODERATE_HAZE": "Moderate Haze",
    "HEAVY_HAZE": "Heavy Haze", "LIGHT_RAIN": "Light Rain", "MODERATE_RAIN": "Moderate Rain",
    "HEAVY_RAIN": "Heavy Rain", "STORM_RAIN": "Storm Rain",
    "FOG": "Fog", "LIGHT_SNOW": "Light Snow", "MODERATE_SNOW": "Moderate Snow",
    "HEAVY_SNOW": "Heavy Snow", "STORM_SNOW": "Storm Snow",
    "DUST": "Dust", "SAND": "Sand", "WIND": "Windy",
}

SKYCON_ZH = {
    "CLEAR_DAY": "晴", "CLEAR_NIGHT": "晴",
    "PARTLY_CLOUDY_DAY": "多云", "PARTLY_CLOUDY_NIGHT": "多云",
    "CLOUDY": "阴", "LIGHT_HAZE": "轻度雾霾", "MODERATE_HAZE": "中度雾霾",
    "HEAVY_HAZE": "重度雾霾", "LIGHT_RAIN": "小雨", "MODERATE_RAIN": "中雨",
    "HEAVY_RAIN": "大雨", "STORM_RAIN": "暴雨",
    "FOG": "雾", "LIGHT_SNOW": "小雪", "MODERATE_SNOW": "中雪",
    "HEAVY_SNOW": "大雪", "STORM_SNOW": "暴雪",
    "DUST": "浮尘", "SAND": "沙尘", "WIND": "大风",
}

WIND_DIR_EN = {
    0: "N", 1: "NNE", 2: "NE", 3: "ENE", 4: "E", 5: "ESE", 6: "SE", 7: "SSE",
    8: "S", 9: "SSW", 10: "SW", 11: "WSW", 12: "W", 13: "WNW", 14: "NW", 15: "NNW",
}

WIND_DIR_ZH = {
    0: "北", 1: "北东北", 2: "东北", 3: "东东北", 4: "东", 5: "东东南", 6: "东南", 7: "南东南",
    8: "南", 9: "南西南", 10: "西南", 11: "西西南", 12: "西", 13: "西西北", 14: "西北", 15: "北西北",
}


def get_token():
    token = os.environ.get("CAIYUN_TOKEN")
    if token:
        return token.strip()
    config_path = os.path.expanduser("~/.config/knowair/token")
    if os.path.isfile(config_path):
        with open(config_path) as f:
            return f.read().strip()
    return None


def api_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "knowair-skill/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        print(json.dumps({"error": f"HTTP {e.code}: {e.reason}"}))
        sys.exit(1)
    except urllib.error.URLError as e:
        print(json.dumps({"error": f"Network error: {e.reason}"}))
        sys.exit(1)


def aqi_level(aqi, lang):
    if lang == "zh":
        levels = [(50, "优"), (100, "良"), (150, "轻度污染"), (200, "中度污染"), (300, "重度污染")]
        return next((l for v, l in levels if aqi <= v), "严重污染")
    levels = [(50, "Good"), (100, "Moderate"), (150, "Unhealthy for Sensitive"), (200, "Unhealthy"), (300, "Very Unhealthy")]
    return next((l for v, l in levels if aqi <= v), "Hazardous")


def format_realtime(data, lang):
    r = data.get("result", {}).get("realtime", {})
    skycon_map = SKYCON_ZH if lang == "zh" else SKYCON_EN
    wind_map = WIND_DIR_ZH if lang == "zh" else WIND_DIR_EN

    wind = r.get("wind", {})
    wind_dir_idx = int(wind.get("direction", 0) / 22.5 + 0.5) % 16
    aq = r.get("air_quality", {})
    aqi_val = aq.get("aqi", {}).get("chn", 0)
    li = r.get("life_index", {})

    result = {
        "weather": skycon_map.get(r.get("skycon", ""), r.get("skycon", "")),
        "temperature": r.get("temperature"),
        "apparent_temperature": r.get("apparent_temperature"),
        "humidity": f"{r.get('humidity', 0) * 100:.0f}%",
        "cloud_cover": f"{r.get('cloudrate', 0) * 100:.0f}%",
        "visibility": f"{r.get('visibility', 0):.1f} km",
        "pressure": f"{r.get('pressure', 0) / 100:.1f} hPa",
        "wind": {
            "speed": f"{wind.get('speed', 0):.1f} km/h",
            "direction": wind_map.get(wind_dir_idx, ""),
        },
        "precipitation": {
            "local_intensity": r.get("precipitation", {}).get("local", {}).get("intensity", 0),
        },
        "air_quality": {
            "aqi": aqi_val,
            "level": aqi_level(aqi_val, lang),
            "pm25": aq.get("pm25"),
            "pm10": aq.get("pm10"),
            "o3": aq.get("o3"),
            "no2": aq.get("no2"),
            "so2": aq.get("so2"),
            "co": aq.get("co"),
        },
        "life_index": {
            "uv": li.get("ultraviolet", {}).get("desc", ""),
            "comfort": li.get("comfort", {}).get("desc", ""),
        },
    }
    return result


def format_comprehensive(data, lang, include_hourly):
    result = {"realtime": format_realtime(data, lang)}
    r = data.get("result", {})

    # Alerts
    alerts = r.get("alert", {}).get("content", [])
    if alerts:
        result["alerts"] = [
            {
                "title": a.get("title", ""),
                "description": a.get("description", ""),
                "status": a.get("status", ""),
                "source": a.get("source", ""),
            }
            for a in alerts
        ]

    # Daily forecast (3 days)
    daily = r.get("daily", {})
    if daily:
        skycon_map = SKYCON_ZH if lang == "zh" else SKYCON_EN
        days = []
        temps = daily.get("temperature", [])
        skycons = daily.get("skycon_08h_20h", daily.get("skycon", []))
        skycons_night = daily.get("skycon_20h_32h", [])
        precip = daily.get("precipitation", [])
        astro = daily.get("astro", [])

        for i in range(min(3, len(temps))):
            day = {
                "date": temps[i].get("date", "")[:10],
                "temp_high": temps[i].get("max"),
                "temp_low": temps[i].get("min"),
            }
            if i < len(skycons):
                day["weather_day"] = skycon_map.get(skycons[i].get("value", ""), skycons[i].get("value", ""))
            if i < len(skycons_night):
                day["weather_night"] = skycon_map.get(skycons_night[i].get("value", ""), skycons_night[i].get("value", ""))
            if i < len(precip):
                day["precip_probability"] = f"{precip[i].get('probability', 0):.0f}%"
            if i < len(astro):
                day["sunrise"] = astro[i].get("sunrise", {}).get("time", "")
                day["sunset"] = astro[i].get("sunset", {}).get("time", "")
            days.append(day)
        result["daily_forecast"] = days

    # Hourly (optional)
    if include_hourly:
        hourly = r.get("hourly", {})
        if hourly:
            skycon_map = SKYCON_ZH if lang == "zh" else SKYCON_EN
            hours = []
            temps_h = hourly.get("temperature", [])
            skycons_h = hourly.get("skycon", [])
            precip_h = hourly.get("precipitation", [])
            for i in range(min(24, len(temps_h))):
                h = {
                    "time": temps_h[i].get("datetime", ""),
                    "temperature": temps_h[i].get("value"),
                }
                if i < len(skycons_h):
                    h["weather"] = skycon_map.get(skycons_h[i].get("value", ""), skycons_h[i].get("value", ""))
                if i < len(precip_h):
                    h["precip_probability"] = f"{precip_h[i].get('probability', 0):.0f}%"
                hours.append(h)
            result["hourly_forecast"] = hours

    # Forecast description
    fc = r.get("forecast_keypoint", "")
    if fc:
        result["forecast_summary"] = fc

    return result


def main():
    parser = argparse.ArgumentParser(description="Query Caiyun Weather API")
    parser.add_argument("--lng", type=float, required=True, help="Longitude (-180 to 180)")
    parser.add_argument("--lat", type=float, required=True, help="Latitude (-90 to 90)")
    parser.add_argument("--mode", choices=["realtime", "comprehensive"], default="comprehensive")
    parser.add_argument("--include-hourly", action="store_true", help="Include 24h hourly in comprehensive mode")
    parser.add_argument("--lang", choices=["en", "zh"], default="en", help="Output language")
    args = parser.parse_args()

    token = get_token()
    if not token:
        print(json.dumps({"error": "No API token found. Set CAIYUN_TOKEN env var or create ~/.config/knowair/token"}))
        sys.exit(2)

    if args.mode == "realtime":
        url = f"{API_BASE}/{token}/{args.lng},{args.lat}/realtime"
        data = api_get(url)
        result = format_realtime(data, args.lang)
    else:
        url = f"{API_BASE}/{token}/{args.lng},{args.lat}/weather?alert=true&dailysteps=3&hourlysteps=24&lang={args.lang}"
        data = api_get(url)
        result = format_comprehensive(data, args.lang, args.include_hourly)

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
