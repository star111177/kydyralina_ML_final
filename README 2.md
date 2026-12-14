# MOP 3231 Machine Learning (Python) — Final exam, 14 December 2026

Narxoz University, School of Digital Technologies, fall semester 2026-2027.
120 minutes, 100 points: practical part (Tasks 1–3, 60 points) and theoretical part (Tasks 4–7, 40 points: 20 multiple-choice
questions; type the letters into the `answers` cell of the notebook).

## Start (first 5 minutes)

1. Download this repository as a ZIP (**Code → Download ZIP**) and unzip it **inside** your private
   repository folder `lastname_ML_final`.
2. Close the browser.
3. In the unzipped folder run `python check_environment.py`. It must end with `Environment OK.`
4. Open `final_exam.ipynb` in Jupyter, write your name and group, and start.

## Rules

- Work only in `final_exam.ipynb`, on your own laptop.
- Allowed: Jupyter, numpy, pandas, matplotlib, scikit-learn (and SciPy, which comes with it) and their
  built-in documentation
  (`help()`, docstrings). Nothing may be installed during the exam.
- The internet is prohibited, except GitHub (download at the start, push at the end) and Canvas (submit the URL).
- AI assistants (including editor plug-ins), messengers, personal notes and external files are prohibited.

## Submit (last 5 minutes)

Restart the kernel and run all cells, save, then from your repository folder:

```bash
git add .
git commit -m "Final exam"
git push
git rev-parse HEAD
```

Submit `https://github.com/<your-account>/lastname_ML_final/commit/<hash from the last command>` in the Canvas
"Final Exam" assignment. `unreal-kz` must be a collaborator of your repository, otherwise the work cannot be read.

## Data

| File | Rows × columns | Notes |
|---|---|---|
| `data/auto_mpg.csv` | 398 × 9 | target `mpg`; `origin`: 1 = USA, 2 = Europe, 3 = Japan; `car_name` is the model name |
| `data/wine_quality_red.csv` | 1599 × 12 | physicochemical measurements of red wines and a `quality` score |
| `data/seeds.csv` | 210 × 8 | seven measurements of wheat kernels and the `variety` (1, 2, 3) |

All three data sets come from the UCI Machine Learning Repository under CC BY 4.0, converted here to CSV:

- Quinlan, R. (1993). Auto MPG [Dataset]. https://doi.org/10.24432/C5859H
- Cortez, P., Cerdeira, A., Almeida, F., Matos, T., & Reis, J. (2009). Wine Quality [Dataset]. https://doi.org/10.24432/C56S3T
- Charytanowicz, M., Niewczas, J., Kulczycki, P., Kowalski, P., & Lukasik, S. (2010). Seeds [Dataset]. https://doi.org/10.24432/C5H30K
