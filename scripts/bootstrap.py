#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
obsidian-kb-architect · bootstrap
从零创建一套"从知道到能交付"的 Obsidian 知识库分层骨架。

用法:
    python3 bootstrap.py <知识库根目录> [--domains "一人公司,内容创作,认知与思维"] [--force]

只搭架构:分层目录 + 模板 + 种子导航文件。不含任何素材 ingest 逻辑。
幂等:已存在的文件不会被覆盖(除非 --force)。
"""
import argparse
import sys
from pathlib import Path

# ---- 八层架构 ----
TOP_DIRS = [
    "00-Inbox·收件箱",
    "01-Sources·原始素材",
    "02-Concepts·概念",
    "03-Methodologies·方法论",
    "04-Personal·个人",
    "05-Toolkit·工具集",
    "90-MOCs·知识地图",
    "99-系统",
]

# 各层内置子目录(领域子目录由 --domains 注入到 02/03)
SUBDIRS = {
    "01-Sources·原始素材": ["语料", "剪藏", "访谈"],
    "04-Personal·个人": ["产品", "文章", "课程", "复盘"],
    "05-Toolkit·工具集": ["Prompts·提示词", "Skills·技能"],
    "99-系统": ["Templates", "scripts"],
}

DEFAULT_DOMAINS = ["领域A", "领域B"]

TEMPLATE_FILES = [
    "concept-概念.md",
    "source-语料笔记.md",
    "methodology-方法论.md",
    "crystallization-研究结晶.md",
    "moc-知识地图.md",
    "daily-每日笔记.md",
]

GITIGNORE = """.obsidian/workspace*
.obsidian/cache
.trash/
.DS_Store
*.edtz
__pycache__/
"""

README = """---
title: README
type: standard
status: 状态/已上线
---

# 我的知识库

> 用 **obsidian-kb-architect** 搭建。核心目标:让知识库从"我知道很多"进化到"我能交付东西"。

## 八层架构

| 目录 | 作用 |
|---|---|
| `00-Inbox·收件箱` | 未分类临时入口,先扔进来 |
| `01-Sources·原始素材` | 别人的原话/语料(忠实记录) |
| `02-Concepts·概念` | 你提炼的原子概念(一概念一文件) |
| `03-Methodologies·方法论` | 可操作的步骤 / SOP |
| `04-Personal·个人` | 你的产出与复盘(终点) |
| `05-Toolkit·工具集` | 提示词 / 技能 / 工具 |
| `90-MOCs·知识地图` | 导航索引 |
| `99-系统` | 模板 / 脚本 / 日志 |

**知识流向**:`01 素材` → 提炼 → `02 概念` / `03 方法论` → 应用 → `04 产出`;`90 MOC` 导航,`99 系统` 支撑。

## 上手三步

1. 用 Obsidian「打开文件夹」选本目录。
2. 装插件:**Templater**(模板)、**Dataview**(MOC 里的动态查询)。
3. 日常动线:素材扔 `01` → 提炼进 `02/03` → 产出落 `04` → 在 `90` 的 MOC 里连起来。

## 五条原则

1. 三层知识流:素材 ≠ 知识 ≠ 产出。
2. 原子化 + `[[双链]]`,别靠深层文件夹。
3. 忠实萃取:`01` 是别人的话(记来源),`02/03` 才是你的判断。
4. 可信度分级(`待挑战→待验证→已验证`)+ 可溯源。
5. 结晶工作流:每次研究后沉淀成资产,"不写=杠杆为零"。
"""

WIKI_OVERVIEW = """---
title: Wiki·全库导览
type: moc
status: 状态/已上线
tags:
  - 类型/MOC
confidence: 已验证
---

# 📍 Wiki·全库导览

> 全库总入口。分领域导航见下方各 MOC。

## 分领域地图

{domain_moc_links}

## 最近修改(需 Dataview 插件)

```dataview
TABLE file.mtime AS "修改时间", type AS "类型"
FROM ""
WHERE file.name != "Wiki·全库导览"
SORT file.mtime DESC
LIMIT 15
```

## 待萃取 backlog

