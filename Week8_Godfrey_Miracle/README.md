# Manufacturing Line Productivity, Downtime and Operational Efficiency Analysis

**AnalystLab Africa | Data Analytics Internship | Week 8: Manufacturing Line Productivity, Downtime and Operational Efficiency Analysis**

An analysis of 38 soda bottling batches that measures production efficiency, ranks the causes of downtime and compares operators and products, with a four-page Power BI dashboard.

---

## Business Problem

A soda bottling company wants to know how efficiently its production line runs compared with the minimum expected production time, and which factors cause delays. Management asked six questions:

1. How efficient is the line compared with the minimum expected production time?
2. Which downtime factors contribute most to delays?
3. Does performance differ across operators?
4. Are particular operators associated with specific operator-related errors?
5. Which products take longer relative to their minimum batch time?
6. What improvements could reduce downtime and improve efficiency?

---

## Dataset

The source workbook, `Manufacturing_Line_Productivity.xlsx`, has four tables:

| Table | Content | Size |
|---|---|---|
| Line productivity | Batch, date, product, operator, start and end time | 38 rows |
| Products | Flavour, size and minimum batch time | 6 rows |
| Downtime factors | Factor ID, description and operator error flag | 12 rows |
| Line downtime | Downtime minutes per batch, one column per factor | 38 rows |

The records cover 29 August to 3 September 2024, with 4 operators and 6 products. The raw datasets are not redistributed in this repository. The cleaned tables produced by the analysis are included.

---

## Tools

- Python (pandas) in VS Code, using a Jupyter notebook
- Power BI Desktop
- DAX

---

## Data Preparation

- Checked all four tables for missing values and duplicates, and confirmed that every Batch, Product and Factor ID matched across tables.
- Reshaped Line downtime from wide to long format, giving one row per batch and downtime factor (61 records, 1,388 minutes, 35 batches).
- Converted Date, Start Time and End Time from text and calculated batch duration in minutes. Batch 422148 (22:55 to 01:05) crosses midnight, so 24 hours were added, giving 130 minutes.
- Joined each batch to its product to add the minimum batch time, and joined downtime records to the Downtime factors table.
- Saved two cleaned tables for Power BI: `clean_batches.csv` (one row per batch) and `clean_downtime.csv` (one row per batch and factor).

---

## Data Model and Calculations

`clean_batches` links to `clean_downtime` through `Batch` (one to many).

- **Actual duration** = End Time minus Start Time, in minutes
- **Excess time** = Actual duration minus Minimum batch time
- **Production efficiency (%)** = Total standard time / Total actual time x 100
- **Operator-related downtime** = downtime minutes for factors flagged as operator errors in the Downtime factors table

DAX measures: `Total Batches`, `Total Actual Time`, `Total Standard Time`, `Efficiency`, `Total Downtime`, `Avg Excess Time` and `Operator Error Downtime`.

---

## Dashboard Pages

1. **Production Overview:** total batches, actual and standard time, efficiency, total downtime and a daily actual versus standard chart.
2. **Downtime Analysis:** downtime by factor, contribution percentages, top three causes and downtime by product.
3. **Operator Performance:** batches, efficiency and average excess time by operator, plus operator-related downtime by category.
4. **Product Performance:** volume, actual versus minimum time, efficiency and downtime by product.

All pages include Operator and Product slicers.

---

## Dashboard Preview

![Production Overview](Screenshots/page1_overview.png)
![Downtime Analysis](Screenshots/page2_downtime.png)
![Operator Performance](Screenshots/page3_operator.png)
![Product Performance](Screenshots/page4_product.png)

---

## Key Findings

- The line ran at **64.0% efficiency**: batches needed at least 2,470 minutes but took 3,858, a gap of 1,388 minutes.
- **Machine adjustment** (332 min, 23.9%), **Machine failure** (254 min, 18.3%) and **Inventory shortage** (225 min, 16.2%) caused about 58% of recorded downtime.
- Operator-related factors made up **776 of 1,388 minutes (55.9%)**, according to the company's own classification.
- Five batches took at least twice their minimum time. Batch 422147 (CO-2L) had the largest excess at 107 minutes.
- Operator efficiency ranged from 60.9% (Mac) to 66.8% (Charlie), a small gap that is not a reliable measure of individual performance.
- Among products with several batches, **RB-600** showed the largest delay relative to its minimum batch time (61.4%).
- Mac recorded 130 of the 160 Batch change minutes, but from only 3 occurrences.

---

## Validation

- Recorded downtime equals calculated excess time for all 38 batches (1,388 minutes in total).
- Power BI measures matched the Python results: 38 batches, 3,858 actual minutes, 2,470 standard minutes, 64.0% efficiency and 1,388 downtime minutes.
- Operator and product totals in Power BI matched the pandas summaries.

---

## Recommendations

1. Review maintenance and set-up procedures for machine adjustment and failures, starting with RB-600 and CO-2L.
2. Improve inventory planning and check material availability before each batch.
3. Standardise the batch change procedure with a changeover checklist.
4. Review how Machine adjustment is classified as an operator error.
5. Use targeted operator training rather than rankings until more data is available.
6. Record downtime for every batch and confirm that Emergency stops are being logged.

---

## Assumptions and Limitations

- Blank downtime cells were assumed to mean no downtime was recorded for that factor.
- The dataset is small (38 batches over six days) and should not be treated as evidence of long-term performance.
- Operators handled different numbers of batches and different products, so comparisons between them are not like for like.
- OR-600 has a single batch, so its results are not reliable.
- No downtime was recorded for Emergency stop, so its effect cannot be assessed.
- A batch counts as significantly delayed if it took at least twice its minimum time, which is a choice made for this analysis.
- The operator error classification comes from the supplied table and was not independently validated.

---

## Folder Contents

```
Week8_Godfrey_Miracle/
├── README.md
├── week8_analysis.ipynb
├── clean_batches.csv
├── clean_downtime.csv
├── Week8_Manufacturing_Dashboard.pbix
├── Week8_Manufacturing_Dashboard.pdf
├── Week8 Analytical Report Manufacturing Line Productivity and Downtime.pdf
├── Week8_Presentation.pptx
└── Screenshots/
    ├── page1_overview.png
    ├── page2_downtime.png
    ├── page3_operator.png
    └── page4_product.png
```

---

[Back to all projects](../README.md)

---

## Author

**Godfrey Miracle**
Data Analytics Trainee

- LinkedIn: [linkedin.com/in/miracle-godfrey-815b60225](https://www.linkedin.com/in/miracle-godfrey-815b60225/)
- GitHub: [github.com/godfreymiracle-cmd](https://github.com/godfreymiracle-cmd)

#AnalystLabAfrica
