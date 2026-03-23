"""
文件功能概述: 提供写作结果知识一致性估算函数。
输入输出约定: 输入为生成文本与证据文本列表；输出为0-100区间一致性分数。
关键业务逻辑说明: 通过证据片段命中率估算一致性，作为实时知识校验的MVP实现。
"""

def estimate_consistency(generated: str, evidence_texts: list[str]) -> float:
    if not evidence_texts:
        return 50.0
    matched = 0
    for evidence in evidence_texts:
        token = evidence[:24].strip()
        if token and token in generated:
            matched += 1
    return round((matched / len(evidence_texts)) * 100, 2)
