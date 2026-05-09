#!/usr/bin/env node
/**
 * screenshot.js — Kiro Web Screenshot Skill
 * 使用 Playwright 对指定 URL 进行截图
 *
 * 用法:
 *   node screenshot.js --url <URL> [options]
 *
 * 选项:
 *   --url       <string>   要截图的网页地址 (必填)
 *   --output    <string>   输出文件路径，默认 screenshot.png
 *   --width     <number>   视口宽度，默认 1280
 *   --height    <number>   视口高度，默认 800
 *   --fullPage             截取整个页面（不只是视口），默认 false
 *   --selector  <string>   只截取指定 CSS 选择器的元素（可选）
 *   --wait      <number>   页面加载后额外等待毫秒数，默认 1000
 *   --format    <string>   输出格式 png 或 jpeg，默认 png
 *   --quality   <number>   jpeg 质量 0-100，默认 80（仅 jpeg 有效）
 */

const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

// ── 参数解析 ────────────────────────────────────────────────────────────────
function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    const key = argv[i];
    if (key === '--fullPage') {
      args.fullPage = true;
    } else if (key.startsWith('--')) {
      args[key.slice(2)] = argv[++i];
    }
  }
  return args;
}

const args = parseArgs(process.argv);

// 必填参数检查
if (!args.url) {
  console.error('❌ 错误：请提供 --url 参数');
  console.error('示例：node screenshot.js --url https://example.com');
  process.exit(1);
}

// 参数默认值
const config = {
  url:      args.url,
  output:   args.output   || 'screenshot.png',
  width:    parseInt(args.width)   || 1280,
  height:   parseInt(args.height)  || 800,
  fullPage: args.fullPage || false,
  selector: args.selector || null,
  wait:     parseInt(args.wait)    || 1000,
  format:   args.format   || 'png',
  quality:  parseInt(args.quality) || 80,
};

// 确保输出目录存在
const outputDir = path.dirname(path.resolve(config.output));
if (!fs.existsSync(outputDir)) {
  fs.mkdirSync(outputDir, { recursive: true });
}

// ── 核心截图逻辑 ─────────────────────────────────────────────────────────────
async function takeScreenshot() {
  console.log(`🌐 正在打开浏览器...`);
  const browser = await chromium.launch({
    headless: true,
    args: [
      '--no-sandbox',
      '--disable-setuid-sandbox',
      '--disable-dev-shm-usage',   // 解决 Docker 中共享内存不足问题
      '--disable-gpu',
    ],
  });

  const context = await browser.newContext({
    viewport: { width: config.width, height: config.height },
    userAgent:
      'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 ' +
      '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
  });

  const page = await context.newPage();

  try {
    console.log(`📡 正在加载页面：${config.url}`);
    await page.goto(config.url, {
      waitUntil: 'networkidle',
      timeout: 30000,
    });

    // 额外等待（处理懒加载、动画等）
    if (config.wait > 0) {
      console.log(`⏳ 等待 ${config.wait}ms...`);
      await page.waitForTimeout(config.wait);
    }

    // 截图参数
    const screenshotOptions = {
      path: config.output,
      type: config.format,
      fullPage: config.fullPage,
      ...(config.format === 'jpeg' ? { quality: config.quality } : {}),
    };

    if (config.selector) {
      // 元素截图
      console.log(`🎯 定位元素：${config.selector}`);
      const element = await page.waitForSelector(config.selector, { timeout: 10000 });
      if (!element) {
        throw new Error(`找不到选择器：${config.selector}`);
      }
      await element.screenshot(screenshotOptions);
    } else {
      // 整页 / 视口截图
      await page.screenshot(screenshotOptions);
    }

    // 获取文件大小
    const stat = fs.statSync(config.output);
    const sizeKB = (stat.size / 1024).toFixed(1);

    console.log(`✅ 截图成功！`);
    console.log(`   文件：${path.resolve(config.output)}`);
    console.log(`   大小：${sizeKB} KB`);
    console.log(`   格式：${config.format.toUpperCase()}`);
    console.log(`   分辨率：${config.width}x${config.height}`);

    // 输出 JSON 结果（方便被其他程序解析）
    const result = {
      success: true,
      url: config.url,
      output: path.resolve(config.output),
      sizeBytes: stat.size,
      width: config.width,
      height: config.height,
      format: config.format,
      fullPage: config.fullPage,
    };
    console.log('\n📊 JSON 结果：');
    console.log(JSON.stringify(result, null, 2));

  } finally {
    await browser.close();
  }
}

// ── 入口 ─────────────────────────────────────────────────────────────────────
takeScreenshot().catch((err) => {
  console.error('❌ 截图失败：', err.message);
  process.exit(1);
});
