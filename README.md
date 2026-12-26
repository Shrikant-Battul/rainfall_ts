# Rainfall Forecasting (PRAICP-1004)
Forecasts monthly total rainfall and the heaviest single day for July 2020 to June 2021 at Changi, Singapore.

![Forecast](outputs/forecast.png)

## Data
National Environment Agency monthly data, January 1982 to June 2020 (462 months, no gaps).

## Results (MAE in mm, 4-year backtest)
| Model | Monthly total | Heaviest day |
|---|---|---|
| Month median | 56.1 | 17.0 |
| Holt-Winters | 55.5 | 18.3 |
| SARIMA | 55.4 | 18.3 |
| Random Forest | 56.7 | 17.1 |
| LSTM (range of 3 runs) | 59.0 to 68.1 | 18.3 to 20.9 |

Final models: SARIMA (total) and month median (heaviest day).
Final test on 2019-20: 88.9 and 17.2.

## Findings
- November to January are the wettest months; February is the driest.
- Complex models barely improve on a simple median.
- El Niño data did not help a 12-month forecast.
- The 10th to 90th percentile range held about 80% of months over 20 years.

## Run the web app
```
pip install -r requirements.txt
streamlit run app.py
```

## Run the notebook
Put the three rainfall CSV files in `data/`. It also needs:
```
pip install jupyter tensorflow
```
## Live app
https://rainfallts-gpqvnmztoanukpu3xz482r.streamlit.app/

## Live app
https://rainfallts-gpqvnmztoanukpu3xz482r.streamlit.app/
