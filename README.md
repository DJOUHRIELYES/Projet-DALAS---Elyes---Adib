# Used Car Price Prediction

**Group members:** Elyes DJOUHRI and Adib KAGHOUCHE  
**Group:** Wednesday Morning (DALAS_EN-2)  
**GitHub repository:** https://github.com/DJOUHRIELYES/Projet-DALAS---Elyes---Adib

## Research question
*Which vehicle characteristics best explain car prices, and to what extent can prices be predicted based on these characteristics?*

We clean four Kaggle datasets, measure which columns matter, compare seven regression methods, and group similar cars with three clustering methods.

## What to read
1. **Visual report**: open `Visual_report_DJOUHRI-Elyes_KAGHOUCHE-Adib.html` in a web browser (double-click, no installation). The PDF with the same name is the print version.
2. **Technical report**: `Technical_report_DJOUHRI-Elyes_KAGHOUCHE-Adib.pdf` explains the data preparation, the parameters and our technical choices.

## Content of the folder
| File | Content |
|---|---|
| `Visual_report_DJOUHRI-Elyes_KAGHOUCHE-Adib.html` / `.pdf` | visual report, interactive page and print version |
| `Technical_report_DJOUHRI-Elyes_KAGHOUCHE-Adib.pdf` | technical report |
| `First_assignment_DJOUHRI-Elyes_KAGHOUCHE-Adib.pdf` | first report (research question and work plan) |
| `00_first_exploration.ipynb` | first look at the four datasets, replaced by notebook 01 |
| `01_preparation.ipynb` | cleaning, conversion to euros and kilometres, merge, train/test split |
| `02_column_importance.ipynb` | which columns influence the price, comparison of our two approaches |
| `03_method_comparison.ipynb` | seven regression methods, cross-validation, stability, score by country |
| `04_all_columns.ipynb` | same model with all the original columns, unchanged |
| `05_clustering.ipynb` | groups of similar cars: k-means, hierarchical (Ward) and DBSCAN |
| `06_report_figures.ipynb` | figures and numbers of the visual report, model of the price calculator, extra checks quoted in the technical report |
| `dalas_utils.py` | small functions shared by the notebooks |
| `requirements.txt` | Python libraries |
| `used_cars.csv`, `car_price_dataset.csv`, `honda_car_selling.csv`, `CarsData.csv` | the four original datasets |
| `data/` | cleaned datasets and results, written by notebooks 01 to 06 (`technical_checks.csv`: numbers quoted only in the technical report) |
| `figures/` | figures of the visual report, written by notebook 06 |

## How to run the project
Python 3.11 or later:
```
pip install -r requirements.txt
```
Then run the notebooks in this order. Times are approximate and depend on the computer:

| Order | Notebook | Time |
|---|---|---|
| 0 | `00_first_exploration.ipynb` (optional) | a few seconds |
| 1 | `01_preparation.ipynb` | a few seconds |
| 2 | `02_column_importance.ipynb` | 3 to 8 min |
| 3 | `03_method_comparison.ipynb` | about 8 min |
| 4 | `04_all_columns.ipynb` | less than 1 min |
| 5 | `05_clustering.ipynb` | 1 to 3 min |
| 6 | `06_report_figures.ipynb` | less than 1 min |

The results are already saved in the notebooks and in `data/`, so it is not necessary to run them again to read the project.

## Data sources (Kaggle)
| Name | File | Market | Source |
|---|---|---|---|
| bd1 | `used_cars.csv` | United States | https://www.kaggle.com/datasets/taeefnajib/used-car-price-prediction-dataset |
| bd2 | `car_price_dataset.csv` | none (synthetic) | https://www.kaggle.com/datasets/sukhmandeepsinghbrar/car-price-prediction-dataset |
| bd3 | `honda_car_selling.csv` | India (Honda only) | https://www.kaggle.com/code/themrityunjaypathak/car-price-prediction |
| bd4 | `CarsData.csv` | United Kingdom | https://www.kaggle.com/datasets/meruvulikith/90000-cars-data-from-1970-to-2024 |

`bd_merged` is the merge of the three real datasets: bd1, bd3 and bd4.

**Note on bd2:** this dataset is synthetic. Its price is an exact formula of age, mileage, engine size, fuel and transmission (shown in notebook 01). We keep it as an exercise, but it is not part of the merged dataset and we draw no conclusion about the car market from it.
