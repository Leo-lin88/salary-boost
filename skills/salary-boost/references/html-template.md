# HTML 报告模板

## 设计规范

- 配色：纸色背景 (`#f6f3ed`) + 深蓝 (`#172033`) 主色 + 金色 (`#b99352`) 强调
- 字体：`"Aptos", "Segoe UI", "PingFang SC", "Microsoft YaHei"` 优先，标题用 `Georgia` 衬线增加高级感
- 布局：桌面端宽屏优先，min-width 1180px，网格布局
- 自包含：所有 CSS 内联，零外部依赖
- 纸质感：卡片圆角 26px，大阴影，柔和米白背景，内边框线

## 模板变量说明

以下是 AI 在生成报告时需要替换的变量：

```
{{USER_NAME}}           - 用户称呼（如"张一凡"）
{{USER_INITIALS}}       - 姓名缩写（如"ZYF"），用于头像占位
{{DATE}}                - 报告生成日期
{{TARGET_ROLE}}         - 意向岗位名称
{{MATCH_SCORE}}         - 综合匹配度数值（如 78）
{{CAPABILITY_NARRATIVE}} - 能力画像叙事（200-300字，用<br>换行）
{{META_PATTERNS}}       - 元模式列表 [{name, level(1-5), evidence}]
{{METHOD_TAGS}}         - 方法论标签列表 [{name, description}]
{{MATCH_MATRIX}}        - 匹配矩阵行 [{jd_item, match_level, user_evidence, note}]
  match_level: "strong" | "medium" | "weak" | "missing"
{{STRONG_MATCH_COUNT}}  - 强匹配数量
{{MEDIUM_MATCH_COUNT}}  - 中匹配数量
{{WEAK_MATCH_COUNT}}    - 弱匹配数量
{{MISSING_COUNT}}       - 缺失数量
{{STRONG_MATCH_PCT}}    - 强匹配百分比（如 44）
{{MEDIUM_MATCH_PCT}}    - 中匹配百分比
{{WEAK_MATCH_PCT}}      - 弱匹配百分比
{{MISSING_PCT}}         - 缺失百分比
{{MATCH_SCORE_OFFSET}}  - 环形图偏移量：`364.4 * (1 - MATCH_SCORE / 100)`
{{GAP_ITEMS}}           - 差距项 [{item, current_level, target_level, action_plan}]
{{MARKET_DATA}}         - 市场数据 [{title, content}]
{{STAR_STORIES}}        - STAR叙事卡片 [{jd_requirement, situation, task, action, result, script}]
```

