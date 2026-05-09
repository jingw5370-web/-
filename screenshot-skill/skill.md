# Web Screenshot Skill

## 描述
使用此技能对任意网页进行截图。支持全页截图、视口截图、指定元素截图，适用于服务器/自动化环境。

## 前置条件
在使用此技能前，请确保已安装依赖：
```bash
cd screenshot-skill
npm install
npm run install-browsers
```

## 调用方式

当用户要求对某个网页截图时，使用以下命令：

```bash
node screenshot-skill/screenshot.js --url <URL> [options]
```

## 参数说明

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| `--url` | string | ✅ | - | 要截图的网页地址 |
| `--output` | string | ❌ | `screenshot.png` | 输出文件路径 |
| `--width` | number | ❌ | `1280` | 视口宽度（像素） |
| `--height` | number | ❌ | `800` | 视口高度（像素） |
| `--fullPage` | flag | ❌ | false | 截取完整页面（含滚动区域） |
| `--selector` | string | ❌ | - | 只截取指定 CSS 选择器的元素 |
| `--wait` | number | ❌ | `1000` | 页面加载后额外等待毫秒数 |
| `--format` | string | ❌ | `png` | 输出格式：`png` 或 `jpeg` |
| `--quality` | number | ❌ | `80` | JPEG 质量（0-100，仅 jpeg 有效） |

## 使用示例

### 示例 1：基础截图
```bash
node screenshot-skill/screenshot.js --url https://example.com
```

### 示例 2：全页截图并保存到指定路径
```bash
node screenshot-skill/screenshot.js \
  --url https://github.com \
  --output ./outputs/github.png \
  --fullPage
```

### 示例 3：移动端尺寸截图
```bash
node screenshot-skill/screenshot.js \
  --url https://example.com \
  --width 390 \
  --height 844 \
  --output mobile.png
```

### 示例 4：截取指定元素
```bash
node screenshot-skill/screenshot.js \
  --url https://example.com \
  --selector "#main-content" \
  --output element.png
```

### 示例 5：JPEG 格式，等待动画完成
```bash
node screenshot-skill/screenshot.js \
  --url https://example.com \
  --format jpeg \
  --quality 90 \
  --wait 3000 \
  --output result.jpg
```

## 输出格式
命令执行成功后会输出 JSON 结果，包含：
- `success`: 是否成功
- `url`: 截图的网址
- `output`: 输出文件的绝对路径
- `sizeBytes`: 文件大小（字节）
- `width` / `height`: 视口分辨率
- `format`: 输出格式
- `fullPage`: 是否全页截图

## 在 Claude 中的使用方式
当用户说"帮我截图 XXX 网站"时，识别以下信息：
1. **目标 URL** → `--url`
2. **是否需要全页** → `--fullPage`
3. **设备类型**（手机/桌面）→ 调整 `--width` / `--height`
4. **特定元素** → `--selector`
5. **输出路径** → `--output`

然后构造并执行对应命令，最后将截图文件路径返回给用户。
