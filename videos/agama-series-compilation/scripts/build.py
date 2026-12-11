#!/usr/bin/env python3
"""阿含系列合集：无损拼接各期视频（无字幕版、硬字幕版），合并字幕，算章节时间戳。

用法：python3 scripts/build.py   （在 agama-series-compilation 目录下运行）
输出：video/agama-series.mp4、video/agama-series-hard.mp4（体积大，不入仓）、
      video/agama-series.srt、video/agama-series.zh-TW.srt、chapters.txt
"""
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VIDEOS = ROOT.parent
EPS = [
    ("four-noble-truths", "第 1 集　阿含经中的四圣谛"),
    ("twelve-links", "第 2 集　阿含经中的十二因缘"),
    ("eightfold-path", "第 3 集　阿含经中的八正道"),
    ("37-aids", "第 4 集　阿含经中的三十七道品"),
    ("vs-kosa", "第 5 集　阿含经与俱舍论"),
    ("satipatthana", "第 6 集　阿含经中的四念处"),
]
OUT = ROOT / "video"


def ep_dir(s):
    return VIDEOS / f"agama-{s}-infographic"


def duration(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "json", str(p)], capture_output=True, text=True, check=True)
    return float(json.loads(r.stdout)["format"]["duration"])


def concat(suffix):
    lst = OUT / f"concat{suffix}.txt"
    lst.write_text("".join(f"file '{ep_dir(s)}/video/agama-{s}{suffix}.mp4'\n" for s, _ in EPS))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", "-movflags", "+faststart", str(OUT / f"agama-series{suffix}.mp4")],
                   check=True)
    lst.unlink()


TS = re.compile(r"(\d\d):(\d\d):(\d\d),(\d\d\d)")


def shift(t, off):
    h, m, s, ms = map(int, TS.match(t).groups())
    total = round((h * 3600 + m * 60 + s) * 1000 + ms + off * 1000)
    h, r = divmod(total, 3600000)
    m, r = divmod(r, 60000)
    s, ms = divmod(r, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def merge_srt(ext, offsets):
    out, n = [], 0
    for (s, _), off in zip(EPS, offsets):
        text = (ep_dir(s) / f"video/agama-{s}{ext}").read_text(encoding="utf-8").strip()
        for block in re.split(r"\n\s*\n", text):
            lines = block.strip().splitlines()
            a, b = [x.strip() for x in lines[1].split("-->")]
            n += 1
            out.append(f"{n}\n{shift(a, off)} --> {shift(b, off)}\n" + "\n".join(lines[2:]))
    (OUT / f"agama-series{ext}").write_text("\n\n".join(out) + "\n", encoding="utf-8")
    return n


def fmt(sec):
    sec = int(sec)
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


def chapters(offsets, total):
    detail, brief = [], []
    for (s, title), off in zip(EPS, offsets):
        txt = (ep_dir(s) / "PUBLISH.md").read_text(encoding="utf-8")
        sec = txt.split("### 章节时间戳")[1].split("###")[0]
        items = re.findall(r"^(\d\d):(\d\d) (.+)$", sec, re.M)
        brief.append(f"{fmt(off)} {title}")
        for i, (m, ss, name) in enumerate(items):
            t = off + int(m) * 60 + int(ss)
            if i == 0:
                name = f"{title.replace('　', '·')}｜{name}"
            detail.append(f"{fmt(t)} {name}")
    body = ("# 分集（5 条）\n" + "\n".join(brief) + "\n\n# 细目（YouTube / B 站）\n"
            + "\n".join(detail) + f"\n\n# 总长 {fmt(total)}\n")
    (ROOT / "chapters.txt").write_text(body, encoding="utf-8")
    print(body)


def main():
    durs = [duration(ep_dir(s) / f"video/agama-{s}.mp4") for s, _ in EPS]
    offsets = [sum(durs[:i]) for i in range(len(durs))]
    concat("")
    concat("-hard")
    n = merge_srt(".srt", offsets)
    merge_srt(".zh-TW.srt", offsets)
    total = duration(OUT / "agama-series.mp4")
    print(f"字幕 {n} 条；各集时长和 {sum(durs):.2f}s，合集 {total:.2f}s，"
          f"硬字幕版 {duration(OUT / 'agama-series-hard.mp4'):.2f}s")
    chapters(offsets, total)


if __name__ == "__main__":
    main()
