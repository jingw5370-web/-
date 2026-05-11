#!/usr/bin/env python3
"""生成碳中和主题 SVG 图片（纯标准库，无第三方依赖）"""

SVG = '''<?xml version="1.0" encoding="UTF-8"?>
<svg width="960" height="600" viewBox="0 0 960 600"
     xmlns="http://www.w3.org/2000/svg"
     xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <!-- 背景渐变 -->
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%"   stop-color="#071a0e"/>
      <stop offset="50%"  stop-color="#0d3d22"/>
      <stop offset="100%" stop-color="#1a6b3a"/>
    </linearGradient>

    <!-- 卡片背景 -->
    <linearGradient id="cardGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%"   stop-color="#ffffff" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.03"/>
    </linearGradient>

    <!-- 绿色光晕 -->
    <radialGradient id="glow1" cx="50%" cy="50%" r="50%">
      <stop offset="0%"   stop-color="#4caf50" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#4caf50" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2" cx="50%" cy="50%" r="50%">
      <stop offset="0%"   stop-color="#69f0ae" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#69f0ae" stop-opacity="0"/>
    </radialGradient>

    <!-- 标题渐变 -->
    <linearGradient id="titleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%"   stop-color="#a5d6a7"/>
      <stop offset="50%"  stop-color="#69f0ae"/>
      <stop offset="100%" stop-color="#b9f6ca"/>
    </linearGradient>

    <!-- 进度条渐变 -->
    <linearGradient id="barGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%"   stop-color="#43a047"/>
      <stop offset="100%" stop-color="#69f0ae"/>
    </linearGradient>

    <!-- 按钮渐变 -->
    <linearGradient id="btnGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%"   stop-color="#2e7d32"/>
      <stop offset="100%" stop-color="#43a047"/>
    </linearGradient>

    <!-- 裁剪：进度条 -->
    <clipPath id="bar1"><rect x="0" y="0" width="780" height="7" rx="3.5"/></clipPath>

    <!-- 动画：旋转 -->
    <style>
      .spin { transform-origin: 476px 492px; animation: spin 12s linear infinite; }
      @keyframes spin { to { transform: rotate(360deg); } }
      .pulse { animation: pulse 2s ease-in-out infinite; }
      @keyframes pulse {
        0%,100% { r: 4; opacity:0.9; }
        50%      { r: 6; opacity:0.4; }
      }
      .float1 { animation: fl1 9s ease-in-out infinite; }
      .float2 { animation: fl2 11s ease-in-out infinite; }
      .float3 { animation: fl3 7s ease-in-out infinite; }
      @keyframes fl1 { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-14px)} }
      @keyframes fl2 { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-9px)}  }
      @keyframes fl3 { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-18px)} }
    </style>
  </defs>

  <!-- ── 背景 ── -->
  <rect width="960" height="600" fill="url(#bg)"/>

  <!-- 装饰光晕 -->
  <ellipse cx="820" cy="120" rx="260" ry="220" fill="url(#glow1)"/>
  <ellipse cx="120" cy="520" rx="180" ry="150" fill="url(#glow2)"/>

  <!-- 装饰粒子 -->
  <circle cx="60"  cy="80"  r="3" fill="#69f0ae" opacity="0.25"/>
  <circle cx="120" cy="160" r="2" fill="#a5d6a7" opacity="0.2"/>
  <circle cx="880" cy="200" r="4" fill="#69f0ae" opacity="0.2"/>
  <circle cx="900" cy="480" r="2" fill="#a5d6a7" opacity="0.3"/>
  <circle cx="40"  cy="400" r="5" fill="#4caf50" opacity="0.15"/>
  <circle cx="200" cy="50"  r="3" fill="#69f0ae" opacity="0.18"/>
  <circle cx="780" cy="560" r="4" fill="#a5d6a7" opacity="0.2"/>

  <!-- 叶片装饰（右上角） -->
  <g transform="translate(800,60) rotate(-30)" opacity="0.18" class="float3">
    <ellipse cx="0" cy="-30" rx="14" ry="35" fill="#69f0ae"/>
    <line x1="0" y1="-60" x2="0" y2="10" stroke="#43a047" stroke-width="2"/>
  </g>
  <g transform="translate(860,100) rotate(20)" opacity="0.12" class="float1">
    <ellipse cx="0" cy="-20" rx="10" ry="26" fill="#a5d6a7"/>
    <line x1="0" y1="-40" x2="0" y2="8" stroke="#43a047" stroke-width="1.5"/>
  </g>

  <!-- ── 主卡片 ── -->
  <rect x="50" y="40" width="860" height="520" rx="24"
        fill="url(#cardGrad)" stroke="#4caf50" stroke-opacity="0.2" stroke-width="1"/>

  <!-- ── 顶部徽章 ── -->
  <rect x="80" y="72" width="230" height="30" rx="15"
        fill="#4caf50" fill-opacity="0.18" stroke="#4caf50" stroke-opacity="0.35" stroke-width="1"/>
  <circle cx="103" cy="87" r="5" fill="#66bb6a" class="pulse"/>
  <text x="118" y="92" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="12" fill="#a5d6a7" letter-spacing="1.5">CARBON NEUTRALITY 2060</text>

  <!-- ── 主标题 ── -->
  <text x="80" y="158" font-family="'PingFang SC','Microsoft YaHei','Noto Sans SC',sans-serif"
        font-size="62" font-weight="700" letter-spacing="-1" fill="url(#titleGrad)">碳中和</text>
  <text x="80" y="188" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="18" font-weight="300" fill="#c8f0d2" fill-opacity="0.6" letter-spacing="5">CARBON NEUTRAL</text>

  <!-- ── 描述文字 ── -->
  <text x="80" y="225" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="14" fill="#c8f0d2" fill-opacity="0.6" line-height="1.8">
    通过减少碳排放与增加碳汇，实现二氧化碳净零排放。
  </text>
  <text x="80" y="247" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="14" fill="#c8f0d2" fill-opacity="0.55">
    中国承诺 2030 年前碳达峰、2060 年前实现碳中和，
  </text>
  <text x="80" y="269" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="14" fill="#c8f0d2" fill-opacity="0.55">
    共同构建人与自然和谐共生的美好地球家园。
  </text>

  <!-- ── 数据卡片 ── -->
  <!-- 卡片1 -->
  <rect x="80" y="295" width="210" height="100" rx="14"
        fill="#ffffff" fill-opacity="0.05" stroke="#78dc8c" stroke-opacity="0.15" stroke-width="1"/>
  <text x="102" y="323" font-size="26">🌱</text>
  <text x="102" y="355" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="30" font-weight="700" fill="#69f0ae">30.7</text>
  <text x="102" y="372" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="12" fill="#c8f0d2" fill-opacity="0.45">亿吨 CO₂/年</text>
  <text x="102" y="388" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="12" fill="#c8f0d2" fill-opacity="0.55">森林碳汇吸收量</text>

  <!-- 卡片2 -->
  <rect x="305" y="295" width="210" height="100" rx="14"
        fill="#ffffff" fill-opacity="0.05" stroke="#78dc8c" stroke-opacity="0.15" stroke-width="1"/>
  <text x="327" y="323" font-size="26">☀️</text>
  <text x="327" y="355" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="30" font-weight="700" fill="#69f0ae">1200</text>
  <text x="327" y="372" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="12" fill="#c8f0d2" fill-opacity="0.45">GW</text>
  <text x="327" y="388" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="12" fill="#c8f0d2" fill-opacity="0.55">2030 新能源装机目标</text>

  <!-- 卡片3 -->
  <rect x="530" y="295" width="210" height="100" rx="14"
        fill="#ffffff" fill-opacity="0.05" stroke="#78dc8c" stroke-opacity="0.15" stroke-width="1"/>
  <text x="552" y="323" font-size="26">⚡</text>
  <text x="552" y="355" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="30" font-weight="700" fill="#69f0ae">-65%</text>
  <text x="552" y="372" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="12" fill="#c8f0d2" fill-opacity="0.45">GDP 碳强度</text>
  <text x="552" y="388" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="12" fill="#c8f0d2" fill-opacity="0.55">相比 2005 年降幅目标</text>

  <!-- ── 进度条区 ── -->
  <text x="80" y="425" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="12" fill="#c8f0d2" fill-opacity="0.45" letter-spacing="2">能源转型进度</text>

  <!-- 进度1：风力 78% -->
  <text x="80"  y="450" font-family="sans-serif" font-size="13" fill="#c8f0d2" fill-opacity="0.8">🌬️ 风力发电</text>
  <text x="840" y="450" font-family="sans-serif" font-size="13" fill="#69f0ae" font-weight="600" text-anchor="end">78%</text>
  <rect x="80" y="455" width="770" height="7" rx="3.5" fill="#ffffff" fill-opacity="0.07"/>
  <rect x="80" y="455" width="600" height="7" rx="3.5" fill="url(#barGrad)"/>

  <!-- 进度2：太阳能 65% -->
  <text x="80"  y="480" font-family="sans-serif" font-size="13" fill="#c8f0d2" fill-opacity="0.8">☀️ 太阳能发电</text>
  <text x="840" y="480" font-family="sans-serif" font-size="13" fill="#69f0ae" font-weight="600" text-anchor="end">65%</text>
  <rect x="80" y="485" width="770" height="7" rx="3.5" fill="#ffffff" fill-opacity="0.07"/>
  <rect x="80" y="485" width="501" height="7" rx="3.5" fill="url(#barGrad)"/>

  <!-- 进度3：储能 42% -->
  <text x="80"  y="510" font-family="sans-serif" font-size="13" fill="#c8f0d2" fill-opacity="0.8">🔋 储能系统部署</text>
  <text x="840" y="510" font-family="sans-serif" font-size="13" fill="#69f0ae" font-weight="600" text-anchor="end">42%</text>
  <rect x="80" y="515" width="770" height="7" rx="3.5" fill="#ffffff" fill-opacity="0.07"/>
  <rect x="80" y="515" width="323" height="7" rx="3.5" fill="url(#barGrad)"/>

  <!-- ── 分隔线 ── -->
  <line x1="80" y1="536" x2="880" y2="536" stroke="#78dc8c" stroke-opacity="0.12" stroke-width="1"/>

  <!-- ── 底部：双碳目标 + 按钮 ── -->
  <!-- 目标环 -->
  <circle cx="116" cy="562" r="22" fill="none" stroke="#43a047" stroke-width="2.5"/>
  <circle cx="116" cy="562" r="29" fill="none" stroke="#43a047"
          stroke-opacity="0.2" stroke-width="1" stroke-dasharray="4 3" class="spin"/>
  <text x="116" y="569" font-size="18" text-anchor="middle">🌍</text>

  <text x="152" y="554" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="15" font-weight="600" fill="#a5d6a7">双碳目标</text>
  <text x="152" y="573" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="12" fill="#c8f0d2" fill-opacity="0.5">2030 碳达峰 · 2060 碳中和</text>

  <!-- 按钮 -->
  <rect x="720" y="547" width="140" height="38" rx="12" fill="url(#btnGrad)"
        filter="drop-shadow(0 6px 16px rgba(46,125,50,0.4))"/>
  <rect x="720" y="547" width="140" height="19" rx="12" fill="#ffffff" fill-opacity="0.07"/>
  <text x="790" y="571" font-family="'PingFang SC','Microsoft YaHei',sans-serif"
        font-size="14" font-weight="600" fill="#e8f5e9" text-anchor="middle"
        letter-spacing="1">了解更多 →</text>

</svg>'''

output_path = "/projects/sandbox/-/carbon-neutral.svg"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(SVG)

print(f"✅ SVG 已生成：{output_path}")
print(f"   尺寸：960 × 600 px")
