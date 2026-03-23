/**
 * 文件功能概述: 审阅报告展示页面。
 *  * 输入输出约定: 输入为版本前后文本；输出为可视化差异对比视图。
 * 关键业务逻辑说明: 调用版本对比组件展示修改结果，支撑审阅可解释性。
 */

import { VersionDiffViewer } from "../components/VersionDiffViewer";

export function ReportPage() {
  return (
    <section>
      <h2>审阅报告</h2>
      <VersionDiffViewer oldText="原文版本" newText="建议版本" />
    </section>
  );
}
