"""
文件功能概述: 提供写作辅助工具函数（大纲与引用来源提取）。
输入输出约定: 输入为主题或检索命中列表；输出为大纲提示词或引用来源集合。
关键业务逻辑说明: 对检索结果去重并截断，控制引用建议数量与可读性。
"""

def build_outline_prompt(topic: str) -> str:
    return f"基于输入主题生成结构化大纲：\n{topic}"


def extract_citation_sources(retrieval_hits: list[dict[str, str | float]]) -> list[str]:
    sources = []
    for hit in retrieval_hits:
        source = str(hit.get("source", "unknown"))
        if source not in sources:
            sources.append(source)
    return sources[:5]
