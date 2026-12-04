# Remote Work Intelligence, Employee Productivity and Workplace Experience Analysis (2020–2021)

**AnalystLab Africa | Data Analytics Internship | Week 7: Remote Work Intelligence, Employee Productivity and Workplace Experience Analysis (2020–2021)**

A five-page Power BI dashboard, built from two remote working surveys (2020 and 2021), that shows remote working participation, preferences, perceived productivity, barriers and employer policies, with every percentage calculated on the correct group of respondents.

## Business problem

Organisations need to understand how remote working affects employee experience and how workplace policies can support both employees and the organisation. Preferences, perceived productivity and organisational support can differ across industries, occupations and regions, and the two surveys use different questions and reference periods.

The intended users are HR professionals and workplace strategy teams. The dashboard supports decisions about hybrid working policy, attendance expectations, employee support and where to invest in collaboration and equipment.

## Dataset

Two survey files were supplied by AnalystLab Africa:

| File | Rows | Columns |
|---|---|---|
| 2020_rws.csv | 1,507 | 73 |
| 2021_rws.csv | 1,512 | 109 |

The raw datasets are not redistributed in this repository.

Important points about the data:

- The two files are **separate samples**. Response ID is not an employee identifier and the data is not a panel, so nothing here says the same people changed their views.
- Only 7 columns have identical question text. Remote working questions were matched by meaning, and each match was checked.
- Reference periods differ (2020: "last year" and "the last 3 months"; 2021: "this year so far" and "the last 6 months"), so they are never treated as equivalent.
- All results are **self-reported**. The surveys contain no measured productivity.

## Tools

Python (pandas) in a Jupyter Notebook for data preparation, Power BI Desktop, Power Query and DAX for the dashboard.

## Data preparation

Done in the notebook, section by section, with a markdown explanation for each step:

- Inspected size, duplicate Response IDs (none in either file) and missing values.
- Found that most blanks are questions a respondent was never asked, and confirmed each pattern by cross-tabulation, so every percentage uses the people who were asked (for example 1,371 for the 2020 after-COVID preference question, 595 for the 2021 manager statements, 485 for the pay-cut question, 921 and 762 for the 2021 hybrid follow-ups).
- Removed extra spaces from column names and answers. One answer was appearing as two categories because of a trailing space.
- Matched labels across years: 7 industry names, occupation groups (2021 detailed groups reduced to 8 broad groups) and the sole-trader answer.
- Converted productivity answers to a -50 to +50 scale, and grouped remote working time into bands (None, Under half, About half, More than half).
- Handled invalid values: 3 impossible birth years in 2020 (age group left blank), and time-use rows with negative hours, values over 24 or daily totals over 24 (left out of time-use calculations only, never deleted).
- Found problems in the 2020 barrier questions (answers outside the option list, and 101, 140 and 150 respondents choosing the same barrier as most and least significant), so only the five consistent question pairs are used. Cyber security and Lack of motivation are left out of the 2020 ranking.
- Exported seven tidy tables for Power BI. Gender, household and year of birth are not exported, to avoid unnecessary demographic disclosure.

The full list of issues and decisions is in the Data-Quality Assessment.

## Data model and calculations

The `respondents` table (one row per respondent per year, linked by a key made of year and Response ID) is the centre of the model. Six tables link to it: `statements`, `barriers_2020`, `aspects_2020`, `barriers_2021`, `time_use`, `policy_2021`, plus `policy_opinions`. Filters on respondents (year, region) flow to every table.

All measures sit in one `_Measures` table. Key measures:

- **Percentages with the right denominator**, for example Preference %, Productivity %, Reported %, Remote Gap % and Agree %. Blanks are removed so unanswered respondents are never counted as "No".
- **Best-worst scores** for the 2020 barriers and aspects: (times chosen most minus times chosen least) divided by (sets shown times respondents).
- **2021 barrier measures**: Improved %, Same % and Worsened % among respondents for whom it was a barrier, and Not a Barrier % among all.
- **Average Hours** for time use, on valid rows only.

Each KPI, with its survey question, reference period and verified values, is defined in the KPI Definition Sheet.

## Dashboard pages

1. **Overview**: total respondents, respondents by year, remote work participation, preferred remote time after COVID, and industry and occupation distribution.
2. **Preferences**: reported and preferred remote time, wanted more, the same or less remote time, preferences by industry and by Metro or Regional.
3. **Productivity and Experience**: self-reported productivity, productivity by remote working, organisational support and collaboration, 2021 wellbeing statements, best and worst aspects (including work-life balance) and hours per day.
4. **Barriers**: 2020 barrier scores, times chosen most and least, barrier scores by region, and 2021 barriers that improved or worsened.
5. **Employer Policies and Hybrid Work** (2021 only): policy changes, hybrid working, required attendance, preferred hybrid frequency, required time at the workplace and views on the employer's policy.

A survey year filter and a Metro or Regional filter are kept in step on every page.
Charts built on a question asked in only one survey go blank when the other survey year is selected. This is intended: the employer policy page and the 2021 barrier chart are 2021 only, and the 2020 barrier and aspect charts are 2020 only.

