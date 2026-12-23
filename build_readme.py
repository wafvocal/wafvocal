"""Writes README.md for the GitHub profile. Images come from the portfolio site (readme/), which regenerates them
nightly, so the heatmap stays current. Run: python build_readme.py [--local] (local: point images at a preview folder)."""
import sys
BASE = "readme/" if "--local" in sys.argv else "https://wafvocal.github.io/readme/"
SITE = "https://wafvocal.github.io"
def pic(name, alt, width=None, href=None):
    w = f' width="{width}"' if width else ""
    img = (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{BASE}{name}-dark.svg">'
           f'<img alt="{alt}" src="{BASE}{name}-light.svg"{w}></picture>')
    return f'<a href="{href}">{img}</a>' if href else img
def badge(label, color, logo=None, href=None, text_color="white"):
    lg = f"&logo={logo}&logoColor={text_color}" if logo else ""
    img = f'<img alt="{label}" src="https://img.shields.io/badge/{label.replace(" ", "%20").replace("-", "--")}-{color}?style=for-the-badge{lg}">'
    return f'<a href="{href}">{img}</a>' if href else img
def tool(name, logo=None):
    lg = f"&logo={logo}&logoColor=white" if logo else ""
    return f'<img alt="{name}" src="https://img.shields.io/badge/{name.replace(" ", "%20").replace("-", "--")}-1a1b1d?style=flat-square{lg}">'
CARDS = [("deadlock-playstyles", "Ranked match playstyles: Fighters win 3.4 points more often than their hero's average"),
         ("wikipedia-routes", "Wikipedia traffic routes: article links grew from 24% to 36% of arrivals"),
         ("coursera-recommender", "Coursera recommender: the best model reaches 2.2 times the popular list's hit rate"),
         ("ph-address-intelligence", "Philippine address intelligence: province names read as towns cause 90% of wrong towns"),
         ("pokemon-team-performance", "Pokélytics: 62% test accuracy"),
         ("reddit-bridges", "Reddit network: a 12.3% minority of users connects the communities")]
CODE = {"deadlock-playstyles": "BDCC-Final-Project", "wikipedia-routes": "BDCC-Lab-2", "coursera-recommender": "coursera-next-course-recommender",
        "ph-address-intelligence": "ph-address-intelligence", "pokemon-team-performance": "Data-Colloquium-LT-8", "reddit-bridges": "Accesslab_MiniProject_Alcantara-Vocal"}
rows = []
for i in range(0, 6, 2):
    cells = "".join(f'<td width="50%">{pic("card-" + s, a, "100%", f"{SITE}/work/{s}.html")}<br><sub><a href="https://github.com/wafvocal/{CODE[s]}">Code</a></sub></td>' for s, a in CARDS[i:i + 2])
    rows.append(f"<tr>{cells}</tr>")
G = "●"
md = f"""{pic("header", "Kumusta, this is Welch Allyn Vocal, data science and business administration student", "100%", SITE)}

<p align="center">
{pic("rule", "")}
{pic("btn-portfolio", "Portfolio", None, SITE)}
{pic("btn-resume", "Résumé PDF", None, SITE + "/resume.pdf")}
{pic("btn-linkedin", "LinkedIn", None, "https://www.linkedin.com/in/wvocal")}
{pic("btn-email", "Email", None, "mailto:vocalwelchallyn@gmail.com")}
{pic("rule", "")}
</p>

| Now | Studying | Based in |
|---|---|---|
| Data Science Intern, Converge ICT | Year 3 of 4, Asian Institute of Management and University of Houston | Makati City, Philippines |

## Projects

Each card links to its case study.

<table>
{chr(10).join(rows)}
</table>

## Experience

**Data Science Intern, Converge ICT Solutions** · Sep 2026 to present
Automated address cleanup for a Salesforce CRM migration in Python and PySpark: 95 to 99% fill accuracy across 4M+ records, backed by 388 regression tests, and 100+ workdays of manual work removed.

**Data Management and Content Migration Intern, Novo Nordisk** · Jun to Aug 2025
1M+ rows reconciled across 10 Excel databases, and a Power BI coaching dashboard for 20+ users, including all 18 regional sales managers.

<details>
<summary><b>Leadership and volunteering</b></summary>

- **Associate Editor, AIM Visionary** (Jan 2025 to Jan 2026): copyedited 50+ articles for a 20-writer team and redesigned the editorial workflow, which cut turnaround by 25%.
- **Spiels and Content Committee Head, AIM Photography Club** (Jan 2025 to Jan 2026): led the 5-member team that set the content structure of rewindbsdsba.com.
- **Student Volunteer, YMCA Makati NSTP 2** (Mar to Apr 2026): planned a career-camp debate activity and rewrote it as a reusable module.

</details>

## Skills, and where each was used

Each block is one internship, project or role that used the skill. The same matrix is on the [portfolio]({SITE}/#skills).

{pic("skills", "Pieces of work behind each skill: data quality 3, data engineering 4, machine learning 4, analytics and BI 3, network analysis 1, writing 9", "100%", SITE + "/#skills")}

## Build log

Each tower is a day of contributions from the last year, beside the languages and kinds of activity. The day-by-day log is on the [portfolio]({SITE}/#activity).

<picture><source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/profile-dark.svg"><img alt="The last year of contributions as 3D towers, with language and activity panels" src="profile-3d-contrib/profile-light.svg" width="100%"></picture>

## Tools

{" ".join([tool("Python", "python"), tool("PySpark", "apachespark"), tool("Spark SQL", "apachespark"), tool("Polars", "polars"), tool("AWS EMR and S3", "amazonwebservices"), tool("XGBoost"), tool("Power BI", "powerbi"), tool("Excel"), tool("pytest", "pytest"), tool("scikit-learn", "scikitlearn"), tool("pandas", "pandas"), tool("GitHub Actions", "githubactions")])}<br>
{" ".join([tool("Claude", "claude"), tool("ChatGPT", "openai")])}
"""
md += f'\n<br>\n\n<p align="center">{pic("stats", "Contributions in the last 12 months, active days, repositories and the last commit, from the Build log", None, SITE + "/#activity")}</p>\n'
md += '\n<br>\n\n<p align="center"><img alt="Profile views" src="https://komarev.com/ghpvc/?username=wafvocal&label=Profile%20views&color=1b64be&style=flat-square"></p>\n'
open("README.md", "w", encoding="utf-8").write(md)
print("README.md written")