```dataview
LIST
FROM "00-Inbox·收件箱"
SORT file.ctime DESC
```
"""

MOC_SEED = """---
title: MOC-{domain}
type: moc
status: 状态/进行中
tags:
  - 类型/MOC
  - 领域/{domain}
confidence: 待验证
---

# MOC-{domain}

> 一句话定义这个领域。

## 🧠 核心概念

```dataview
LIST
FROM "02-Concepts·概念/{domain}"
SORT file.mtime DESC
```

## 🛠 方法论

```dataview
LIST
FROM "03-Methodologies·方法论/{domain}"
SORT file.mtime DESC
```

## 📚 原始素材

```dataview
LIST
FROM "01-Sources·原始素材"
WHERE contains(file.name, "{domain}")
SORT file.ctime DESC
LIMIT 10
```

## ⚠️ 常见误区

-

## 📝 待深入

- [ ]
"""


def write_if_absent(path: Path, content: str, force: bool) -> str:
    if path.exists() and not force:
        return "skip"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return "write"


def main():
    ap = argparse.ArgumentParser(description="搭建 Obsidian 知识库分层骨架")
    ap.add_argument("root", help="知识库根目录路径")
    ap.add_argument("--domains", default="", help='领域,逗号分隔,如 "一人公司,内容创作"')
    ap.add_argument("--force", action="store_true", help="覆盖已存在文件")
    args = ap.parse_args()

    root = Path(args.root).expanduser().resolve()
    domains = [d.strip() for d in args.domains.split(",") if d.strip()] or DEFAULT_DOMAINS

    # 模板源:与本脚本同级的 ../templates
    tpl_dir = Path(__file__).resolve().parent.parent / "templates"

    root.mkdir(parents=True, exist_ok=True)
    created, skipped = [], []

    def note(status, rel):
        (created if status == "write" else skipped).append(rel)

    # 1. 顶层目录 + .gitkeep
    for d in TOP_DIRS:
        (root / d).mkdir(parents=True, exist_ok=True)
    # 2. 内置子目录
    for parent, subs in SUBDIRS.items():
        for s in subs:
            (root / parent / s).mkdir(parents=True, exist_ok=True)
    # 3. 领域子目录(注入 02 / 03)
    for dom in domains:
        (root / "02-Concepts·概念" / dom).mkdir(parents=True, exist_ok=True)
        (root / "03-Methodologies·方法论" / dom).mkdir(parents=True, exist_ok=True)

    # 4. 模板 → 99-系统/Templates
    tpl_out = root / "99-系统" / "Templates"
    for name in TEMPLATE_FILES:
        src = tpl_dir / name
        if src.exists():
            note(write_if_absent(tpl_out / name, src.read_text(encoding="utf-8"), args.force),
                 f"99-系统/Templates/{name}")
        else:
            print(f"  ⚠ 模板缺失(跳过): {name}", file=sys.stderr)

    # 5. 种子文件
    note(write_if_absent(root / "README.md", README, args.force), "README.md")
    note(write_if_absent(root / ".gitignore", GITIGNORE, args.force), ".gitignore")

    moc_links = "\n".join(f"- [[MOC-{d}]]" for d in domains)
    note(write_if_absent(root / "90-MOCs·知识地图" / "Wiki·全库导览.md",
                         WIKI_OVERVIEW.format(domain_moc_links=moc_links), args.force),
         "90-MOCs·知识地图/Wiki·全库导览.md")
    for dom in domains:
        note(write_if_absent(root / "90-MOCs·知识地图" / f"MOC-{dom}.md",
                             MOC_SEED.format(domain=dom), args.force),
             f"90-MOCs·知识地图/MOC-{dom}.md")

    # 6. 报告
    print(f"✅ 知识库骨架已就绪: {root}")
    print(f"   领域: {', '.join(domains)}")
    print(f"   新建文件 {len(created)} 个" + (f" · 跳过(已存在) {len(skipped)} 个" if skipped else ""))
    print("\n目录树:")
    for d in TOP_DIRS:
        print(f"  {d}/")
        subs = sorted(p.name for p in (root / d).iterdir() if p.is_dir())
        for s in subs:
            print(f"     └ {s}/")
    print("\n下一步: 用 Obsidian「打开文件夹」选此目录,并安装 Templater + Dataview 插件。")


if __name__ == "__main__":
    main()
