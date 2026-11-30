"""《俱舍论颂》图卡公共库：样式和版式。各讲的 scripts/make_cards.py 只放数据，调用 build()。

范式只有两种卡：
- verse：颂文页。全文四句 + 这一颂在科判里的位置。
- expl ：解释页。标题是颂句，一句白话（只是颂句原文的白话翻译，不加讲解、说明；同一句拆成多页时只放第一页），若干条解释（行 / 表 / 引文），底部注出处。
另有 cover（封面，字段 pre、sub）、end（结尾，字段 title、rows）。
"""

CFG = {"series": "", "foot": ""}

SRC_ALL = "依：《俱舍论》卷一 ·《俱舍论颂疏》卷一 · 智敏上师《俱舍论颂疏讲记》界品"
SRC_LS = "依：《俱舍论》卷一 ·《俱舍论颂疏》卷一"


def rows(items):
    """解释行：[(标签, 内容, 是否朱红)]"""
    out = []
    for it in items:
        lab, body = it[0], it[1]
        r = " r" if len(it) > 2 and it[2] else ""
        out.append(f'<div class="pl{r}">{lab}</div><div class="pb">{body}</div>')
    return f'<div class="pts">{"".join(out)}</div>'


CSS = r"""
  @font-face { font-family: "PreviewSerif"; font-weight: 400; src: local("Songti SC"), url("file:///root/.fonts/nss-400.woff2"); }
  @font-face { font-family: "PreviewSerif"; font-weight: 700; src: local("Songti SC Bold"), url("file:///root/.fonts/nss-700.woff2"); }
  @font-face { font-family: "PreviewSerif"; font-weight: 900; src: local("Songti SC Black"), url("file:///root/.fonts/nss-900.woff2"); }
  :root {
    --paper: #f2e8d2; --paper-deep: #e6d7b8; --ink: #2a241e; --ink-soft: #5e5448; --ink-faint: #9a8d7a;
    --cinnabar: #a8352a; --cinnabar-soft: #c9685a; --line: rgba(42, 36, 30, 0.22);
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { background: #8a8072; font-family: "Songti SC", "STSong", "PreviewSerif", serif; color: var(--ink); -webkit-font-smoothing: antialiased; }
  body.review { padding: 40px 0; }
  body.review .card { margin: 0 auto 40px; box-shadow: 0 8px 30px rgba(0,0,0,.35); }
  body.single { background: var(--paper); }
  body.single .card:not(.on) { display: none !important; }
  body.single .card.on { display: block; }
  .card {
    position: relative; width: 1920px; height: 1080px; overflow: hidden; padding: 112px 120px 110px;
    background-color: var(--paper);
    background-image:
      radial-gradient(ellipse at 50% 40%, rgba(255,250,238,.55) 0%, rgba(255,250,238,0) 60%),
      radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 60%, rgba(120,90,50,.16) 100%),
      url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .35  0 0 0 0 .27  0 0 0 0 .17  0 0 0 .10 0'/></filter><rect width='400' height='400' filter='url(%23n)'/></svg>"),
      url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='900' height='900'><filter id='f'><feTurbulence type='fractalNoise' baseFrequency='.012 .04' numOctaves='2' seed='7'/><feColorMatrix values='0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .22  0 0 0 .07 0'/></filter><rect width='900' height='900' filter='url(%23f)'/></svg>");
  }
  .head { position: absolute; top: 48px; left: 120px; right: 120px; display: flex; justify-content: space-between; align-items: center; font-size: 24px; letter-spacing: 4px; color: var(--ink-faint); }
  .head .series::before { content: ""; display: inline-block; width: 12px; height: 12px; background: var(--cinnabar); margin-right: 14px; vertical-align: 2px; }
  .foot { position: absolute; bottom: 44px; left: 120px; right: 120px; display: flex; justify-content: space-between; align-items: flex-end; font-size: 22px; letter-spacing: 3px; color: var(--ink-faint); }
  .seal { display: inline-flex; align-items: center; justify-content: center; width: 66px; height: 66px; border-radius: 6px; background: var(--cinnabar); color: #f6e9d6; font-size: 20px; line-height: 1.05; font-weight: 700; writing-mode: vertical-rl; letter-spacing: 1px; box-shadow: inset 0 0 0 3px var(--cinnabar), inset 0 0 0 5px rgba(246,233,214,.8); transform: rotate(-2deg); }
  .foot .sign { display: flex; align-items: center; gap: 18px; }
  .foot .url { text-align: right; line-height: 1.45; }
  .foot .src { letter-spacing: 1px; max-width: 1300px; }
  .bg-char { position: absolute; right: 40px; top: 60px; font-size: 760px; color: rgba(42,36,30,.045); font-weight: 900; line-height: 1; }
  b { font-weight: 700; }

  /* 解释页顶部：科判 + 四句定位条 */
  .toprow { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 10px; }
  .kicker { font-size: 28px; letter-spacing: 6px; color: var(--cinnabar); }
  .vstrip { font-size: 24px; letter-spacing: 2px; color: var(--ink-faint); }
  .vstrip span { margin-left: 18px; }
  .vstrip span.on { color: var(--cinnabar); font-weight: 700; border-bottom: 3px solid var(--cinnabar); }
  h1.title { font-size: 68px; font-weight: 900; letter-spacing: 6px; line-height: 1.2; }
  h1.title .sub { font-size: 44px; font-weight: 700; letter-spacing: 4px; color: var(--cinnabar); margin-left: 6px; }
  h1.title .sub i { font-style: normal; color: var(--ink-faint); margin-right: 18px; }
  .rule { width: 120px; height: 4px; background: var(--cinnabar); margin: 16px 0 20px; }
  .plain { font-size: 34px; line-height: 1.55; font-weight: 700; padding: 10px 0 10px 26px; border-left: 8px solid var(--cinnabar); background: rgba(168,53,42,.07); margin-bottom: 22px; }
  .plain small { font-size: 24px; color: var(--cinnabar); letter-spacing: 4px; margin-right: 16px; font-weight: 700; }

  /* 解释行 */
  .pts { display: grid; grid-template-columns: 260px 1fr; gap: 10px 0; }
  .pts .pl { display: flex; align-items: center; padding: 12px 20px; font-size: 33px; font-weight: 900; letter-spacing: 2px; border-left: 8px solid var(--ink); background: rgba(255,250,238,.55); }
  .pts .pl.r { border-left-color: var(--cinnabar); color: var(--cinnabar); background: rgba(168,53,42,.07); }
  .pts .pb { display: block; padding: 12px 24px; font-size: 31px; line-height: 1.5; background: rgba(255,250,238,.45); }

  .q { margin-top: 20px; font-size: 32px; line-height: 1.6; letter-spacing: .5px; border-left: 6px solid var(--cinnabar); padding: 4px 0 4px 24px; }
  .q small { display: block; font-size: 25px; color: var(--ink-soft); line-height: 1.5; }
  .concl { margin-top: 18px; font-size: 30px; line-height: 1.55; font-weight: 700; border-left: 8px solid var(--ink); background: rgba(42,36,30,.05); padding: 12px 26px; }
  .concl.sm { font-size: 28px; font-weight: 400; color: var(--ink-soft); }
  .concl.sm b { color: var(--ink); }

  /* 两栏 */
  .two { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; margin-top: 6px; }
  .two .col { padding: 18px 28px 18px; background: rgba(255,250,238,.45); border-top: 6px solid var(--ink); }
  .two .col.r { border-top-color: var(--cinnabar); background: rgba(168,53,42,.05); }
  .two .col h3 { font-size: 44px; font-weight: 900; letter-spacing: 5px; }
  .two .col.r h3 { color: var(--cinnabar); }
  .two .col p { font-size: 30px; line-height: 1.55; margin-top: 8px; }
  .two .col .tag { font-size: 25px; color: var(--cinnabar); letter-spacing: 3px; margin-top: 6px; font-weight: 700; }
  .two .col .it { font-size: 30px; margin-top: 10px; padding: 6px 14px; border-left: 5px solid var(--ink); background: rgba(255,250,238,.55); }
  .two .col.r .it { border-left-color: var(--cinnabar); }
  .two .col .it b { margin-right: 16px; font-weight: 900; }
  .two.sm { margin-top: 18px; }
  .two.sm .col { padding: 12px 24px; }
  .two.sm .col h3 { font-size: 30px; letter-spacing: 3px; }
  .two.sm .col p { font-size: 27px; }

  /* 表格 */
  .tb3, .tb4, .tb2 { display: grid; gap: 6px; }
  .tb3 { grid-template-columns: 260px 1fr 330px; }
  .tb4 { grid-template-columns: 260px repeat(4, 1fr); }
  .tb2 { grid-template-columns: 200px 1fr 1fr; margin-bottom: 16px; }
  .tb3 div, .tb4 div, .tb2 div { font-size: 30px; line-height: 1.5; padding: 12px 18px; background: rgba(255,250,238,.5); }
  .tb4 div, .tb2 div { text-align: center; }
  .tb3 .h, .tb4 .h, .tb2 .h { background: transparent; font-weight: 900; font-size: 27px; letter-spacing: 4px; border-bottom: 4px solid var(--ink); text-align: left; }
  .tb4 .h, .tb2 .h { text-align: center; font-size: 34px; }
  .tb3 .h.r { color: var(--cinnabar); border-bottom-color: var(--cinnabar); }
  .tb3 .l, .tb4 .l, .tb2 .l { font-weight: 900; font-size: 29px; letter-spacing: 2px; border-left: 8px solid var(--ink); text-align: left; display: flex; flex-direction: column; justify-content: center; }
  .tb2 .l.r { border-left-color: var(--cinnabar); color: var(--cinnabar); }
  .tb3 .l small { font-size: 22px; font-weight: 400; color: var(--ink-soft); letter-spacing: 1px; }
  .tb3 .k, .tb4 .k, .tb2 .k { background: rgba(168,53,42,.09); color: var(--cinnabar); font-weight: 700; }
  .tb3 .k { display: block; text-align: center; padding-top: 18px; }
  .tb2 .e { color: var(--ink-faint); background: transparent; border: 1px dashed var(--line); }

  /* 五蕴配表 */
  .sk { display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; margin-top: 16px; }
  .sk div { text-align: center; font-size: 29px; line-height: 1.4; padding: 10px 6px; background: rgba(255,250,238,.5); }
  .sk .h { background: transparent; font-size: 30px; font-weight: 900; letter-spacing: 4px; border-bottom: 4px solid var(--cinnabar); color: var(--cinnabar); }

  /* 生死泥 */
  .mud { display: flex; align-items: center; gap: 18px; margin-bottom: 20px; }
  .mud .m { flex: 1; text-align: center; padding: 12px 0; border: 3px solid var(--ink); background: rgba(255,250,238,.55); }
  .mud .m b { font-size: 38px; font-weight: 900; letter-spacing: 4px; }
  .mud .m small { display: block; font-size: 23px; color: var(--ink-soft); letter-spacing: 2px; }
  .mud .m.w { border-color: #3d6f8a; } .mud .m.w b { color: #2e5a72; }
  .mud .m.r { border-color: var(--cinnabar); background: var(--cinnabar); }
  .mud .m.r b, .mud .m.r small { color: #f6e9d6; }
  .mud i { font-style: normal; font-size: 44px; color: var(--ink-soft); }

  /* 链条 */
  .chain2 { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 0; margin-bottom: 18px; }
  .chain2 b { font-size: 30px; font-weight: 900; padding: 8px 18px; border: 2px solid var(--ink); background: rgba(255,250,238,.6); letter-spacing: 2px; }
  .chain2 b.r { border-color: var(--cinnabar); background: var(--cinnabar); color: #f6e9d6; }
  .chain2 i { font-style: normal; font-size: 26px; color: var(--ink-soft); padding: 0 12px; }

  /* 问题 / 名目 标签条 */
  .next { display: flex; align-items: center; flex-wrap: wrap; gap: 12px; margin-top: 22px; }
  .next span { font-size: 26px; color: var(--ink-soft); letter-spacing: 2px; }
  .next i { font-style: normal; font-size: 28px; font-weight: 700; padding: 6px 18px; border: 2px solid var(--cinnabar); color: var(--cinnabar); background: rgba(255,250,238,.55); }
  .next.big { margin: 0 0 6px; }
  .next.big i { font-size: 40px; font-weight: 900; padding: 8px 30px; letter-spacing: 4px; color: var(--ink); border-color: var(--ink); }
  .next.big i.r { background: var(--cinnabar); color: #f6e9d6; border-color: var(--cinnabar); }
  .next.big span { margin-left: 10px; }

  /* 颂文页 */
  .vname { font-size: 34px; font-weight: 900; letter-spacing: 10px; color: var(--ink-soft); margin-top: 6px; }
  .verse { margin: 0 0 56px; display: grid; grid-template-columns: 1fr 1fr; gap: 26px 80px; justify-content: center; width: fit-content; }
  .verse span { font-size: 86px; font-weight: 900; letter-spacing: 12px; line-height: 1.15; white-space: nowrap; }
  .verse span:nth-child(2n)::after { content: "。"; color: var(--ink-faint); }
  .verse span:nth-child(2n+1)::after { content: "，"; color: var(--ink-faint); }
  .verse.five span { font-size: 100px; letter-spacing: 22px; }
  .struct { display: flex; gap: 28px; }
  .struct .s { flex: 1; padding: 16px 28px; border-top: 6px solid var(--ink); background: rgba(255,250,238,.45); }
  .struct .s:last-child { border-top-color: var(--cinnabar); }
  .struct .s .a { font-size: 25px; color: var(--ink-soft); letter-spacing: 3px; }
  .struct .s b { display: block; font-size: 40px; font-weight: 900; letter-spacing: 6px; margin: 4px 0 2px; }
  .struct .s:last-child b { color: var(--cinnabar); }
  .struct .s span { font-size: 26px; color: var(--ink-soft); }
  .vbody { position: absolute; left: 120px; right: 120px; top: 150px; bottom: 140px; display: flex; flex-direction: column; justify-content: center; }
  .vnote { margin-top: 22px; font-size: 25px; color: var(--ink-soft); line-height: 1.55; }

  /* 封面 */
  .cover { height: 100%; display: grid; grid-template-columns: 1fr 820px; column-gap: 80px; align-content: center; align-items: center; }
  .cover .pre { font-size: 34px; font-weight: 700; letter-spacing: 10px; color: var(--cinnabar); margin-bottom: 14px; }
  .cover .big { font-size: 150px; font-weight: 900; letter-spacing: 14px; line-height: 1.1; }
  .cover .sub { margin-top: 30px; font-size: 40px; letter-spacing: 6px; color: var(--ink-soft); line-height: 1.6; }
  .mat { display: flex; flex-direction: column; gap: 16px; }
  .mat .m { padding: 16px 26px; background: rgba(255,250,238,.45); border-left: 8px solid var(--ink); }
  .mat .m.r { border-left-color: var(--cinnabar); }
  .mat .m b { font-size: 34px; font-weight: 900; letter-spacing: 3px; }
  .mat .m small { font-size: 24px; color: var(--cinnabar); letter-spacing: 3px; margin-left: 14px; }
  .mat .m p { font-size: 24px; color: var(--ink-soft); margin-top: 4px; line-height: 1.5; }

  /* 结尾 */
  .sum { display: grid; grid-template-columns: 300px 1fr; gap: 10px 0; }
  .sum .k { display: flex; align-items: center; padding: 16px 22px; font-size: 36px; font-weight: 900; letter-spacing: 4px; border-left: 8px solid var(--ink); background: rgba(255,250,238,.55); }
  .sum .k.r { border-left-color: var(--cinnabar); color: var(--cinnabar); }
  .sum .v { display: flex; align-items: center; padding: 16px 26px; font-size: 32px; line-height: 1.5; background: rgba(255,250,238,.45); }
"""


