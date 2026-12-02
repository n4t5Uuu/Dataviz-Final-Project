<h1 align="center">Visualizing Global Health Inequalities</h1>

<p align="center"><b>Healthcare investment and health outcomes toward SDG 3: an analysis of World Bank health data, 2000–2015.</b></p>

<p align="center">
<img alt="PYTHON 3.13" src="https://img.shields.io/badge/PYTHON-3.13-3776AB?style=flat-square&labelColor=555555&logo=python&logoColor=white">
<img alt="PANDAS 3.1.2" src="https://img.shields.io/badge/PANDAS-3.1.2-E70488?style=flat-square&labelColor=555555&logo=pandas&logoColor=white">
<img alt="NUMPY 2.5.5" src="https://img.shields.io/badge/NUMPY-2.5.5-4DABCF?style=flat-square&labelColor=555555&logo=numpy&logoColor=white">
<img alt="SCIPY 1.18.1" src="https://img.shields.io/badge/SCIPY-1.18.1-3F6FB5?style=flat-square&labelColor=555555&logo=scipy&logoColor=white">
<br>
<img alt="JUPYTER NOTEBOOKS" src="https://img.shields.io/badge/JUPYTER-NOTEBOOKS-F37626?style=flat-square&labelColor=555555&logo=jupyter&logoColor=white">
<img alt="DATA WORLD BANK HNP" src="https://img.shields.io/badge/DATA-WORLD_BANK_HNP-009FDA?style=flat-square&labelColor=555555">
<img alt="SDG 3 2000--2015" src="https://img.shields.io/badge/SDG_3-2000--2015-4C9F38?style=flat-square&labelColor=555555">
</p>

---

## About

Final project for CS ELEC 3C – Data Analysis and Visualization, College of Information and Computing Sciences, University of Santo Tomas.

**Authors:** Jorge Kollin Baltazar, Sean Gabriel Cordova, Alden Alexander Olmedo

This project uses the World Bank's World Development Indicators (Health, Nutrition and Population Statistics) for 217 economies from 2000 to 2015. It looks at how child mortality, maternal mortality, life expectancy, health spending and measles immunization changed over time, how unequal they remain across countries, and how spending and immunization relate to outcomes (SDG 3). The results are written up in a final paper. The statistics in the paper are computed in the Jupyter notebooks in `notebooks/`.

Some results from the paper, all reproduced by the notebooks:

- Median under-five mortality fell from 32.4 to 17.5 deaths per 1,000 live births (193 countries with data in both years).
- 114 of 193 countries met the SDG 3.2 target of 25 or fewer under-five deaths per 1,000 in 2015, up from 81 of 193 in 2000.
- In 2014, health spending per capita and life expectancy correlate at r = 0.807 on a log scale (n = 181).

## Folder contents

| Path | Contents |
|------|----------|
| `data/hnp_clean.csv` | Cleaned dataset used by the notebooks |
| `notebooks/` | Jupyter notebooks: one that repeats the data cleaning in Python and five that compute the statistics reported in the paper (see below) |
| `figures/` | The three EDA figures (PNG, 300 dpi), saved by notebook 01 |
| `code/hnp.py` | Small helper module the notebooks import (indicator names, loads the CSV, reshapes it, pairs two years) |
| `requirements.txt` | Python packages needed to run the notebooks |

## Data

Source: World Bank, World Development Indicators, Health Nutrition and Population Statistics, as published on Kaggle: https://www.kaggle.com/datasets/theworldbank/health-nutrition-and-population-statistics. Data licence: CC BY 4.0.

`data/hnp_clean.csv` is in long format: one row per country, indicator and year. It has 21,467 rows, 217 countries, and these columns: `Value`, `Year`, `Country Name`, `Country Code`, `Indicator Name`, `Indicator Code`.

It covers 2000–2015 and 7 indicators:

| Indicator | Code | Years |
|-----------|------|-------|
| Life expectancy at birth, total (years) | SP.DYN.LE00.IN | 2000–2014 |
| Mortality rate, infant (per 1,000 live births) | SP.DYN.IMRT.IN | 2000–2015 |
| Mortality rate, under-5 (per 1,000) | SH.DYN.MORT | 2000–2015 |
| Maternal mortality ratio (modeled estimate, per 100,000 live births) | SH.STA.MMRT | 2000–2015 |
| Health expenditure per capita (current US$) | SH.XPD.PCAP | 2000–2014 |
| Immunization, measles (% of children ages 12-23 months) | SH.IMM.MEAS | 2000–2015 |
| Population, total | SP.POP.TOTL | 2000–2015 |

