# IERG1080B - 2025-26 第二学期：项目规范（第一部分）

> 更新于2026年3月20日。

建议截止日期：**4月15日 23:59**（暂定项目最终截止：4月30日）
实验室演示日期（用于加分）：**4月16日 @ 实验室环节**
**可能会有额外要求和更新，直至确认前**

**占总成绩权重：60%（第二部分占40%）**

本项目以我们在课程第一部分学习的Python基础知识为基础。我们以数据挖掘/处理为主题，并延伸至其他主题（第二部分）。

>**注意：在提交的代码中填写学术诚信声明，如果使用了AI工具输出的代码，还需填写AI使用声明（见大纲；包括AI工具的提示/回复）。**

>**建议从给定的模板代码开始。**

## 简介

气候变化，香港比以往更热了；2025年冬季，只有5天寒冷天气。让我们分析政府公开API的一些数据，调查当前趋势。

首先，我们查看政府数据一站通提供的两个数据集：
- [每日最高、最低和平均气温](https://data.gov.hk/en-data/dataset/hk-hko-rss-daily-temperature-info-hko)，数据字典见[PDF第22页](https://data.weather.gov.hk/weatherAPI/doc/HKO_Open_Data_API_Documentation.pdf)
- [每日总降雨量](https://data.gov.hk/en-data/dataset/hk-hko-rss-daily-total-rainfall)，数据字典见[PDF](https://data.weather.gov.hk/weatherAPI/doc/data_dictionary_daily_total_rainfall.pdf)
> 数据集（.csv）可在Blackboard上获取。

为限制范围，我们关注2005年至2025年三个观测站（沙田、流浮山和天文台）的数据。（共3 + 9个csv文件）

文件夹目录如下：
```
"项目目录"
| project.py              // 项目代码放在这里
|
├─HKO
│       CLMMAXT_HKO_.csv        // 最高气温
│       CLMMINT_HKO_.csv        // 最低气温
│       CLMTEMP_HKO_.csv        // 平均气温
│       daily_HKO_RF_ALL.csv    // 每日降雨量
│
├─LFS
│       CLMMAXT_LFS_.csv
│       CLMMINT_LFS_.csv
│       CLMTEMP_LFS_.csv
│       daily_LFS_RF_ALL.csv
│
└─ST
        CLMMAXT_SHA_.csv
        CLMMINT_SHA_.csv
        CLMTEMP_SHA_.csv
        daily_SHA_RF_ALL.csv
```

## 任务1 - 数据预处理（25%）

查看数据集，识别各列，注意`數據完整性/data Completeness`表示数据是否完整。在本项目中，如果标记为`C`或`#`，则视为有效数据；否则视为`NaN`。

### 实现preprocess()函数：

首先，将csv文件加载到数据框中。具体要求如下：
- 对于当前目录中的**每个文件夹**，如`HKO`、`LFS`、`ST`，读取4个csv文件（每日最低、最高、平均气温和降雨量），并存储在一个数据框中（3个区域应有3个数据框）：
    - 你的代码必须能够**自动搜索**当前工作目录中的所有文件夹，不能硬编码。
        - 区域/数据框名称为文件夹名称。
        - 每日气温数据存储在以`CLMMAXT`、`CLMMINT`和`CLMTEMP`开头的csv文件中。
        - 每日降雨量数据存储在以`RF_ALL`结尾的csv文件中。
    - 例如，处理`HKO`文件夹时，创建一个名为`HKO`的数据框，它应包含以下列：`Date`、`minTemp`、`meanTemp`、`maxTemp`、`RF`。注意`Date`应使用`date`（[datetime模块](https://docs.python.org/3/library/datetime.html#available-types)）数据类型。

其次，将数据框截断，仅保留2005年1月1日至2025年12月31日的数据（两天都包含）。

第三，使用以下规则填充3个数据框中的缺失数据：
- 首先，按字母顺序打印每个观测站有任一测量数据缺失的总天数，格式为：`{区域缩写}: {有缺失数据的天数}`
- 然后，按顺序应用以下规则填充缺失数据：
1. 如果`minTemp`缺失，填入前一天的最低温度，**但如果结果大于`meanTemp`则不填**。否则，保持为`NaN`。
2. 如果`maxTemp`缺失，填入前一天的最高温度，**但如果结果小于`meanTemp`则不填**。否则，保持为`NaN`。
3. 如果`meanTemp`缺失，用`minTemp`和`maxTemp`的平均值填充。如果`minTemp`或`maxTemp`在填充后仍为空，则保持为`NaN`。
4. 如果`RF`缺失，填入所有其他观测站（非NaN读数）的平均值，否则保持为`NaN`。

最后，返回预处理后的**数据框列表**，按区域缩写名称字母顺序排序。

> 注意：气温数据中存在NaN（HKO/LFS/ST分别为0、28、16行），但RF在填充后不应有缺失数据。

## 任务2 - 基础任务（35%）

按规范实现以下函数。我们假设数据框格式符合任务1的定义。

### 计算以下统计数据（25%）：

| 函数名 | 输入 | 输出 |
|:---|:---:|:---:|
| "monthlyAvg" | df | 包含2005年至2025年`meanTemp`和`RF`月平均值的数据框，即有2列`meanTemp`和`RF`，（行）索引从`January`到`December`；例如，`['January', 'RF']`存储1月2005-2025年的平均降雨量|
| "quarterlyAvg" | df | 与上述类似，但以四个季度为日期：1月1日至3月31日、4月1日至6月30日、7月1日至9月30日、10月1日至12月31日，输出季度平均值|
| "maxRFDay"| df | 输出给定数据框中RF最高那天的日期和降雨量，格式为元组，例如`("31 Jan, 1999", 999.0)`。 |
| "maxRFAllYear"| df, date=False | 包含每年最大*日*降雨量测量值的列表。如果`date=True`，同时以`yyyy-mm-dd`格式的字符串输出`日期`（现在返回元组`(maxRF, date)`的列表）。|
| "maxRFAllMonth"| df, date=False | 包含所有年份每月最大*日*降雨量测量值的列表，例如输出数组长度为`12`，存储1月至12月的记录最大RF（从2005年到2025年）。如果`date=True`，输出一个元组列表，元组还包含记录日期（字符串格式同上），例如`(maxRF, date)`。|
| "numColdDays"| df | 包含2005年至2025年每年寒冷天数（最低温度<=`12.0`的天数）的列表 |
| "numHotDays"| df |  包含2005年至2025年每年炎热天数（最高温度>=`33.0`的天数）的列表 |



### 绘制以下图表，参考示例（10%）

> 你不必严格遵循样式要求。只要绘制的曲线/图表显示相同的信息，并具有合理的坐标轴/标签/标题/...即可。

> **在你的代码中明确标注哪部分代码生成该图。你还需要将图像保存为PNG格式，文件名分别为`plot1_HKO.png`、`plot1_LFS.png`、`plot1_ST.png`、`plot2_HKO.png`、...。**

|图表|示例|
|:---|:---|
| **图1** 气温（月度统计，2005-2025）；为preprocess函数输出的每个数据框绘制。 | ![temp](image-1.png) |
| **图2** 雨天数和总降雨量（月度）；为preprocess函数输出的每个数据框绘制。| ![alt text](image.png) |

> 注意第二张图的左/右Y轴。

> 鸣谢：https://www.weather.gov.hk/en/cis/climahk.htm

## 加分部分（10%）
> 注意：*你的总分仍然上限为100%。*

官方观测站的逐时记录不容易以csv或可处理格式获取。
为获取我们关注的日期的逐时降雨量记录，我们可以选择使用第三方收集的数据，例如COWIN或社区数据（例如i-lens.hk）

- CSV格式（社区观测站）：[社区天气资讯网络](https://cowin.hku.hk/english/downloadbulk.html)

- i-lens.hk上的天文台数据：[https://i-lens.hk/hkweather/daily_extract.php](https://i-lens.hk/hkweather/daily_extract.php)，以日期为查询字符串。（你需要使用网页抓取提取ID为`#rainfall_table`的表格）

选择一个数据源，关注香港、新界、九龙的3个区域。编写一个Python脚本/函数来判断在给定日期（用户输入/函数参数）是否需要悬挂某种暴雨警告信号。

基本要求：
- 你的数据集应至少包含3个观测站的记录，数据跨度为一年（365天）。
- 暴雨信号规则：如果3个站中有2个站在任意时间间隔（15分钟或每小时）内的RF记录超过30、50、70毫米，我们就认为应悬挂"黄"、"红"、"黑"色暴雨警告信号。


# 提交
- 在Gradescope上提交第一部分的所有代码（链接稍后公布）。
- 如果你想获得加分，在Blackboard上提交（将设置专用提交框）。
    - 你还需要在最后一次实验课上向教学团队演示（解释和问答）。

- 逾期提交处罚：见课程大纲（T+3天内每天扣15%；超过3天不评分）