## Dashboard preview

![Overview](Screenshots/01_Overview.png)
![Preferences](Screenshots/02_Preferences.png)
![Productivity and Experience](Screenshots/03_Productivity.png)
![Barriers](Screenshots/04_Barriers.png)
![Employer Policies and Hybrid Work](Screenshots/05_Policies.png)

## Key findings

1. **Remote working was widespread.** 83.4% of 2020 respondents did some remote work in the previous year, and 90.3% of 2021 respondents did some so far that year (different periods).
2. **Most want a lot of remote time, few want none.** 39.7% (2020) and 42.0% (2021) prefer more than half of their time remote, against 6.5% and 7.3% who prefer none.
3. **Many wanted more remote time than they had.** 53.7% of 2020 respondents (last year) and 34.7% of 2021 respondents (this year so far), compared within each survey.
4. **Most perceive themselves as more productive remotely.** 53.5% (2020) and 63.9% (2021), higher among those who did some remote work. This is self-reported.
5. **Social connection is the weak side.** Socialising and working relationships were the worst-rated aspects in 2020, collaboration was the top barrier, and in 2021 feeling left out or isolated was the only barrier that more respondents said worsened (30.7%) than improved (23.3%).
6. **Work-life balance and commuting were valued.** They were the best-rated aspects in 2020, and commuting and preparation time is about 1.1 hours lower on a remote day in both surveys.
7. **Policies changed and views were positive.** In 2021, 72.9% said their employer changed its policy, 50.4% said attendance is required (13.1% unsure), and 69.5% felt positive about their employer's policy.

## Recommendations

1. **Keep flexible and hybrid options available** instead of an all-or-nothing policy. Evidence: few prefer no remote work, many prefer more than half, and views of employer policies are mostly positive.
2. **Plan deliberately for connection and collaboration.** Evidence: collaboration is the top 2020 barrier, socialising scores worst, and isolation is the only 2021 barrier that worsened more than it improved.
3. **State attendance expectations clearly.** Evidence: half of 2021 respondents report a requirement and 13.1% are unsure.
4. **Fix practical barriers and review them regularly.** Evidence: tasks that cannot be done remotely and IT equipment in 2020, and the share saying collaboration and IT equipment worsened in 2021.

The full executive summary gives the evidence and how organisations could use each recommendation.

## Validation

- All seven tables loaded into Power BI were checked against Python row counts: 3,019 respondents, 42,921 statements, 18,084 barrier rows (2020), 18,084 aspect rows, 24,192 barrier rows (2021), 24,028 time-use rows and 1,512 policy rows.
- Dashboard results were checked against independent Python calculations: preferred remote time after COVID (for example None 6.5% and 7.3%, More than half 39.7% and 42.0%), self-reported productivity, wanted more or less remote time, the agreement statements, the barrier tables and the policy percentages.
- Denominators were confirmed: 1,371 and 1,512 for the after-COVID preference, 921 and 762 for the 2021 hybrid follow-ups.
- Missing responses are not counted as negative answers. An early preference measure counted the 136 unanswered 2020 respondents as answers (5.9% instead of 6.5% for the None band), and was corrected.
- Differences in question wording and reference periods are shown on the dashboard and documented in the KPI Definition Sheet.
- Year filters were validated: with the year slicer set to 2020 and to 2021, respondent counts (1,507 and 1,512) and the preference and productivity percentages matched the Python results, and the single-survey pages show only their own survey.

## Assumptions and limitations

- Results are self-reported perceptions and associations. They do not show that remote working caused any change.
- The 2020 and 2021 samples are different people, and wording and reference periods differ. Differences between them describe the samples.
- The Metro and Regional groups are not necessarily nationally representative, and the Regional group is small in 2020 (257 respondents who answered the preference question). Industries with fewer than 30 answers are not compared.
- The 2020 barrier ranking uses five of ten question pairs because of inconsistent survey columns. Cyber security and Lack of motivation are excluded.
- Time-use hours are not directly comparable across years: 2020 activities do not cover a full day, while 2021 includes Sleep and adds up to 24 hours.
- The sole-trader answer is worded slightly differently in the two surveys and was merged.

## Folder contents

```
Week7_Godfrey_Miracle/
├── README.md
├── Week7_Remote_Work_Dashboard.pbix
├── Week7_Data_Preparation.ipynb
├── Documents/
│   ├── Data_Quality_Assessment.pdf
│   ├── KPI_Definition_Sheet.pdf
│   └── Executive_Summary.pdf
└── Screenshots/
    ├── 01_Overview.png
    ├── 02_Preferences.png
    ├── 03_Productivity.png
    ├── 04_Barriers.png
    ├── 05_Policies.png
    ├── 06_Validation_2020.png
    ├── 06_Validation_2021.png
    ├── Validations.png
```

[Back to all projects](https://github.com/godfreymiracle-cmd/AnalystLab-Africa-Projects)

## Author

**Godfrey Miracle**
LinkedIn: https://www.linkedin.com/in/miracle-godfrey-815b60225/
GitHub: https://github.com/godfreymiracle-cmd

#AnalystLabAfrica
