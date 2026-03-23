"""
文件功能概述: 提供模型输出质量评分函数。
输入输出约定: 输入为模型输出文本；输出为0-100区间质量分。
关键业务逻辑说明: 基于长度与句子完整性进行轻量打分，作为MVP质量基线指标。
"""

def score_output(text: str) -> float:
    if not text.strip():
        return 0.0
    length_score = min(1.0, len(text) / 800.0)
    sentence_score = 1.0 if "。" in text or "." in text else 0.7
    return round((length_score * 0.6 + sentence_score * 0.4) * 100, 2)
