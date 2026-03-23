"""
文件功能概述: 提供统一日志对象创建能力。
输入输出约定: 输入为日志名称；输出为可复用的 Logger 实例。
关键业务逻辑说明: 通过统一格式注入 trace_id 字段，便于跨服务追踪请求链路。
"""

import logging


def get_logger(name: str) -> logging.Logger:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s trace_id=%(trace_id)s %(message)s",
    )
    return logging.getLogger(name)
