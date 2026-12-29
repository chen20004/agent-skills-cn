# 问卷数据分析引擎

`tools/survey_analyze.py` 是技能 `survey_data_analysis` 的可执行实现：
纯 Python 标准库、不联网，读问卷星/Excel 导出的 CSV（UTF-8 与 GB18030
均可）和一份 JSON 编码表配置，输出清洗后数据、逐条剔除理由、全部结果表
CSV 和一份单文件中文 HTML 报告（三线表、解读句式、方法与局限）。

```bash
python3 tools/survey_analyze.py data.csv --config config.json --out report/
```

原始导出文件只读不改；所有清洗都在工具内按配置机械执行，任何数字都能
从原始文件重新生成。

## 配置示例

```json
{
  "title": "消费者体验问卷分析",
  "simulated": false,
  "id_column": "序号",
  "duration_column": "作答时长",
  "min_duration_seconds": 60,
  "scale": {
    "min": 1,
    "max": 5,
    "labels": {"非常不同意": 1, "不同意": 2, "一般": 3, "同意": 4, "非常同意": 5}
  },
  "missing_labels": ["无法判断", "不适用"],
  "dimensions": {
    "感知质量": ["Q1", "Q2", "Q3", "Q4"],
    "品牌形象": ["Q5", "Q6", "Q7", "Q8"],
    "购买意愿": ["Q9", "Q10", "Q11", "Q12"]
  },
  "reverse_items": ["Q3"],
  "contradiction_pairs": [["Q1", "Q2"]],
  "straight_line_min_items": 8,
  "group_variables": ["性别", "年级"],
  "regression": {"dependent": "购买意愿", "predictors": ["感知质量", "品牌形象"]},
  "factor_count": null,
  "min_cases_per_item_for_efa": 5
}
```

字段说明：

- `dimensions`：维度到题项列名的对照，列名须与 CSV 表头一致。维度得分为
  已答题项均值，缺失过半的维度记为缺失。
- `scale.labels`：导出为文字选项时把原文映射为分值；导出已是数字时可省略。
  超出 `min`–`max` 的取值按缺失处理并计数报告，不猜测修正。
- `missing_labels`：「无法判断」类逃逸选项原文。按缺失处理，绝不按中间分计。
- `reverse_items`：反向题，清洗时按 `min + max - 原值` 编码。
- `duration_column` / `min_duration_seconds`：作答时长下限，低于下限的答卷
  剔除。规则须在看结果前写定。
- `contradiction_pairs`：逻辑矛盾题对（编码后比较）。差值超过量表范围的
  75% 判为矛盾；也可用 `{"a": "Q1", "b": "Q2", "max_diff": 2}` 自定义阈值。
- `straight_line_min_items`：已答题数达到该值且全部同一选项，判为直选剔除。
- `group_variables`：分组变量列名。两组做 Welch t 检验与 Cohen's d，
  多组做单因素方差分析与 eta²；样本量不足 2 的组别排除并注明。
- `regression`：因变量与自变量，填维度名（用维度得分）或题项名。
  输出系数、标准误、t、p、标准化 β、VIF、R²、调整 R²、F 检验，
  以及残差正态（Jarque-Bera）与异方差（Breusch-Pagan）粗检。
- `factor_count`：探索性因子分析保留因子数；`null` 时按特征值大于 1 保留。
- `min_cases_per_item_for_efa`：每题最少完整答卷数，低于下限跳过因子分析
  并在报告中明说；未达每题 10 份时报告会标注结构仅作探索参考。
- `simulated`：模拟数据必须设为 `true`，报告顶部会标注不得作为研究结果引用。

## 输出说明

`--out` 目录下生成：

| 文件 | 内容 |
| --- | --- |
| `report.html` | 单文件中文报告：样本流、描述统计、信效度、相关、回归、分组差异、方法与局限；零外部资源，`file://` 可开 |
| `cleaned.csv` | 有效答卷：分组变量、反向编码后题项、维度得分 |
| `cleaning_log.csv` | 被剔除答卷的编号与逐条理由 |
| `descriptives_items.csv` / `descriptives_dimensions.csv` | 逐题与逐维度 n、均值、标准差、中位数、四分位距、偏度、峰度、缺失率 |
| `reliability.csv` | 逐维度 Cronbach's α、校正题总相关、删题后 α、是否拖累信度 |
| `validity.csv` | KMO、逐题 MSA、Bartlett 球形检验、特征值 |
| `factor_loadings.csv` | 方差最大旋转后的因子载荷与共同度（样本不足降级时不生成） |
| `correlations_pearson.csv` / `correlations_spearman.csv` | 维度间相关、p 值、95% 置信区间、实际 n |
| `regression.csv` | 回归系数表（含 VIF 与实际 n） |
| `group_differences.csv` | 分组差异检验、效应量、实际 n |
| `summary.json` | 机器可读摘要：回收/剔除/有效数、各维度 α、KMO、降级说明 |

每个分析都报告实际样本量：信度与效度用完整答卷，相关用成对完整答卷，
回归用模型变量齐全的答卷。

## 红线

- 不编造数据，不为显著性删数据；剔除只按配置中预先写明的规则机械执行。
- 模拟数据只测流程，必须标注，不进入研究报告结果。
- 样本量不够就降级并明说原因，不硬算出一个数。
- 横截面问卷的回归系数是关联而非因果效应；探索性因子分析在同一样本上
  不是量表结构的验证性证据。
