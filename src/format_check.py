# -*- coding: utf-8 -*-
"""毕业论文结构与格式规范核查器（纯标准库，可按学校模板扩展）。"""
import re
import sys

def check(text):
    issues = []
    lines = text.splitlines()
    for s in ["摘要", "关键词", "参考文献"]:
        if s not in text:
            issues.append("缺少「%s」部分" % s)
    h1 = [int(m.group(1)) for l in lines for m in [re.match(r"^##\s*第\s*(\d+)\s*章", l)] if m]
    if h1 and h1 != list(range(1, max(h1) + 1)):
        issues.append("一级章节编号不连续：%s" % h1)
    for l in lines:
        m = re.match(r"^###\s*(\d+)\.(\d+)\s", l)
        if m and int(m.group(1)) not in h1:
            issues.append("二级标题 %s.%s 所属章节不存在" % (m.group(1), m.group(2)))
    body, _, refs_part = text.partition("## 参考文献")
    cites = set(re.findall(r"\[(\d+)\]", body))
    refs = set(re.findall(r"^\[(\d+)\]", refs_part, re.M))
    for c in sorted(cites - refs):
        issues.append("正文引用 [%s] 在参考文献中未找到" % c)
    for r in sorted(refs - cites):
        issues.append("参考文献 [%s] 未在正文引用" % r)
    figs = re.findall(r"图\s*(\d+[-\d]*)", text)
    if len(figs) != len(set(figs)):
        issues.append("图编号存在重复，请核对")
    for idx, l in enumerate(lines, 1):
        s = l.strip()
        if len(s) > 40 and not s.startswith(("#", "[", "|")) and not s.endswith(("。", "：", "；", ".", ":", ";")):
            issues.append("第 %d 行段落疑似缺少句末标点" % idx)
    return issues

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "examples/sample_thesis.md"
    issues = check(open(path, encoding="utf-8").read())
    print("规范核查：%s" % ("通过" if not issues else "发现 %d 项待修订" % len(issues)))
    for i in issues:
        print("  ! " + i)
