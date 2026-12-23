# Data Visualization - Car Mileage

CodeAlpha Data Analytics Internship

Charts made with Matplotlib and Seaborn using the Auto MPG data (cars from 1970 to 1982) from the seaborn-data repository. Rows with missing values are removed.

## Story
- Average mileage went up from 17.7 mpg in 1970 to 32 mpg in 1982, with some ups and downs.
- Cars from Japan (30.5) and Europe (27.6) gave better mileage than cars from the USA (20.0).
- Heavier cars have lower mileage (correlation -0.83).
- Most cars in the data have 4 cylinders.

![mileage by year](charts/mpg_by_year.png)
![weight vs mileage](charts/weight_vs_mpg.png)

## Run
    pip install -r requirements.txt
    python visualize.py
