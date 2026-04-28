# ierg-1080-project

IERG 1080B Python 工程应用课程项目——香港气象数据分析。

## 仓库结构

```
ierg-1080-project/
├── HKO/             # 香港天文台数据
├── LFS/             # 流浮山数据
├── ST/              # 沙田数据
├── project.py       # 主脚本（含数据处理 + 绘图函数）
├── plotting.py      # 绘图模块（已合并入 project.py，可忽略）
├── Project.md       # 项目说明文档
└── plot1_*.png / plot2_*.png / plot3_*.png  # 生成的图表
```

## 功能概览

- **数据预处理** (`preprocess`)：从三个 CSV 文件夹读取温度与降雨数据，填补缺失值。
- **月度/季度统计** (`monthlyAvg`, `quarterlyAvg`)：计算月均/季均温度与降雨量。
- **极值分析** (`maxRFDay`, `maxRFAllYear`, `maxRFAllMonth`)：降雨极值查询。
- **异常天数统计** (`numColdDays`, `numHotDays`)：低温/高温天数统计。
- **可视化** (`plot_monthly_temp`, `plot_monthly_rainfall`, `plot_monthly_rainfall_temp`)：生成三组图表。

## 运行方式

```bash
python project.py
```

输出：终端打印月度/季度统计，目录下生成 `plot1_*.png`、`plot2_*.png`、`plot3_*.png` 等图表文件。