# Global Population Growth Dashboard

## Overview
This project analyzes global population data spanning over five decades (1970–2022) 
to uncover trends in population growth, regional distribution, and density across 
20+ countries. It demonstrates a full data analyst workflow: taking raw, unclean data 
through cleaning, exploratory analysis, and finally into an interactive Power BI dashboard.

## Tools Used
- **Python (Pandas, NumPy)** — data cleaning and transformation
- **Matplotlib / Seaborn** — exploratory data visualizations
- **Power BI** — interactive dashboard with maps, trend lines, and filters

## Process
1. **Data Cleaning (Python)** — Handled missing values, removed duplicate records, 
   standardized inconsistent country names/text, corrected data types.
2. **Exploratory Data Analysis (Python)** — Summary statistics, top/fastest-growing 
   countries, % population growth from 1970–2022.
3. **Data Reshaping (Python)** — Converted wide-format yearly columns into long 
   format for accurate time-series charting.
4. **Power BI Dashboard** — Built an interactive dashboard containing:
   - A **world map** showing population by country (bubble size = population)
   - A **bar chart** ranking the top 10 most populous countries
   - A **multi-country line chart** showing population growth from 1970 to 2022
   - A **continent slicer** to filter all visuals interactively by region

## Power BI Dashboard

![Dashboard Screenshot](dashboard_screenshot.jpg)

The dashboard allows users to filter by continent and instantly see how the map, 
rankings, and growth trends update — turning static analysis into an explorable tool.

**Dashboard file:** `population_dashboard.pbix` (open in Power BI Desktop to interact with it)

## Key Insights
- Asia accounts for the largest share of total population among the countries analyzed.
- China and India remain the two most populous countries by a wide margin.
- African nations (DR Congo, Nigeria, Ethiopia) show the fastest population 
  growth rates in the dataset.
- Bangladesh has the highest population density among the countries studied.

## How to Run
1. Clone this repository
2. Install dependencies: `pip install pandas numpy matplotlib seaborn`
3. Run `population_analysis.py` to clean the raw data and generate EDA insights
4. Run `reshape_for_powerbi.py` to prepare data for the trend line chart
5. Open `population_dashboard.pbix` in Power BI Desktop to view/interact with the dashboard