Health spending and life expectancy end in 2014, so analyses using them use 2014.

Missing values are left blank, not imputed or filled in. Because the file is in long format, a missing value has no row at all, and it becomes blank (NaN) when the notebooks reshape the data.

### Data cleaning

The cleaned file used in the paper was prepared in Tableau Prep (paper, Section V.b). `notebooks/00_clean_data.ipynb` repeats the same steps in Python, so the cleaning can be reproduced without Tableau Prep. It downloads the raw data from Kaggle with `kagglehub` (internet needed) and saves `data/hnp_clean.csv`:

1. Drops the empty trailing column.
2. Keeps the seven indicators above.
3. Drops the aggregate rows (regions, income groups, World), so every row is one economy and no income-group data is used.
4. Reshapes the year columns into `Year` and `Value`, keeping 2000–2015.
5. Drops records with no value. Nothing is imputed.
6. Checks for duplicate country-indicator-year keys and saves the file.

The notebook's output has the same 21,467 rows and 217 countries as the file in `data/`, and the values agree to about 1e-9 (the Tableau Prep file is rounded slightly differently). Running the notebook overwrites `data/hnp_clean.csv`.

## Notebooks

| Notebook | Covers | Paper section |
|----------|--------|---------------|
| `00_clean_data.ipynb` | Python version of the data cleaning (the paper used Tableau Prep) | V.b |
| `01_data_overview.ipynb` | Size and keys of the dataset, descriptive statistics, reporting coverage, and the three EDA figures | V.c |
| `02_rq1_trends.ipynb` | RQ1: change from 2000 to 2015 in each indicator, population-weighted averages | VI.a |
| `03_rq2_inequality.ipynb` | RQ2: spread of under-five mortality, mortality bands, SDG thresholds | VI.b |
| `04_rq3_spending.ipynb` | RQ3: health spending vs. outcomes in 2014, log fit and residuals | VI.c |
| `05_rq4_measles.ipynb` | RQ4: measles coverage vs. under-five mortality, partial correlation | VI.d |

Notebooks 01 to 05 read `data/hnp_clean.csv`. Notebook 00 can recreate it. The saved outputs are included, so you can read the results on GitHub without running anything.

## How to reproduce the statistics

You need Python 3 and Git.

1. Clone the repository and enter it:

   ```
   git clone https://github.com/n4t5Uuu/Dataviz-Final-Project.git
   cd Dataviz-Final-Project
   ```

2. Create and activate a virtual environment:

   ```
   python -m venv .venv
   ```

   - Windows (PowerShell): `.venv\Scripts\Activate.ps1`
   - Windows (Command Prompt): `.venv\Scripts\activate.bat`
   - macOS / Linux: `source .venv/bin/activate`

3. Install the packages:

   ```
   pip install -r requirements.txt
   ```

4. Run the analysis notebooks (01 to 05). Either open them in Jupyter:

   ```
   jupyter notebook notebooks/
   ```

   or run them from the command line:

   ```
   cd notebooks
   jupyter nbconvert --to notebook --execute --inplace 0[1-5]*.ipynb
   ```

   In VS Code, open a notebook and select the `.venv` kernel.

5. Optional: to recreate `data/hnp_clean.csv` from the raw Kaggle data, run notebook 00 first (`jupyter nbconvert --to notebook --execute --inplace 00_clean_data.ipynb`). This overwrites the file in `data/`.

The notebooks read `data/hnp_clean.csv` through `code/hnp.py`. Keep the folder layout as it is.

Some figures you should see:

- `01_data_overview`: 21,467 rows, 217 countries, 0 duplicate keys
- `02_rq1_trends`: under-five mortality median 32.4 → 17.5 (193 countries)
- `03_rq2_inequality`: under-five mortality at 25 or fewer deaths per 1,000: 81 / 193 in 2000, 114 / 193 in 2015
- `04_rq3_spending`: life expectancy vs. log spending, r = 0.807, n = 181
- `05_rq4_measles`: measles coverage vs. under-five mortality, r = -0.611, n = 192

## AI assistance

AI assistance was used in this project and is disclosed in the paper.
