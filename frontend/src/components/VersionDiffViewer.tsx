/**
 * 文件功能概述: 展示文档版本对比视图。
 *  * 输入输出约定: 输入为旧文本与新文本；输出为双栏对比展示组件。
 * 关键业务逻辑说明: 通过并排展示方式快速支持审阅修改前后差异观察。
 */

type Props = {
  oldText: string;
  newText: string;
};

export function VersionDiffViewer({ oldText, newText }: Props) {
  return (
    <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 12 }}>
      <pre style={{ background: "#f6f6f6", padding: 12, overflow: "auto" }}>{oldText}</pre>
      <pre style={{ background: "#f0fff4", padding: 12, overflow: "auto" }}>{newText}</pre>
    </div>
  );
}
