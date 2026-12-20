# deloitte-data-analytics-forage
#TABLUE DASHBOARD LINK:-
  https://public.tableau.com/views/Deloitte_2_17977738625400/Sheet1?:language=en-                                                            US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link
  
# Deloitte Australia — Data Analytics Job Simulation (Forage)

I just completed Deloitte Australia's Data Analytics Job Simulation on Forage. In the simulation I:
- Completed a Deloitte job simulation involving data analysis and forensic technology
- Created a data dashboard using Tableau
- Used Excel to classify data and draw business conclusions

## Task: Forensic Technology — Gender Pay Equality Audit (Daikibo Industrials)
Investigated employee compensation equality scores across factories and job roles (`-100` to `+100`, where `0` is ideal) and classified each role into three bands:

- **Fair:** `-10` to `+10` (inclusive)
- **Unfair:** `-20` to `-11`, or `+11` to `+20`
- **Highly Discriminative:** `< -20` or `> +20`

### Key Findings (37 Factory-Role Records)
- **Fair:** 19
- **Unfair:** 11
- **Highly Discriminative:** 7
- **Factory averages:** Daikibo Berlin (`-5.50`, 0 highly discriminative), Daikibo Shenzhen (`-10.00`, 1), Daikibo Factory Seiko (`-12.60`, 3), Daikibo Factory Meiyo (`-14.36`, 3).
- Scores skew negative across almost all roles, with leadership and management bands showing the heaviest pay gaps.

## Dashboard & Files
- **Tableau Dashboard:** `visuals/dashboard.png` *(add your Tableau Public link here after publishing)*
- **Python Script:** `equality_analysis.py`
- **Datasets:** `data/Task 5 Equality Table.xlsx` (input) and `data/Task_5_Equality_Table_Completed.xlsx` (formula-classified output)
