#!/usr/bin/env python3
"""《俱舍论颂》图卡生成器：把下面 CARDS 里的数据渲染成 cards.html。

范式只有两种卡：
- verse：颂文页。全文四句 + 这一颂在科判里的位置。
- expl ：解释页。标题是颂句，一句白话，若干条解释（行 / 表 / 引文），底部注出处。
另有 cover（封面）、end（结尾）。

下一讲复制本目录，改 SERIES 和 CARDS 即可。
用法：python3 scripts/make_cards.py  →  cards.html；再跑 ./render.sh 导出 PNG。
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERIES = "俱舍论颂 · 第一讲 · 分别界品"
FOOT = "俱舍论颂 · 分别界品"

V_XU1 = ["诸一切种诸冥灭", "拔众生出生死泥", "敬礼如是如理师", "对法藏论我当说"]
V_XU2 = ["净慧随行名对法", "及能得此诸慧论", "摄彼胜义依彼故", "此立对法俱舍名"]
V_XU3 = ["若离择法定无余", "能灭诸惑胜方便", "由惑世间漂有海", "因此传佛说对法"]
V_01 = ["有漏无漏法", "除道余有为", "于彼漏随增", "故说名有漏"]
V_02 = ["无漏谓道谛", "及三种无为", "谓虚空二灭", "此中空无碍"]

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


CARDS = [
    # ---------- 封面 ----------
    dict(kind="cover"),

    # ---------- 序分 · 正明序分 ----------
    dict(kind="verse", kicker="序分 · 正明序分", lines=V_XU1, bg="序",
         struct=[("前三句", "归敬序", "先说佛的三种功德，再向具足三德的老师敬礼"),
                 ("第四句", "发起序", "说明下面要开讲《对法藏论》")],
         note="《颂疏》：初三行颂是序分。序分十二句，前四句正明序分，后八句随难别解。"),

    dict(kind="expl", kicker="序分 · 归敬序", lines=V_XU1, hl=[0],
         title="诸一切种诸冥灭 · 两种冥",
         plain="诸佛把「一切种冥」和「诸冥」这两种黑暗都灭尽了。",
         body=rows([
             ("诸", "指诸佛。论：「诸言所表，谓佛世尊。」"),
             ("冥", "无知：外覆实义，内障真见。疏：「外境名实义，内心名真见。」"),
             ("一切种冥", "<b>不染无知</b>。劣慧为体，不是烦恼；种类无边，所以叫「一切种」；也叫<b>习气</b>。唯佛永断，二乘犹有。", True),
             ("诸冥", "<b>染污无知</b>。无明为体，即见、修所断一切烦恼；所迷是五部境，所以叫「诸」。", True),
             ("二乘未断", "论：「极远时处，及诸义类无边差别，不染无知犹未断故。」疏：八万劫外、三千界外。"),
         ]) + '<div class="concl sm">《大智度论》卷二：毕陵伽婆蹉向恒河神忏谢，仍说「小婢莫瞋」。「诸阿罗汉虽断结使，犹有残气。」</div>',
         src=SRC_ALL + " ·《大智度论》卷二"),

    dict(kind="expl", kicker="序分 · 归敬序", lines=V_XU1, hl=[0],
         title="诸一切种诸冥灭 · 两种灭、两种德",
         plain="颂里一个「灭」字管两处：一切种冥灭，诸冥灭。",
         body='''<div class="tb3">
  <div class="h">所灭</div><div class="h">怎么灭</div><div class="h r">成就</div>
  <div class="l">一切种冥<small>不染无知</small></div><div><b>非择灭</b>：使它生起的殊胜之缘缺了，永不再生。疏：「不染无知胜缘阙位，得非择灭」</div><div class="k"><b>智德</b>圆满<br>获一切智</div>
  <div class="l">诸冥<small>染污无知</small></div><div><b>择灭</b>：以智慧简择，断尽见、修所断烦恼</div><div class="k"><b>断德</b>圆满</div>
</div>
<div class="q">「颂灭字，通二灭也。智德是佛身中智慧为体，断德是佛所证择灭为体。」<small>《俱舍论颂疏》卷一</small></div>
<div class="concl sm">讲记的比方：择灭像正面交战，把敌人一个一个打下来；非择灭像断了对方的粮和水，仗打不起来。断烦恼，阿罗汉也做到了；一切种冥灭尽，是佛不共二乘之处。</div>''',
         src=SRC_ALL),

    dict(kind="expl", kicker="序分 · 归敬序", lines=V_XU1, hl=[1],
         title="拔众生出生死泥",
         plain="佛把众生从生死的泥沼里拉出来。这一句讲利他德，也叫恩德、悲德，以大悲为体。",
         body='''<div class="mud">
  <div class="m w"><b>烦恼</b><small>如水</small></div><i>＋</i>
  <div class="m"><b>业 · 异熟果</b><small>如土</small></div><i>＝</i>
  <div class="m r"><b>生死泥</b><small>由此相参</small></div>
</div>''' + rows([
             ("众生", "有众多生死的，叫众生。讲记：不能解作「众缘所生」，树也是众缘所生，却不是众生。"),
             ("泥", "疏：以有漏业、烦恼、异熟果为体。讲记：干土不粘人，加了水才又软又黏；生死泥里要紧的是烦恼这份水。"),
             ("正法教手", "疏：「世尊哀愍，随授所应正法教手，拔济令出。」佛拉人出来，用的是正法。", True),
         ]),
         src=SRC_ALL),

    dict(kind="expl", kicker="序分 · 归敬序", lines=V_XU1, hl=[2],
         title="敬礼如是如理师",
         plain="我向具足这三种功德的如理之师敬礼。",
         body=rows([
             ("敬礼", "稽首接足：用自己最尊贵的头，去碰对方最低的脚。"),
             ("如是", "指前两句说的智德、断德、恩德。"),
             ("如理师", "论：「如实无倒教授诫勗，名如理师。」拔众生出生死，「不由威力、与愿、神通」，靠的是方便说如理正教。", True),
             ("为何不直称佛", "讲记：外道也把自己的老师称为佛。颂里以三德标人，三德都圆满的，只有佛。"),
         ]),
         src=SRC_ALL),

    dict(kind="expl", kicker="序分 · 发起序", lines=V_XU1, hl=[3],
         title="对法藏论我当说",
         plain="《对法藏论》，我这就要开讲了。",
         body=rows([
             ("发起序", "为发起论端。归敬之后，开启正文。"),
             ("论", "教诫学徒，叫论。教，是教人修善；诫，是诫人断恶。"),
             ("我", "五蕴假者，目之为我：五蕴和合、假立的我。"),
             ("当说", "简已说、正说：不是已经说了，也不是正在说，是马上要说。"),
         ]) + '''<div class="next"><span>序分后八句回答：</span><i>什么叫对法？</i><i>为什么叫藏？</i><i>为什么说对法？</i><i>最先是谁说？</i></div>''',
         src="依：《俱舍论颂疏》卷一 · 智敏上师《俱舍论颂疏讲记》界品"),

    # ---------- 序分 · 随难别解（一） ----------
    dict(kind="verse", kicker="序分 · 随难别解", lines=V_XU2, bg="序",
         struct=[("前两句", "释对法", "什么叫对法"),
                 ("后两句", "释藏名", "这部论为什么叫《对法藏》")],
         note="论问：「何谓对法？」「何故此论名对法藏？」"),

    dict(kind="expl", kicker="序分 · 释对法", lines=V_XU2, hl=[0],
         title="净慧随行名对法",
         plain="无漏的智慧，加上和它一起生起的种种法，叫对法。",
         body=rows([
             ("净慧", "无漏慧。疏：「离缚名净，简择称慧。」这是<b>自性对法</b>。", True),
             ("随行", "净慧的眷属：慧相应的心，受、想等心所，生住异灭四相和「得」，道共戒。这是<b>随行对法</b>。讲记：元首出访，随员一定同行。", True),
         ]) + '''<div class="sk">
  <div class="h">色蕴</div><div class="h">受蕴</div><div class="h">想蕴</div><div class="h">行蕴</div><div class="h">识蕴</div>
  <div>道共戒</div><div>受心所</div><div>想心所</div><div>其余心所<br>四相及得</div><div>慧相应心</div>
</div>
<div class="concl sm">净慧和随行通摄五蕴，合称<b>胜义对法</b>，都是无漏法。</div>''',
         src=SRC_ALL),

    dict(kind="expl", kicker="序分 · 释对法", lines=V_XU2, hl=[1],
         title="及能得此诸慧论",
         plain="能够引生无漏慧的各种有漏的慧和论，也叫对法。",
         body='''<div class="chain2"><b>论教</b><i>→</i><b>生得慧</b><i>→</i><b>闻慧</b><i>→</i><b>思慧</b><i>→</i><b>修慧</b><i>→</i><b class="r">无漏慧</b></div>''' + rows([
             ("诸慧", "生得慧（生便得）、闻慧（闻教成）、思慧（因思起）、修慧（从定生）。这是<b>方便对法</b>。疏：熏修于心、令成功德，无过于定，故独名修。"),
             ("诸论", "六足论和《发智论》。这是<b>资粮对法</b>。"),
             ("世俗对法", "慧和论本身有漏。论：「此诸慧论是彼资粮，故亦得名阿毗达磨。」", True),
         ]) + '<div class="concl sm">讲记引海公上师的比方：泥坯没进窑，倒水就化；闻思的智慧要经定火烧过，才坚固。</div>',
         src=SRC_ALL),

    dict(kind="expl", kicker="序分 · 释对法", lines=V_XU2, hl=[0, 1],
         title="「对法」两个字",
         plain="法，是能持自相的；对，是对向涅槃、对观四谛。",
         body='''<div class="two">
  <div class="col"><h3>法</h3><p>能持自相，故名为法。如色法以变碍为性，始终持此性。</p>
    <div class="it"><b>胜义法</b>涅槃，是善是常</div>
    <div class="it"><b>法相法</b>通苦、集、灭、道四谛</div></div>
  <div class="col r"><h3>对</h3><p>无漏慧所做的两件事。</p>
    <div class="it"><b>对向</b>对向涅槃 · 以因对果</div>
    <div class="it"><b>对观</b>对观四谛 · 以心对境</div></div>
</div>
<div class="q">「此能对向或能对观，故称对法。」<small>《俱舍论》卷一。无漏慧是「法之对」，所以叫对法；梵语阿毗达磨，就是对法。</small></div>''',
         src=SRC_LS),

    dict(kind="expl", kicker="序分 · 释藏名", lines=V_XU2, hl=[2, 3],
         title="摄彼胜义依彼故，此立对法俱舍名",
         plain="俱舍就是藏。这部论包含对法论的要义，又依对法论而造，所以叫《对法藏》。",
         body='''<div class="two">
  <div class="col"><h3>摄彼胜义</h3><div class="tag">包含名藏</div>
    <p>本论收摄《发智论》等对法论里的殊胜言教。讲记：藏就是箱子，装着这些对法。</p></div>
  <div class="col r"><h3>依彼</h3><div class="tag">所依名藏</div>
    <p>本论依《发智论》等，从中引生。《发智论》等是所依，也叫藏。疏引《顺正理论》：「藏或所依，犹如刀藏。」</p></div>
</div>
<div class="concl">上句释「藏」，下句结成论名：《阿毗达磨俱舍论》，即《对法藏论》。</div>''',
         src=SRC_ALL),

    # ---------- 序分 · 随难别解（二） ----------
    dict(kind="verse", kicker="序分 · 明说意说人", lines=V_XU3, bg="序",
         struct=[("前三句 + 因此说对法", "说意", "为什么要说对法"),
                 ("传佛说对法", "说人", "最先说对法的是谁")],
         note="论问：「何因说彼阿毗达磨？谁复先说阿毗达磨？」疏：第四句「说对法」三字通两处。"),

    dict(kind="expl", kicker="序分 · 说意", lines=V_XU3, hl=[0, 1],
         title="若离择法定无余，能灭诸惑胜方便",
         plain="离开了简择诸法的智慧，就再没有别的殊胜方法能灭除烦恼。",
         body=rows([
             ("择法", "就是慧。慧能灭惑，为胜方便。"),
             ("论文", "「若离择法，无胜方便能灭诸惑。」", True),
             ("论藏诠慧", "疏：对法论藏正诠的是慧；「论虽明戒定，兼非正也。」要求慧，就要学论。"),
             ("讲记", "有人说：我不学阿毗达磨，我念佛。生到西方还是要学，不如现在就学起来。"),
         ]),
         src=SRC_ALL),

    dict(kind="expl", kicker="序分 · 说意 · 说人", lines=V_XU3, hl=[2, 3],
         title="由惑世间漂有海，因此传佛说对法",
         plain="众生因为烦恼在三有大海里漂流，所以佛说对法；对法从佛那里传下来。",
         body=rows([
             ("有海", "三有：欲有、色有、无色有，就是三界生死。讲记：沉在三恶道的时候多，浮到人天的时候少。"),
             ("说意", "要出生死就要断烦恼，断烦恼要靠择法的慧，所以说对法。讲记：苦行外道想把旧业受完，烦恼不断，新业又造出来。"),
             ("说人", "论：「佛世尊处处散说阿毗达磨，大德迦多衍尼子等诸大声闻结集安置。」如法救大德集佛说无常的偈颂成《无常品》。", True),
             ("传", "论：「毗婆沙师传说如此。」颂中「传」字由此而来。"),
         ]),
         src=SRC_ALL),

    # ---------- 正宗分 · 第一颂 ----------
    dict(kind="verse", kicker="正宗分 · 总标纲要", name="第一颂", lines=V_01, bg="漏",
         struct=[("第一句", "总标", "一切法分有漏、无漏"),
                 ("后三句", "释有漏", "有漏是哪些法，为什么叫有漏")],
         note="论问：「何法名为彼所简择？」第一、二、三颂共十二句：第一句总标，三句释有漏，八句释无漏。"),

    dict(kind="expl", kicker="第一颂 · 总标", lines=V_01, hl=[0],
         title="有漏无漏法",
         plain="一切法，不外乎有漏和无漏两种。",
         body='''<div class="two">
  <div class="col"><h3>有漏</h3><p>流转生死的法。善的、恶的、无记的，只要有漏，都还在三界里。</p><div class="tag">要舍</div></div>
  <div class="col r"><h3>无漏</h3><p>出离生死的法。</p><div class="tag">要取</div></div>
</div>
<div class="q">「谓一切法，不过二种：一者有漏，二者无漏。」<small>《俱舍论颂疏》卷一。讲记：分别诸法的门很多，正文先用有漏无漏来分，因为它直接关系到修行的取舍。</small></div>''',
         src="依：《俱舍论颂疏》卷一 · 智敏上师《俱舍论颂疏讲记》界品"),

    dict(kind="expl", kicker="第一颂 · 释有漏", lines=V_01, hl=[1],
         title="除道余有为",
         plain="有为法当中，除去道谛，剩下的就是有漏法。",
         body='''<div class="tb4">
  <div class="h"></div><div class="h">苦谛</div><div class="h">集谛</div><div class="h">灭谛</div><div class="h">道谛</div>
  <div class="l">有为 / 无为</div><div>有为</div><div>有为</div><div>无为</div><div>有为</div>
  <div class="l">有漏 / 无漏</div><div class="k">有漏</div><div class="k">有漏</div><div>无漏</div><div>无漏</div>
</div>
<div class="q">「道虽有为，是无漏法，今明有漏，故除道也。……故余有为，即苦集谛。」<small>《俱舍论颂疏》卷一。有为不等于有漏：道谛是有为法，却是无漏。</small></div>''',
         src=SRC_LS),

    dict(kind="expl", kicker="第一颂 · 释有漏", lines=V_01, hl=[2, 3],
         title="于彼漏随增，故说名有漏",
         plain="烦恼在苦、集二谛的法里随顺增长，所以叫有漏。",
         body=rows([
             ("漏", "就是烦恼。疏：「泄过无穷，烦恼名漏。」"),
             ("随增", "论：「诸漏于中等随增故。」", True),
             ("缘灭道", "论：「缘灭道谛，诸漏虽生而不随增，故非有漏。」判有漏看的是增不增长，不是生不生。", True),
         ]) + '''<div class="two sm">
  <div class="col"><h3>相应随增</h3><p>烦恼和同时生起的心、心所互相推动。起了贪，相应的心王心所跟着顺，贪越推越大。</p></div>
  <div class="col"><h3>所缘随增</h3><p>烦恼和所缘境互相推动。同一个人，有人爱有人厌，看心里有没有贪；贪起了，又把这境抓得更紧。</p></div>
</div>''',
         src=SRC_ALL + "（随增详见随眠品）"),

    # ---------- 正宗分 · 第二颂 ----------
    dict(kind="verse", kicker="正宗分 · 别释无漏", name="第二颂", lines=V_02, bg="漏",
         struct=[("前两句", "无漏的体", "道谛和三种无为"),
                 ("后两句", "列三无为", "虚空、二灭；先释虚空")],
         note="择灭、非择灭在第三颂解释。"),

    dict(kind="expl", kicker="第二颂 · 释无漏", lines=V_02, hl=[0, 1],
         title="无漏谓道谛，及三种无为",
         plain="无漏法，就是道谛，加上三种无为法。",
         body='''<div class="tb2">
  <div class="h"></div><div class="h">有为</div><div class="h">无为</div>
  <div class="l">有漏</div><div>苦谛、集谛</div><div class="e">没有</div>
  <div class="l r">无漏</div><div class="k">道谛</div><div class="k">虚空、择灭、非择灭</div>
</div>''' + rows([
             ("为何无漏", "论：「诸漏于中不随增故。」"),
             ("答问", "讲记：问「无为法是无漏吗」，答是；问「无漏法是无为吗」，不能直接答是，因为道谛无漏而有为。无漏的范围比无为大。", True),
         ]),
         src=SRC_ALL),

    dict(kind="expl", kicker="第二颂 · 释虚空", lines=V_02, hl=[2, 3],
         title="谓虚空二灭，此中空无碍",
         plain="三种无为是虚空、择灭、非择灭；其中虚空以无碍为性。",
         body='''<div class="next big"><i class="r">虚空</i><i>择灭</i><i>非择灭</i><span>二灭见第三颂</span></div>
<div class="q">「虚空但以无碍为性，由无障故色于中行。」<small>《俱舍论》卷一</small></div>
<div class="two">
  <div class="col"><h3>眼见的空间</h3><p>房间可以堆满，地上可以挖出一个洞，填上又没了。能造出来，也能消掉，有生有灭，属于色法。</p></div>
  <div class="col r"><h3>虚空无为</h3><p>不障碍别的法，也不被别的法障碍，没有生灭，是无为法。</p></div>
</div>''',
         src=SRC_ALL),

    # ---------- 结尾 ----------
    dict(kind="end"),
]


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


def foot(src=None):
    left = f'<span class="src">{src}</span>' if src else f"<span>{FOOT}</span>"
    return (f'<div class="foot">{left}<span class="sign"><span class="url">sutratoday.com<br>'
            f'愚千一 · yuqianyi.com</span><span class="seal">愚千一</span></span></div>')


def head():
    return f'<div class="head"><span class="series">{SERIES}</span><span class="pg"></span></div>'


def render(c):
    k = c["kind"]
    if k == "cover":
        return f"""<section class="card">
  {head()}
  <div class="bg-char">舍</div>
  <div class="cover">
    <div>
      <div class="pre">分别界品 · 第一讲</div>
      <div class="big">俱舍论颂</div>
      <div class="sub">序分 ＋ 第一、二颂<br>一颂一颂读，一句一句讲</div>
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
        return f"""<section class="card">
  {head()}
  <div class="toprow"><div class="kicker">本讲回顾</div></div>
  <h1 class="title">分别界品 · 序分 ＋ 第一、二颂</h1>
  <div class="rule"></div>
  <div class="sum">
    <div class="k">序分</div><div class="v">归敬佛的智德、断德、恩德；解释「对法」和「俱舍」；为什么说对法，最先是谁说</div>
    <div class="k">第一颂</div><div class="v">一切法分有漏、无漏；有漏就是苦、集二谛，烦恼在其中随增</div>
    <div class="k">第二颂</div><div class="v">无漏是道谛和三种无为：虚空、择灭、非择灭；虚空以无碍为性</div>
    <div class="k r">下一讲</div><div class="v">第三颂起：择灭、非择灭</div>
  </div>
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
    return f"""<section class="card">
  {head()}
  <div class="toprow"><div class="kicker">{c["kicker"]}</div><div class="vstrip">{strip}</div></div>
  <h1 class="title">{c["title"]}</h1>
  <div class="rule"></div>
  <div class="plain"><small>白话</small>{c["plain"]}</div>
  {c["body"]}
  {foot(c.get("src"))}
</section>"""


def main():
    body = "\n\n".join(f"<!-- ===== {i + 1} ===== -->\n" + render(c) for i, c in enumerate(CARDS))
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>俱舍论颂 · 第一讲 · 图卡</title>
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
    (ROOT / "cards.html").write_text(html, encoding="utf-8")
    print(f"cards.html: {len(CARDS)} 张")


if __name__ == "__main__":
    main()