def title_html(t):
    """「颂句 · 子标题」：子标题小一号、朱红，和颂句区分开。"""
    if " · " not in t:
        return t
    main, sub = t.split(" · ", 1)
    return f'{main}<span class="sub"><i>·</i>{sub}</span>'


def foot(src=None):
    left = f'<span class="src">{src}</span>' if src else f"<span>{CFG['foot']}</span>"
    return (f'<div class="foot">{left}<span class="sign"><span class="url">sutratoday.com<br>'
            f'愚千一 · yuqianyi.com</span><span class="seal">愚千一</span></span></div>')


def head():
    return f'<div class="head"><span class="series">{CFG['series']}</span><span class="pg"></span></div>'


def render(c):
    k = c["kind"]
    if k == "cover":
        return f"""<section class="card">
  {head()}
  <div class="bg-char">{c.get("bg", "舍")}</div>
  <div class="cover">
    <div>
      <div class="pre">{c["pre"]}</div>
      <div class="big">俱舍论颂</div>
      <div class="sub">{c["sub"]}<br>一颂一颂读，一句一句讲</div>
    </div>
    <div class="mat">
      <div class="m"><b>《阿毗达磨俱舍论》</b><small>论</small><p>世亲菩萨造，唐玄奘译，三十卷</p></div>
      <div class="m"><b>《俱舍论颂疏》</b><small>疏</small><p>唐 圆晖法师述，逐颂解释颂文</p></div>
      <div class="m r"><b>《俱舍论颂疏讲记》</b><small>讲记</small><p>智敏上师讲述</p></div>
    </div>
  </div>
  {foot("经论引文均可在 CBETA 检索")}
</section>"""
    if k == "end":
        sm = "".join(f'<div class="k{' r' if r else ''}">{a}</div><div class="v">{b}</div>' for a, b, r in c["rows"])
        return f"""<section class="card">
  {head()}
  <div class="toprow"><div class="kicker">本讲回顾</div></div>
  <h1 class="title">{title_html(c["title"])}</h1>
  <div class="rule"></div>
  <div class="sum">{sm}</div>
  <div class="concl" style="margin-top:34px">愿以此功德，普及于一切；我等与众生，皆共成佛道。</div>
  {foot()}
</section>"""
    if k == "verse":
        five = " five" if len(c["lines"][0]) == 5 else ""
        spans = "".join(f"<span>{l}</span>" for l in c["lines"])
        st = "".join(f'<div class="s"><div class="a">{a}</div><b>{b}</b><span>{s}</span></div>'
                     for a, b, s in c["struct"])
        name = f'<div class="vname">{c["name"]}</div>' if c.get("name") else ""
        return f"""<section class="card">
  {head()}
  <div class="bg-char">{c.get("bg", "颂")}</div>
  <div class="toprow"><div class="kicker">{c["kicker"]}</div></div>
  {name}
  <div class="vbody">
    <div class="verse{five}">{spans}</div>
    <div class="struct">{st}</div>
    <div class="vnote">{c["note"]}</div>
  </div>
  {foot()}
</section>"""
    # expl
    strip = "".join(f'<span class="{"on" if i in c["hl"] else ""}">{l}</span>' for i, l in enumerate(c["lines"]))
    # 白话只给颂句：同一句拆成多页时只在第一页放，续页和解释论文名词的页不放
    plain = f'<div class="plain"><small>白话</small>{c["plain"]}</div>' if c.get("plain") else ""
    return f"""<section class="card">
  {head()}
  <div class="toprow"><div class="kicker">{c["kicker"]}</div><div class="vstrip">{strip}</div></div>
  <h1 class="title">{title_html(c["title"])}</h1>
  <div class="rule"></div>
  {plain}
  {c["body"]}
  {foot(c.get("src"))}
</section>"""


def build(cfg, cards, root):
    CFG.update(cfg)
    body = "\n\n".join(f"<!-- ===== {i + 1} ===== -->\n" + render(c) for i, c in enumerate(cards))
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>{CFG["series"]} · 图卡</title>
<style>{CSS}</style>
</head>
<body class="review">

{body}

<script>
  var cards = document.querySelectorAll('.card');
  cards.forEach(function (el, i) {{
    el.id = 'c' + (i + 1);
    var pg = el.querySelector('.pg');
    if (pg) pg.textContent = (i + 1) + ' / ' + cards.length;
  }});
  var m = location.search.match(/[?&]c=(\\d+)/);
  if (m) {{
    document.body.className = 'single';
    var el = document.getElementById('c' + m[1]);
    if (el) el.classList.add('on');
  }}
</script>
</body>
</html>
"""
    (root / "cards.html").write_text(html, encoding="utf-8")
    print(f"cards.html: {len(cards)} 张")

