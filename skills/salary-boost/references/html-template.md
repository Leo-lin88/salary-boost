# HTML 报告模板

## 设计规范

- 配色：深蓝 (#0f172a) 主色 + 金色 (#b8860b) 强调 + 白色卡片
- 字体：系统默认字体栈，优先使用系统原生中文字体
- 自包含：所有 CSS/JS 内联，零外部依赖
- 响应式：移动端 + 桌面端 + 打印优化
- 使用 Chart.js CDN 绘制雷达图（如果合适），否则用纯 CSS 实现可视化

## 模板变量说明

以下是 AI 在生成报告时需要替换的变量：

```
{{USER_NAME}}           - 用户称呼
{{DATE}}                - 报告生成日期
{{TARGET_ROLE}}         - 意向岗位名称
{{CAPABILITY_NARRATIVE}} - 能力画像叙事（200-300字）
{{META_PATTERNS}}       - 元模式列表 [{name, level(1-5), evidence}]
{{METHOD_TAGS}}         - 方法论标签列表 [{name, description}]
{{MATCH_MATRIX}}        - 匹配矩阵 [{jd_item, match_level, user_evidence, note}]
{{MATCH_SCORE}}         - 综合匹配度百分比
{{GAP_ITEMS}}           - 差距项 [{item, current_level, target_level, action_plan}]
{{MARKET_DATA}}         - 市场数据 [{title, content}]
{{STAR_STORIES}}        - STAR叙事卡片 [{jd_requirement, situation, task, action, result, script}]
{{STRONG_MATCH_COUNT}}  - 强匹配数量
{{MEDIUM_MATCH_COUNT}}  - 中匹配数量
{{WEAK_MATCH_COUNT}}    - 弱匹配数量
{{MISSING_COUNT}}       - 缺失数量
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
    --bg: #f1f5f9;
    --card: #ffffff;
    --primary: #0f172a;
    --primary-light: #1e293b;
    --gold: #b8860b;
    --gold-light: #fef3c7;
    --text: #1e293b;
    --text-secondary: #64748b;
    --border: #e2e8f0;
    --strong: #059669;
    --strong-bg: #d1fae5;
    --medium: #d97706;
    --medium-bg: #fef3c7;
    --weak: #dc2626;
    --weak-bg: #fee2e2;
    --missing: #94a3b8;
    --missing-bg: #f1f5f9;
    --radius: 12px;
  }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.6;
  }

  /* ===== Hero ===== */
  .hero {
    background: linear-gradient(135deg, var(--primary) 0%, #1a1a3e 50%, #1a2744 100%);
    color: #fff;
    padding: 60px 40px 50px;
    text-align: center;
    position: relative;
    overflow: hidden;
  }
  .hero::before {
    content: '';
    position: absolute;
    top: -100px; right: -100px;
    width: 400px; height: 400px;
    background: radial-gradient(circle, rgba(184,134,11,0.15) 0%, transparent 70%);
    border-radius: 50%;
  }
  .hero::after {
    content: '';
    position: absolute;
    bottom: -80px; left: -80px;
    width: 300px; height: 300px;
    background: radial-gradient(circle, rgba(184,134,11,0.1) 0%, transparent 70%);
    border-radius: 50%;
  }
  .hero-badge {
    display: inline-block;
    background: rgba(184,134,11,0.2);
    border: 1px solid rgba(184,134,11,0.4);
    color: var(--gold-light);
    padding: 6px 20px;
    border-radius: 20px;
    font-size: 13px;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 24px;
    position: relative;
    z-index: 1;
  }
  .hero h1 {
    font-size: clamp(24px, 5vw, 40px);
    font-weight: 700;
    margin-bottom: 12px;
    position: relative;
    z-index: 1;
  }
  .hero .gold { color: #f0c040; }
  .hero .subtitle {
    font-size: 16px;
    color: #94a3b8;
    position: relative;
    z-index: 1;
  }
  .hero-meta {
    display: flex;
    justify-content: center;
    gap: 40px;
    margin-top: 28px;
    position: relative;
    z-index: 1;
  }
  .hero-meta-item {
    text-align: center;
  }
  .hero-meta-item .label {
    font-size: 12px;
    color: #64748b;
    text-transform: uppercase;
    letter-spacing: 1px;
  }
  .hero-meta-item .value {
    font-size: 18px;
    font-weight: 600;
    color: #e2e8f0;
  }

  /* ===== Container ===== */
  .container {
    max-width: 900px;
    margin: 0 auto;
    padding: 32px 20px 60px;
  }

  /* ===== Section ===== */
  .section {
    background: var(--card);
    border-radius: var(--radius);
    padding: 36px 32px;
    margin-bottom: 24px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06), 0 1px 2px rgba(0,0,0,0.04);
  }
  .section-title {
    font-size: 20px;
    font-weight: 700;
    color: var(--primary);
    margin-bottom: 8px;
    display: flex;
    align-items: center;
    gap: 10px;
  }
  .section-title .icon {
    width: 36px; height: 36px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
  }
  .section-desc {
    font-size: 14px;
    color: var(--text-secondary);
    margin-bottom: 24px;
  }

  /* ===== Capability Narrative ===== */
  .narrative-block {
    background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
    border-left: 4px solid var(--gold);
    padding: 24px 28px;
    border-radius: 0 var(--radius) var(--radius) 0;
    font-size: 15px;
    line-height: 1.8;
  }

  /* ===== Meta Pattern Radar ===== */
  .meta-patterns {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 16px;
  }
  .meta-pattern-card {
    background: #f8fafc;
    border-radius: var(--radius);
    padding: 24px;
    border: 1px solid var(--border);
    transition: transform 0.2s, box-shadow 0.2s;
  }
  .meta-pattern-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
  }
  .mp-name {
    font-size: 16px;
    font-weight: 700;
    color: var(--primary);
    margin-bottom: 8px;
  }
  .mp-level {
    display: flex;
    gap: 4px;
    margin-bottom: 12px;
  }
  .mp-dot { width: 10px; height: 10px; border-radius: 50%; background: var(--border); }
  .mp-dot.filled { background: var(--gold); }
  .mp-evidence {
    font-size: 13px;
    color: var(--text-secondary);
    line-height: 1.5;
  }

  /* ===== Method Tags ===== */
  .tags-cloud {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
  }
  .tag-card {
    background: #fff;
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 16px 20px;
    flex: 1 1 280px;
    max-width: 420px;
  }
  .tag-name {
    font-weight: 700;
    color: var(--primary);
    font-size: 15px;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .tag-name::before {
    content: '#';
    color: var(--gold);
    font-weight: 400;
  }
  .tag-desc {
    font-size: 13px;
    color: var(--text-secondary);
    line-height: 1.5;
  }

  /* ===== Match Score Ring ===== */
  .match-overview {
    display: flex;
    align-items: center;
    gap: 32px;
    flex-wrap: wrap;
  }
  .score-ring {
    position: relative;
    width: 140px; height: 140px;
    flex-shrink: 0;
  }
  .score-ring svg { transform: rotate(-90deg); }
  .score-ring .bg-circle {
    fill: none;
    stroke: var(--border);
    stroke-width: 10;
  }
  .score-ring .fg-circle {
    fill: none;
    stroke: var(--gold);
    stroke-width: 10;
    stroke-linecap: round;
    transition: stroke-dashoffset 1s ease;
  }
  .score-ring .score-text {
    position: absolute;
    top: 50%; left: 50%;
    transform: translate(-50%, -50%);
    text-align: center;
  }
  .score-ring .score-num {
    font-size: 32px;
    font-weight: 800;
    color: var(--primary);
    line-height: 1;
  }
  .score-ring .score-label {
    font-size: 12px;
    color: var(--text-secondary);
  }
  .match-summary {
    flex: 1;
    min-width: 200px;
  }
  .match-bar-group { margin-bottom: 12px; }
  .match-bar-label {
    display: flex;
    justify-content: space-between;
    font-size: 13px;
    margin-bottom: 4px;
  }
  .match-bar-label .count { font-weight: 600; }
  .match-bar {
    height: 8px;
    border-radius: 4px;
    background: var(--border);
    overflow: hidden;
  }
  .match-bar-fill {
    height: 100%;
    border-radius: 4px;
    transition: width 1s ease;
  }
  .match-bar-fill.strong { background: var(--strong); }
  .match-bar-fill.medium { background: var(--medium); }
  .match-bar-fill.weak { background: var(--weak); }
  .match-bar-fill.missing { background: var(--missing); }

  /* ===== Match Table ===== */
  .match-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 14px;
  }
  .match-table th {
    text-align: left;
    padding: 12px 16px;
    background: #f8fafc;
    font-weight: 600;
    color: var(--text-secondary);
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    border-bottom: 2px solid var(--border);
  }
  .match-table td {
    padding: 14px 16px;
    border-bottom: 1px solid var(--border);
    vertical-align: top;
  }
  .match-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 12px;
    font-size: 12px;
    font-weight: 600;
  }
  .match-badge.strong { background: var(--strong-bg); color: var(--strong); }
  .match-badge.medium { background: var(--medium-bg); color: var(--medium); }
  .match-badge.weak { background: var(--weak-bg); color: var(--weak); }
  .match-badge.missing { background: var(--missing-bg); color: var(--missing); }

  /* ===== Market Data ===== */
  .market-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 16px;
  }
  .market-card {
    background: #f8fafc;
    border-radius: var(--radius);
    padding: 20px;
    border: 1px solid var(--border);
  }
  .market-card h4 {
    font-size: 14px;
    color: var(--primary);
    margin-bottom: 8px;
  }
  .market-card p {
    font-size: 13px;
    color: var(--text-secondary);
    line-height: 1.6;
  }
  .market-source {
    font-size: 11px;
    color: #94a3b8;
    margin-top: 8px;
  }

  /* ===== Gap & Action ===== */
  .gap-item {
    display: flex;
    gap: 16px;
    padding: 20px 0;
    border-bottom: 1px solid var(--border);
    align-items: flex-start;
  }
  .gap-item:last-child { border-bottom: none; }
  .gap-priority {
    width: 32px; height: 32px;
    border-radius: 8px;
    background: var(--primary);
    color: #fff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    font-weight: 700;
    flex-shrink: 0;
  }
  .gap-content { flex: 1; }
  .gap-content h4 { font-size: 15px; margin-bottom: 4px; }
  .gap-content .gap-meta {
    font-size: 12px;
    color: var(--text-secondary);
    margin-bottom: 8px;
  }
  .gap-content .gap-action {
    font-size: 14px;
    line-height: 1.6;
    background: #f8fafc;
    padding: 12px 16px;
    border-radius: 8px;
  }

  /* ===== STAR Stories ===== */
  .star-card {
    background: #f8fafc;
    border-radius: var(--radius);
    padding: 24px;
    margin-bottom: 16px;
    border: 1px solid var(--border);
  }
  .star-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16px;
    flex-wrap: wrap;
    gap: 8px;
  }
  .star-header h4 {
    font-size: 15px;
    color: var(--primary);
  }
  .star-jd-tag {
    font-size: 11px;
    background: var(--strong-bg);
    color: var(--strong);
    padding: 4px 10px;
    border-radius: 12px;
    font-weight: 600;
  }
  .star-grid {
    display: grid;
    grid-template-columns: 60px 1fr;
    gap: 12px 16px;
    font-size: 14px;
    margin-bottom: 16px;
  }
  .star-label {
    font-weight: 700;
    color: var(--gold);
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
  }
  .star-script {
    background: #fff;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 16px 20px;
    font-size: 14px;
    line-height: 1.7;
    color: var(--text);
    position: relative;
  }
  .star-script::before {
    content: '💬 面试话术';
    display: block;
    font-size: 11px;
    font-weight: 600;
    color: var(--text-secondary);
    margin-bottom: 8px;
    letter-spacing: 1px;
  }

  /* ===== Disclaimer ===== */
  .disclaimer {
    text-align: center;
    font-size: 12px;
    color: #94a3b8;
    padding: 20px;
    line-height: 1.6;
  }

  /* ===== Print ===== */
  @media print {
    body { background: #fff; }
    .hero { padding: 30px 20px; }
    .container { padding: 20px 0; }
    .section { box-shadow: none; border: 1px solid #e2e8f0; break-inside: avoid; }
  }

  /* ===== Mobile ===== */
  @media (max-width: 640px) {
    .hero { padding: 40px 20px 30px; }
    .hero-meta { gap: 20px; }
    .section { padding: 24px 20px; }
    .match-overview { flex-direction: column; align-items: center; text-align: center; }
    .star-grid { grid-template-columns: 1fr; gap: 4px; }
    .star-label { margin-top: 8px; }
  }
</style>
</head>
<body>

<!-- ===== HERO ===== -->
<div class="hero">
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
      <!-- 每项格式：
      <div class="meta-pattern-card">
        <div class="mp-name">建系统</div>
        <div class="mp-level">
          <span class="mp-dot filled"></span>... x5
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
      <!-- 每项格式：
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
    <p class="section-desc">逐条拆解目标岗位JD，与你的能力进行精准匹配。</p>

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
      <!-- 每项格式：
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
    <!-- 每项格式：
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
    <p class="section-desc">基于你的强匹配项构建的STAR故事线——面试时可以直接用。</p>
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
2. 计算匹配度百分比和进度条宽度
3. 计算环形图的 `stroke-dashoffset`：`364.4 * (1 - {{MATCH_SCORE}} / 100)`
4. 为每个匹配级别计算百分比宽度：`(count / total_items) * 100`
5. 按优先级排序差距项（最重要的=1）
6. 确保所有 HTML 正确闭合

**不要使用任何外部 CSS 框架或 JS 库。保持完全自包含。**
