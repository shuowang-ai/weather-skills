[English](README.md) | [中文](README.zh-CN.md)

<p align="center">
  <img src="knowair_logo.png" alt="明气 Logo" width="400"/>
</p>

<h1 align="center">明气 Skills</h1>

<p align="center">
  <b>KnowAir — AI 代理天气技能集</b><br/>
  基于 <a href="https://caiyunapp.com">彩云天气 API</a>
</p>

---

一组用于查询天气数据的 AI 代理技能。为 [Claude Code](https://claude.com/claude-code) 构建，兼容 [ClawhHub](https://clawhub.ai)。

明气（KnowAir）底层使用[彩云天气 API](https://caiyunapp.com) 提供全球天气数据，中国地区覆盖最佳。基于 [明气 Weather-MCP](https://github.com/shuowang-ai/Weather-MCP) 服务器，重新打包为独立技能。

## 技能列表

| 技能 | 描述 |
|------|------|
| [knowair-weather](skills/knowair-weather/) | 实时天气状况，包括温度、湿度、风力、空气质量和生活指数 |
| [knowair-forecast](skills/knowair-forecast/) | 逐小时（最长360小时）和逐日（最长15天）天气预报，支持可配置的详细程度 |
| [knowair-minutely](skills/knowair-minutely/) | 未来2小时分钟级降水预报（中国地区） |
| [knowair-air-quality](skills/knowair-air-quality/) | 来自监测站的空气质量预报，覆盖15天 |
| [knowair-historical](skills/knowair-historical/) | 过去最多72小时的历史天气数据 |

## 安装

```bash
# 安装单个技能
npx skills add https://github.com/shuowang-ai/weather-skills/skills/knowair-weather

# 或安装所有技能
npx skills add https://github.com/shuowang-ai/weather-skills/skills/knowair-weather
npx skills add https://github.com/shuowang-ai/weather-skills/skills/knowair-forecast
npx skills add https://github.com/shuowang-ai/weather-skills/skills/knowair-minutely
npx skills add https://github.com/shuowang-ai/weather-skills/skills/knowair-air-quality
npx skills add https://github.com/shuowang-ai/weather-skills/skills/knowair-historical
```

## 配置

所有技能都需要**彩云天气 API** 令牌。设置环境变量：

```bash
export CAIYUN_TOKEN="your_api_token_here"
```

或创建配置文件 `~/.config/knowair/token`：

```bash
mkdir -p ~/.config/knowair
echo "your_api_token_here" > ~/.config/knowair/token
```

在 [https://platform.caiyunapp.com](https://platform.caiyunapp.com) 获取免费 API 令牌。

## 要求

- Python 3.8+（仅使用标准库，无需 pip 安装依赖）
- 网络连接
- 彩云天气 API 令牌

## 许可证

[MIT](LICENSE)
