#!/usr/bin/env python3
"""《俱舍论颂》第二讲 · 分别界品 第一、二颂 图卡数据。样式和版式在 ../jushe-song-common/cards_lib.py。
用法：python3 scripts/make_cards.py  →  cards.html；再跑 ./render.sh 导出 PNG。
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.parent / "jushe-song-common"))
from cards_lib import build, rows, SRC_ALL, SRC_LS  # noqa: E402

CFG = {"series": "俱舍论颂 · 第二讲 · 分别界品", "foot": "俱舍论颂 · 分别界品"}

V_01 = ["有漏无漏法", "除道余有为", "于彼漏随增", "故说名有漏"]
V_02 = ["无漏谓道谛", "及三种无为", "谓虚空二灭", "此中空无碍"]

CARDS = [
    dict(kind="cover", pre="第二讲 · 分别界品", sub="正宗分 · 第一、二颂", bg="漏"),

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

    dict(kind="end", title="分别界品 · 第一、二颂", rows=[
        ("第一颂", "一切法分有漏、无漏；有漏就是苦、集二谛，烦恼在其中随增", False),
        ("第二颂", "无漏是道谛和三种无为：虚空、择灭、非择灭；虚空以无碍为性", False),
        ("下一讲", "第三颂起：择灭、非择灭", True),
    ]),
]

if __name__ == "__main__":
    build(CFG, CARDS, ROOT)
