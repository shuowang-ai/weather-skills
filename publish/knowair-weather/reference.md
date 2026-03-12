# Reference — knowair-weather

## Caiyun Weather API v2.6

### Endpoints

| Endpoint | Description |
|----------|-------------|
| `/{token}/{lng},{lat}/realtime` | Real-time weather |
| `/{token}/{lng},{lat}/weather` | Comprehensive (all data) |

### Weather Codes (Skycon)

| Code | English | 中文 |
|------|---------|------|
| CLEAR_DAY | Clear | 晴 |
| CLEAR_NIGHT | Clear | 晴 |
| PARTLY_CLOUDY_DAY | Partly Cloudy | 多云 |
| PARTLY_CLOUDY_NIGHT | Partly Cloudy | 多云 |
| CLOUDY | Cloudy | 阴 |
| LIGHT_HAZE | Light Haze | 轻度雾霾 |
| MODERATE_HAZE | Moderate Haze | 中度雾霾 |
| HEAVY_HAZE | Heavy Haze | 重度雾霾 |
| LIGHT_RAIN | Light Rain | 小雨 |
| MODERATE_RAIN | Moderate Rain | 中雨 |
| HEAVY_RAIN | Heavy Rain | 大雨 |
| STORM_RAIN | Storm Rain | 暴雨 |
| FOG | Fog | 雾 |
| LIGHT_SNOW | Light Snow | 小雪 |
| MODERATE_SNOW | Moderate Snow | 中雪 |
| HEAVY_SNOW | Heavy Snow | 大雪 |
| STORM_SNOW | Storm Snow | 暴雪 |
| DUST | Dust | 浮尘 |
| SAND | Sand | 沙尘 |
| WIND | Windy | 大风 |

### AQI Levels

| AQI Range | English | 中文 |
|-----------|---------|------|
| 0–50 | Good | 优 |
| 51–100 | Moderate | 良 |
| 101–150 | Unhealthy for Sensitive | 轻度污染 |
| 151–200 | Unhealthy | 中度污染 |
| 201–300 | Very Unhealthy | 重度污染 |
| 301+ | Hazardous | 严重污染 |

### Units

| Field | Unit |
|-------|------|
| Temperature | °C |
| Humidity | 0–1 (fraction) |
| Wind speed | km/h |
| Visibility | km |
| Pressure | Pa (divide by 100 for hPa) |
| Precipitation intensity | mm/h equivalent (Caiyun scale) |
| PM2.5, PM10 | μg/m³ |
| O3, NO2, SO2 | μg/m³ |
| CO | mg/m³ |

### Life Indices

| Index | Description |
|-------|-------------|
| ultraviolet | UV index level |
| comfort | Comfort level description |
| carWashing | Car wash recommendation |
| dressing | Clothing suggestion |
| coldRisk | Cold/flu risk level |

### Common Coordinates

| City | Longitude | Latitude |
|------|-----------|----------|
| Beijing | 116.3176 | 39.9760 |
| Shanghai | 121.4737 | 31.2304 |
| Guangzhou | 113.2644 | 23.1291 |
| Shenzhen | 114.0579 | 22.5431 |
| Chengdu | 104.0665 | 30.5728 |
| Hangzhou | 120.1551 | 30.2741 |
| Taipei | 121.5654 | 25.0330 |
| Hong Kong | 114.1694 | 22.3193 |
| Tokyo | 139.6917 | 35.6895 |
| New York | -74.0060 | 40.7128 |