## HTML 模板

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>涨薪顾问 · 能力诊断报告 — {{USER_NAME}}</title>
<style>
  :root {
    --bg: #f6f3ed;
    --paper: #fffdf8;
    --card: #ffffff;
    --ink: #111827;
    --primary: #172033;
    --primary-light: #24314d;
    --muted: #6b7280;
    --soft: #ebe5da;
    --line: #ddd4c4;
    --gold: #b99352;
    --gold-deep: #8f6b2e;
    --gold-light: #f3e7cf;
    --strong: #0f766e;
    --strong-bg: #d9f0ea;
    --medium: #b7791f;
    --medium-bg: #f5e8ce;
    --weak: #b45309;
    --weak-bg: #f3dcc3;
    --missing: #7b8794;
    --missing-bg: #e7e9ec;
    --radius: 26px;
    --shadow: 0 28px 90px rgba(23, 32, 51, 0.11);
    --ease: cubic-bezier(0.32, 0.72, 0, 1);
  }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  body {
    font-family: "Aptos", "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
    background: var(--bg);
    color: var(--ink);
    line-height: 1.6;
    min-width: 1180px;
  }
  body::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 10;
    opacity: 0.36;
    background-image:
      linear-gradient(rgba(17,24,39,0.035) 1px, transparent 1px),
      linear-gradient(90deg, rgba(17,24,39,0.025) 1px, transparent 1px);
    background-size: 44px 44px;
    mask-image: linear-gradient(to bottom, rgba(0,0,0,0.75), transparent 70%);
  }

  .hero {
    min-height: 900px;
    color: var(--paper);
    padding: 72px 76px 78px;
    position: relative;
    overflow: hidden;
    background:
      linear-gradient(135deg, rgba(17, 24, 39, 0.96) 0%, rgba(23, 32, 51, 0.98) 44%, rgba(16, 35, 48, 0.96) 100%),
      repeating-linear-gradient(90deg, rgba(255,255,255,0.04) 0 1px, transparent 1px 80px);
  }
  .hero::before {
    content: '';
    position: absolute;
    inset: 44px 52px;
    border: 1px solid rgba(243, 231, 207, 0.16);
    border-radius: 42px;
    pointer-events: none;
  }
  .hero::after {
    content: '';
    position: absolute;
    right: 72px;
    bottom: 64px;
    width: 540px;
    height: 540px;
    border-radius: 50%;
    background:
      radial-gradient(circle at 42% 38%, rgba(185,147,82,0.34), transparent 0 18%, rgba(185,147,82,0.12) 19%, transparent 42%),
      conic-gradient(from 210deg, rgba(243,231,207,0.24), transparent, rgba(185,147,82,0.24), transparent);
    opacity: 0.58;
    filter: saturate(0.85);
  }
  .hero-shell {
    position: relative;
    z-index: 1;
    max-width: 1500px;
    min-height: 750px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: 1fr 420px;
    gap: 64px;
    align-items: center;
  }
  .hero-copy { max-width: 850px; }
  .avatar-panel {
    align-self: stretch;
    border: 1px solid rgba(243, 231, 207, 0.14);
    border-radius: 34px;
    padding: 18px;
    background: rgba(255, 253, 248, 0.055);
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.08);
  }
  .avatar-core {
    height: 100%;
    min-height: 560px;
    border-radius: 24px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 42px;
    background: linear-gradient(180deg, rgba(255,253,248,0.12), rgba(255,253,248,0.045));
  }
  .avatar {
    width: 178px;
    height: 178px;
    border-radius: 50%;
    display: grid;
    place-items: center;
    margin-left: auto;
    color: #1b2538;
    background:
      radial-gradient(circle at 34% 28%, #fff7e8, #d7b477 52%, #8f6b2e 100%);
    font-family: Georgia, "Times New Roman", serif;
    font-size: 52px;
    letter-spacing: 0.08em;
    box-shadow: 0 28px 80px rgba(0,0,0,0.24), inset 0 1px 0 rgba(255,255,255,0.7);
  }
  .profile-lines { display: grid; gap: 22px; }
  .profile-line {
    border-top: 1px solid rgba(243,231,207,0.14);
    padding-top: 18px;
  }
  .profile-line .label {
    color: rgba(243,231,207,0.52);
    font-size: 12px;
    letter-spacing: 0.18em;
  }
  .profile-line .value {
    margin-top: 6px;
    color: var(--paper);
    font-size: 21px;
    font-weight: 650;
  }
  .hero-badge {
    display: inline-block;
    background: rgba(243,231,207,0.08);
    border: 1px solid rgba(243,231,207,0.18);
    color: #ead8b7;
    padding: 9px 18px;
    border-radius: 999px;
    font-size: 12px;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    margin-bottom: 34px;
  }
  .hero h1 {
    font-family: Georgia, "Times New Roman", "Songti SC", serif;
    font-size: 86px;
    line-height: 1.02;
    font-weight: 600;
    margin-bottom: 28px;
    letter-spacing: 0;
  }
  .hero .gold { color: #e0bd7a; }
  .hero .subtitle {
    font-size: 24px;
    color: rgba(255,253,248,0.68);
    max-width: 760px;
  }
  .hero-meta {
    display: grid;
    grid-template-columns: repeat(3, minmax(190px, 1fr));
    gap: 14px;
    margin-top: 62px;
    max-width: 860px;
  }
  .hero-meta-item {
    min-height: 142px;
    padding: 24px 24px 22px;
    border-radius: 24px;
    border: 1px solid rgba(243,231,207,0.13);
    background: rgba(255,253,248,0.055);
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.08);
  }
  .hero-meta-item .label {
    font-size: 12px;
    color: rgba(243,231,207,0.52);
    text-transform: uppercase;
    letter-spacing: 0.18em;
  }
  .hero-meta-item .value {
    margin-top: 12px;
    font-size: 27px;
    line-height: 1.22;
    font-weight: 700;
    color: #fffaf0;
  }

  .container {
    max-width: 1540px;
    margin: 0 auto;
    padding: 74px 60px 96px;
  }

  .section {
    position: relative;
    min-height: 760px;
    background: rgba(255, 253, 248, 0.92);
    border-radius: 34px;
    padding: 62px;
    margin-bottom: 44px;
    border: 1px solid rgba(143, 107, 46, 0.16);
    box-shadow: var(--shadow);
    overflow: hidden;
  }
  .section::before {
    content: "";
    position: absolute;
    inset: 12px;
    border: 1px solid rgba(143, 107, 46, 0.12);
    border-radius: 24px;
    pointer-events: none;
  }
  .section::after {
    content: "SALARY BOOST";
    position: absolute;
    right: 58px;
    top: 48px;
    color: rgba(23,32,51,0.06);
    font-size: 13px;
    letter-spacing: 0.24em;
    font-weight: 800;
  }
  .section-title {
    position: relative;
    z-index: 1;
    font-size: 34px;
    line-height: 1.2;
    font-weight: 750;
    color: var(--primary);
    margin-bottom: 10px;
    display: flex;
    align-items: center;
    gap: 16px;
  }
  .section-title .icon {
    width: 58px; height: 58px;
    border-radius: 18px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 25px;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.65);
  }
  .section-desc {
    position: relative;
    z-index: 1;
    font-size: 18px;
    color: var(--muted);
    margin-bottom: 42px;
    max-width: 850px;
  }

  .narrative-block {
    position: relative;
    z-index: 1;
    max-width: 1180px;
    background: #f8f3e9;
    border-left: 7px solid var(--gold);
    padding: 42px 48px;
    border-radius: 0 26px 26px 0;
    font-size: 22px;
    line-height: 1.92;
    color: #253044;
  }

  .meta-patterns {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 18px;
    position: relative;
    z-index: 1;
  }
  .meta-pattern-card {
    min-height: 340px;
    background: #fffaf1;
    border-radius: 26px;
    padding: 32px;
    border: 1px solid rgba(143, 107, 46, 0.15);
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.84);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .mp-name { font-size: 26px; line-height: 1.26; font-weight: 760; color: var(--primary); margin-bottom: 26px; }
  .mp-level { display: flex; gap: 8px; margin-bottom: 28px; }
  .mp-dot { width: 16px; height: 16px; border-radius: 50%; background: #ded6c8; }
  .mp-dot.filled { background: var(--gold); }
  .mp-evidence { font-size: 17px; color: #4b5563; line-height: 1.72; }

  .tags-cloud {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 18px;
    position: relative;
    z-index: 1;
  }
  .tag-card {
    background: #fffaf1;
    border: 1px solid rgba(143, 107, 46, 0.16);
    border-radius: 28px;
    padding: 38px;
    min-height: 270px;
    display: flex;
    flex-direction: column;
    justify-content: center;
  }
  .tag-name { font-weight: 760; color: var(--primary); font-size: 25px; line-height: 1.25; margin-bottom: 18px; display: flex; align-items: center; gap: 10px; }
  .tag-name::before { content: '#'; color: var(--gold); font-weight: 500; font-family: Georgia, "Times New Roman", serif; }
  .tag-desc { font-size: 17px; color: #4b5563; line-height: 1.7; }

  .match-overview {
    display: grid;
    grid-template-columns: 300px 1fr;
    align-items: center;
    gap: 42px;
    position: relative;
    z-index: 1;
    padding: 34px;
    border-radius: 30px;
    background: #172033;
    color: var(--paper);
  }
  .score-ring { position: relative; width: 240px; height: 240px; flex-shrink: 0; margin: 0 auto; }
  .score-ring svg { transform: rotate(-90deg); width: 240px; height: 240px; }
  .score-ring .bg-circle { fill: none; stroke: rgba(255,253,248,0.15); stroke-width: 8; }
  .score-ring .fg-circle { fill: none; stroke: #e0bd7a; stroke-width: 10; stroke-linecap: round; }
  .score-ring .score-text { position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); text-align: center; }
  .score-ring .score-num { font-size: 60px; font-weight: 820; color: #fffaf0; line-height: 1; }
  .score-ring .score-label { font-size: 16px; color: rgba(255,253,248,0.56); margin-top: 8px; }
  .match-summary { display: grid; grid-template-columns: repeat(2, 1fr); gap: 18px; }
  .match-bar-group {
    padding: 22px;
    border-radius: 22px;
    background: rgba(255,253,248,0.07);
    border: 1px solid rgba(255,253,248,0.1);
  }
  .match-bar-label { display: flex; justify-content: space-between; font-size: 19px; margin-bottom: 14px; }
  .match-bar-label .count { font-weight: 600; }
  .match-bar { height: 10px; border-radius: 999px; background: rgba(255,253,248,0.14); overflow: hidden; }
  .match-bar-fill { height: 100%; border-radius: 4px; }
  .match-bar-fill.strong { background: var(--strong); }
  .match-bar-fill.medium { background: var(--medium); }
  .match-bar-fill.weak { background: var(--weak); }
  .match-bar-fill.missing { background: var(--missing); }

  .match-table {
    position: relative;
    z-index: 1;
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    font-size: 16px;
    overflow: hidden;
    border-radius: 24px;
    border: 1px solid rgba(143, 107, 46, 0.15);
    background: #fffaf1;
  }
  .match-table th { text-align: left; padding: 18px 22px; background: #eee2ce; font-weight: 760; color: #4b5563; font-size: 13px; text-transform: uppercase; letter-spacing: 0.12em; border-bottom: 1px solid rgba(143, 107, 46, 0.18); }
  .match-table td { padding: 18px 22px; border-bottom: 1px solid rgba(143, 107, 46, 0.12); vertical-align: top; }
  .match-table tbody tr:last-child td { border-bottom: none; }
  .match-badge { display: inline-block; padding: 6px 12px; border-radius: 999px; font-size: 13px; font-weight: 760; white-space: nowrap; }
  .match-badge.strong { background: var(--strong-bg); color: var(--strong); }
  .match-badge.medium { background: var(--medium-bg); color: var(--medium); }
  .match-badge.weak { background: var(--weak-bg); color: var(--weak); }
  .match-badge.missing { background: var(--missing-bg); color: var(--missing); }

  .market-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; position: relative; z-index: 1; }
  .market-card {
    background: #172033;
    color: var(--paper);
    border-radius: 30px;
    padding: 42px;
    min-height: 360px;
    border: 1px solid rgba(243, 231, 207, 0.12);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .market-card h4 { font-size: 28px; line-height: 1.2; color: #fffaf0; margin-bottom: 28px; }
  .market-card p { font-size: 21px; color: rgba(255,253,248,0.74); line-height: 1.78; }
  .market-source { font-size: 13px; color: rgba(224,189,122,0.74); margin-top: 26px; letter-spacing: 0.08em; }

  .gap-item {
    position: relative;
    z-index: 1;
    display: grid;
    grid-template-columns: 82px 1fr;
    gap: 24px;
    padding: 24px;
    margin-bottom: 18px;
    border: 1px solid rgba(143, 107, 46, 0.14);
    border-radius: 28px;
    background: #fffaf1;
    align-items: flex-start;
  }
  .gap-item:last-child { border-bottom: none; }
  .gap-priority { width: 82px; height: 82px; border-radius: 24px; background: var(--primary); color: #fffaf0; display: flex; align-items: center; justify-content: center; font-size: 34px; font-weight: 780; flex-shrink: 0; }
  .gap-content { flex: 1; }
  .gap-content h4 { font-size: 27px; margin-bottom: 8px; color: var(--primary); }
  .gap-content .gap-meta { font-size: 16px; color: var(--gold-deep); margin-bottom: 14px; font-weight: 650; }
  .gap-content .gap-action { font-size: 18px; line-height: 1.72; background: #f4ead9; padding: 20px 24px; border-radius: 18px; color: #374151; }

  .star-card {
    position: relative;
    z-index: 1;
    background: #fffaf1;
    border-radius: 30px;
    padding: 34px;
    margin-bottom: 22px;
    border: 1px solid rgba(143, 107, 46, 0.15);
  }
  .star-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; flex-wrap: wrap; gap: 8px; }
  .star-header h4 { font-size: 25px; color: var(--primary); }
  .star-jd-tag { font-size: 13px; background: var(--strong-bg); color: var(--strong); padding: 7px 14px; border-radius: 999px; font-weight: 760; }
  .star-grid { display: grid; grid-template-columns: 88px 1fr; gap: 12px 18px; font-size: 17px; margin-bottom: 20px; color: #374151; }
  .star-label { font-weight: 780; color: var(--gold-deep); font-size: 13px; text-transform: uppercase; letter-spacing: 0.12em; }
  .star-script { background: #172033; border: 1px solid rgba(243,231,207,0.12); border-radius: 20px; padding: 24px 28px; font-size: 18px; line-height: 1.78; color: rgba(255,253,248,0.84); position: relative; }
  .star-script::before { content: '💬 面试话术'; display: block; font-size: 12px; font-weight: 760; color: #e0bd7a; margin-bottom: 10px; letter-spacing: 0.14em; }

  .disclaimer { text-align: center; font-size: 14px; color: #7b8794; padding: 20px; line-height: 1.8; }

  @media print {
    body { background: #fff; }
    .hero { padding: 30px 20px; }
    .container { padding: 20px 0; }
    .section { box-shadow: none; border: 1px solid #e2e8f0; break-inside: avoid; }
  }
</style>
</head>
<body>

<div class="hero">
  <div class="hero-shell">
    <div class="hero-copy">
      <div class="hero-badge">SALARY BOOST REPORT</div>
      <h1>{{USER_NAME}} · <span class="gold">能力诊断报告</span></h1>
      <p class="subtitle">基于简历反向解压 · 能力抽象 · 岗位精准对齐</p>
      <div class="hero-meta">
        <div class="hero-meta-item">
          <div class="label">意向岗位</div>
          <div class="value">{{TARGET_ROLE}}</div>
        </div>
        <div class="hero-meta-item">
          <div class="label">综合匹配度</div>
          <div class="value">{{MATCH_SCORE}}%</div>
        </div>
        <div class="hero-meta-item">
          <div class="label">报告日期</div>
          <div class="value">{{DATE}}</div>
        </div>
      </div>
    </div>
    <div class="avatar-panel">
      <div class="avatar-core">
        <div class="avatar">{{USER_INITIALS}}</div>
        <div class="profile-lines">
          <div class="profile-line">
            <div class="label">REPORT OWNER</div>
            <div class="value">{{USER_NAME}}</div>
          </div>
          <div class="profile-line">
            <div class="label">TARGET ROLE</div>
            <div class="value">{{TARGET_ROLE}}</div>
          </div>
          <div class="profile-line">
            <div class="label">MATCH SCORE</div>
            <div class="value">{{MATCH_SCORE}}%</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>

<div class="container">

  <!-- ===== 能力画像 ===== -->
  <div class="section">
    <div class="section-title">
      <span class="icon" style="background:#dbeafe;">🧠</span>
      能力画像
    </div>
    <p class="section-desc">从你的经历中提取的底层能力结构——这些能力不绑定任何行业或岗位。</p>
    <div class="narrative-block">
      {{CAPABILITY_NARRATIVE}}
    </div>
  </div>

  <!-- ===== 元模式分析 ===== -->
  <div class="section">
    <div class="section-title">
      <span class="icon" style="background:#fef3c7;">📊</span>
      元模式分析
    </div>
    <p class="section-desc">基于工作本质的第一性原理，你的核心能力分布在以下维度。</p>
    <div class="meta-patterns">
      {{META_PATTERNS}}
      <!-- 每项格式（4列网格，数据 <= 4 项则改为 repeat(auto-fill, minmax(280px, 1fr))）：
      <div class="meta-pattern-card">
        <div>
          <div class="mp-name">建系统</div>
          <div class="mp-level">
            <span class="mp-dot filled"></span>... x5
          </div>
        </div>
        <div class="mp-evidence">证据描述</div>
      </div>
      -->
    </div>
  </div>

  <!-- ===== 方法论标签 ===== -->
  <div class="section">
    <div class="section-title">
      <span class="icon" style="background:#d1fae5;">🏷️</span>
      方法论标签
    </div>
    <p class="section-desc">你的经验可以抽象为以下专业方法论——这些标签可以直接用于简历和面试。</p>
    <div class="tags-cloud">
      {{METHOD_TAGS}}
      <!-- 每项格式（3列网格）：
      <div class="tag-card">
        <div class="tag-name">北极星指标拆解法</div>
        <div class="tag-desc">标签描述</div>
      </div>
      -->
    </div>
  </div>

  <!-- ===== 岗位匹配度 ===== -->
  <div class="section">
    <div class="section-title">
      <span class="icon" style="background:#fee2e2;">🎯</span>
      岗位匹配度：{{TARGET_ROLE}}
    </div>
    <p class="section-desc">逐条拆解目标岗位 JD，与你的能力进行精准匹配。</p>

    <!-- 概览 -->
    <div class="match-overview" style="margin-bottom:32px;">
      <div class="score-ring">
        <svg width="140" height="140" viewBox="0 0 140 140">
          <circle class="bg-circle" cx="70" cy="70" r="58"/>
          <circle class="fg-circle" cx="70" cy="70" r="58"
                  stroke-dasharray="364.4"
                  stroke-dashoffset="{{MATCH_SCORE_OFFSET}}"/>
        </svg>
        <div class="score-text">
          <div class="score-num">{{MATCH_SCORE}}%</div>
          <div class="score-label">综合匹配</div>
        </div>
      </div>
      <div class="match-summary">
        <div class="match-bar-group">
          <div class="match-bar-label"><span style="color:var(--strong);">🟢 强匹配</span><span class="count">{{STRONG_MATCH_COUNT}} 项</span></div>
          <div class="match-bar"><div class="match-bar-fill strong" style="width:{{STRONG_MATCH_PCT}}%"></div></div>
        </div>
        <div class="match-bar-group">
          <div class="match-bar-label"><span style="color:var(--medium);">🟡 中匹配</span><span class="count">{{MEDIUM_MATCH_COUNT}} 项</span></div>
          <div class="match-bar"><div class="match-bar-fill medium" style="width:{{MEDIUM_MATCH_PCT}}%"></div></div>
        </div>
        <div class="match-bar-group">
          <div class="match-bar-label"><span style="color:var(--weak);">🟠 弱匹配</span><span class="count">{{WEAK_MATCH_COUNT}} 项</span></div>
          <div class="match-bar"><div class="match-bar-fill weak" style="width:{{WEAK_MATCH_PCT}}%"></div></div>
        </div>
        <div class="match-bar-group">
          <div class="match-bar-label"><span style="color:var(--missing);">⚪ 待补充</span><span class="count">{{MISSING_COUNT}} 项</span></div>
          <div class="match-bar"><div class="match-bar-fill missing" style="width:{{MISSING_PCT}}%"></div></div>
        </div>
      </div>
    </div>

    <!-- 详细匹配表 -->
    <table class="match-table">
      <thead>
        <tr><th>JD 能力要求</th><th>匹配度</th><th>你的证据</th><th>说明</th></tr>
      </thead>
      <tbody>
        {{MATCH_MATRIX}}
        <!-- 每行格式：
        <tr>
          <td>JD要求描述</td>
          <td><span class="match-badge strong">强匹配</span></td>
          <td>用户的具体项目/经历证据</td>
          <td>简短说明</td>
        </tr>
        match_level 取值：strong / medium / weak / missing
        对应中文标签：强匹配 / 中匹配 / 弱匹配 / 待补充
        -->
      </tbody>
    </table>
  </div>

  <!-- ===== 市场数据 ===== -->
  <div class="section">
    <div class="section-title">
      <span class="icon" style="background:#e0e7ff;">📈</span>
      2026 年市场参考
    </div>
    <p class="section-desc">基于公开数据的岗位市场信息（WebSearch，2026年数据）。</p>
    <div class="market-grid">
      {{MARKET_DATA}}
      <!-- 每项格式（3列网格，不足3项时改为 repeat(auto-fill, minmax(340px, 1fr))）：
      <div class="market-card">
        <h4>薪资范围（北京/5-10年）</h4>
        <p>数据内容</p>
        <div class="market-source">来源：XXX · 2026年X月</div>
      </div>
      -->
    </div>
  </div>

  <!-- ===== 差距与行动 ===== -->
  <div class="section">
    <div class="section-title">
      <span class="icon" style="background:#fce7f3;">🚀</span>
      差距分析与行动计划
    </div>
    <p class="section-desc">每个差距都配有具体可执行的突破建议。按优先级排序。</p>
    {{GAP_ITEMS}}
    <!-- 每项格式（按优先级编号 1, 2, 3...）：
    <div class="gap-item">
      <div class="gap-priority">1</div>
      <div class="gap-content">
        <h4>差距项名称</h4>
        <div class="gap-meta">当前：无相关经验 · 目标：能独立负责</div>
        <div class="gap-action">行动建议...</div>
      </div>
    </div>
    -->
  </div>

  <!-- ===== 面试叙事 ===== -->
  <div class="section">
    <div class="section-title">
      <span class="icon" style="background:#d1fae5;">💬</span>
      面试叙事框架
    </div>
    <p class="section-desc">基于你的强匹配项构建的 STAR 故事线——面试时可以直接用。</p>
    {{STAR_STORIES}}
    <!-- 每项格式：
    <div class="star-card">
      <div class="star-header">
        <h4>故事主题</h4>
        <span class="star-jd-tag">对应JD：XX能力要求</span>
      </div>
      <div class="star-grid">
        <span class="star-label">S 情境</span><span>描述</span>
        <span class="star-label">T 任务</span><span>描述</span>
        <span class="star-label">A 行动</span><span>描述</span>
        <span class="star-label">R 结果</span><span>描述</span>
      </div>
      <div class="star-script">30秒面试话术...</div>
    </div>
    -->
  </div>

  <!-- ===== Footer Quote ===== -->
  <div class="section" style="min-height:auto;text-align:center;background:linear-gradient(135deg,#172033 0%,#1a2744 100%);border-color:rgba(243,231,207,0.12);">
    <div style="position:relative;z-index:1;max-width:900px;margin:0 auto;padding:60px 20px;">
      <p style="font-size:48px;line-height:1.4;color:#fffaf0;font-family:Georgia,'Times New Roman','Songti SC',serif;font-weight:500;">
        &ldquo;不管这个世界曾给你怎样的回应，<br>答案永远掌握在我们自己手中，加油。&rdquo;
      </p>
      <div style="margin-top:32px;font-size:15px;color:rgba(224,189,122,0.6);letter-spacing:0.12em;">SALARY BOOST &middot; 涨薪顾问</div>
    </div>
  </div>

  <!-- ===== Disclaimer ===== -->
  <div class="disclaimer">
    <p>本报告由 AI 涨薪顾问自动生成 · 基于你提供的简历和目标岗位信息</p>
    <p>数据来源为公开信息搜索（2026年）· 仅供参考，不构成职业建议</p>
    <p>Generated by Salary Boost Skill · {{DATE}}</p>
  </div>

</div>

</body>
</html>
```

## 生成说明

AI 在生成报告时需要：

1. 用实际数据替换所有 `{{VARIABLE}}` 占位符
2. 计算 `{{USER_INITIALS}}`：取用户姓名拼音首字母或中文名姓氏首字母大写
3. 计算匹配度百分比和进度条宽度：`(count / total_items) * 100`
4. 计算环形图的 `stroke-dashoffset`：`364.4 * (1 - {{MATCH_SCORE}} / 100)`
5. 为每个匹配级别计算百分比宽度：`(count / total_items) * 100`
6. 按优先级排序差距项（最重要的=1）
7. 确保所有 HTML 正确闭合
8. 数据不到 4 项时，`meta-patterns` 网格改为 `repeat(auto-fill, minmax(280px, 1fr))`
9. 数据不到 3 项时，`market-grid` 网格改为 `repeat(auto-fill, minmax(340px, 1fr))`

**不要使用任何外部 CSS 框架或 JS 库。保持完全自包含。**
