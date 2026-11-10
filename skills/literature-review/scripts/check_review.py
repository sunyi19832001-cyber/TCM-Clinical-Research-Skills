#!/usr/bin/env python3
"""综述稿方法学透明度初筛（基于 Snyder 2019 Table 4 的"写没写"层面）。

用法: python check_review.py 稿件.md|.txt|.docx
只检查关键要素是否出现，不评价质量；结果仅供提示，需人工复核。
"""
import re
import sys
import zipfile
from pathlib import Path

CHECKS = [
    ("综述类型声明", r"systematic review|scoping review|narrative review|integrative review|meta-analys|umbrella review|系统评价|系统综述|范围综述|叙述性综述|整合综述|Meta分析|荟萃分析"),
    ("报告规范", r"PRISMA|RAMESES|SANRA|MOOSE|ENTREQ|PRISMA-ScR"),
    ("方案注册", r"PROSPERO|CRD\d{6,}|OSF|注册"),
    ("数据库", r"PubMed|MEDLINE|Embase|Web of Science|Cochrane|Scopus|CNKI|万方|维普|SinoMed|中国知网"),
    ("检索日期/时间范围", r"(searched|search(ed)? (on|from|up to|until))|检索(日期|时间|截至|至)|from inception|建库至"),
    ("检索式/检索词", r"search (strategy|terms|string)|MeSH|keyword|检索式|检索词|主题词"),
    ("纳入/排除标准", r"inclusion criteria|exclusion criteria|eligibility|纳入标准|排除标准|纳排"),
    ("筛选流程与人数", r"two (independent )?reviewers|independently|screen(ed|ing)|双人|独立筛选|筛选"),
    ("一致性/分歧处理", r"kappa|disagreement|consensus|third reviewer|一致性|分歧|第三"),
    ("数据提取", r"data (extraction|were extracted)|extraction form|数据提取|提取表"),
    ("质量/偏倚评价", r"risk of bias|RoB ?2|ROBINS|Newcastle|\bNOS\b|QUIPS|QUADAS|PROBAST|AMSTAR|JBI|偏倚风险|质量评价"),
    ("证据分级", r"GRADE|certainty of evidence|证据质量|证据等级|证据确定性"),
    ("分析方法", r"random[- ]effects|fixed[- ]effect|heterogeneity|I2|I²|thematic|content analysis|主题分析|异质性|随机效应"),
    ("流程数字", r"records? (were )?identified|duplicates|full[- ]text|flow (diagram|chart)|流程图|去重|全文"),
    ("局限性", r"limitation|局限"),
    ("未来研究方向", r"future (research|studies)|research agenda|further research|未来研究|研究方向|研究议程"),
]

REDFLAG_DESCRIPTIVE = r"word cloud|词云|bibliometric|文献计量|CiteSpace|VOSviewer"


def read_text(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml").decode("utf-8", "ignore")
        return re.sub(r"<[^>]+>", " ", xml)
    return path.read_text(encoding="utf-8", errors="ignore")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    text = read_text(Path(sys.argv[1]))
    hits = 0
    print("方法学透明度初筛（出现≠写得好）\n")
    for name, pat in CHECKS:
        ok = re.search(pat, text, re.I) is not None
        hits += ok
        print(f"  [{'✓' if ok else '✗'}] {name}")
    print(f"\n覆盖 {hits}/{len(CHECKS)} 项")
    if re.search(REDFLAG_DESCRIPTIVE, text, re.I):
        print("提示：检出文献计量/词云类内容——请确认其后有趋势预测、构念比较或真实空白识别，避免沦为描述性汇总。")
    missing = [n for (n, p) in CHECKS if not re.search(p, text, re.I)]
    if missing:
        print("缺失项需补写或说明不适用理由：" + "、".join(missing))


if __name__ == "__main__":
    main()
