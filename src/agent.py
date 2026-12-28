# -*- coding: utf-8 -*-
"""毕业论文写作 Agent：阶段任务分解与人工确认门控。"""
STAGES = [
    ("选题与研究问题界定", ["研究方向", "选题范围"], ["研究问题", "核心概念确认"]),
    ("文献收集与梳理", ["检索式", "文献清单"], ["综述框架", "引用表"]),
    ("章节框架规划", ["研究问题", "综述框架"], ["章节大纲", "论证路径"]),
    ("正文分章撰写", ["章节大纲", "材料清单"], ["章节初稿"]),
    ("引用与格式规范核查", ["章节初稿", "学校格式要求"], ["问题清单"]),
    ("文档导出", ["修订定稿"], ["符合格式的论文文档"]),
]

def plan():
    return [{"stage": name, "inputs": ins, "outputs": outs, "confirmed": False}
            for name, ins, outs in STAGES]

def gate(steps, index):
    """未通过人工确认的阶段不得进入下一步。"""
    if index > 0 and not steps[index - 1]["confirmed"]:
        raise ValueError("前一阶段「%s」尚未人工确认，不能推进" % steps[index - 1]["stage"])
    return steps[index]

if __name__ == "__main__":
    steps = plan()
    print("论文写作任务清单（共 %d 阶段）：" % len(steps))
    for i, s in enumerate(steps, 1):
        print("  %d. %s | 输入：%s | 产出：%s" % (i, s["stage"], "、".join(s["inputs"]), "、".join(s["outputs"])))
    try:
        gate(steps, 1)
    except ValueError as e:
        print("门控校验：", e)
    steps[0]["confirmed"] = True
    print("门控校验：确认第 1 阶段后，可进入「%s」" % gate(steps, 1)["stage"])
