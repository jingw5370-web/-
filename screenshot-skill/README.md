# 📸 Screenshot Skill

> 基于 Playwright 的网页截图工具，专为 Kiro / Claude Skill 设计，适用于服务器和自动化环境。

---

## ✨ 功能特性

- ✅ 支持任意网页 URL 截图
- ✅ 全页截图（自动滚动高度）
- ✅ 自定义视口分辨率（桌面 / 移动端模拟）
- ✅ 指定 CSS 选择器截取单个元素
- ✅ 支持 PNG / JPEG 格式输出
- ✅ 可配置页面加载等待时间
- ✅ 无头浏览器，适合 CI/CD、Docker 等无界面环境
- ✅ 输出结构化 JSON 结果

---

## 🚀 快速开始

### 1. 安装依赖

```bash
cd screenshot-skill
npm install
npm run install-browsers   # 下载 Chromium 浏览器（约 150MB）
```

### 2. 运行示例

```bash
# 基础截图
node screenshot.js --url https://example.com

# 全页截图
node screenshot.js --url https://github.com --fullPage --output github-full.png

# 移动端截图
node screenshot.js --url https://example.com --width 390 --height 844

# 截取指定元素
node screenshot.js --url https://example.com --selector "header" --output header.png
```

---

## 📁 项目结构

```
screenshot-skill/
├── screenshot.js   # 核心截图脚本
├── package.json    # 依赖配置
├── skill.md        # Kiro/Claude Skill 配置文件
└── README.md       # 本文档
```

---

## ⚙️ 完整参数

```
--url        要截图的网页地址（必填）
--output     输出文件路径（默认：screenshot.png）
--width      视口宽度，像素（默认：1280）
--height     视口高度，像素（默认：800）
--fullPage   截取完整页面含滚动区域（开关，无需值）
--selector   CSS 选择器，只截取该元素（可选）
--wait       额外等待毫秒数（默认：1000）
--format     输出格式 png/jpeg（默认：png）
--quality    JPEG 质量 0-100（默认：80）
```

---

## 🐳 Docker 支持

在 Docker 环境中运行时，Playwright 已内置处理 `--no-sandbox` 和 `--disable-dev-shm-usage` 参数，无需额外配置。

推荐使用官方镜像：

```dockerfile
FROM mcr.microsoft.com/playwright:v1.44.0-jammy
WORKDIR /app
COPY . .
RUN npm install
```

---

## 🔧 作为 Kiro Skill 使用

将整个 `screenshot-skill/` 目录放入你的项目，然后在 Kiro 中引用 `skill.md`：

```
.kiro/skills/screenshot-skill/skill.md
```

Kiro 会自动加载该技能，并在用户请求截图时调用。

---

## 📄 许可证

MIT
