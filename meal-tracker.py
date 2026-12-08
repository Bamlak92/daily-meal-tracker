import pandas as pd
import numpy as np
from numpy.ma.extras import average

foods = pd.read_csv("foods.csv")
meal = pd.read_csv("meal_log.csv")
combined = meal.merge(foods, on="food")
combined["total_calories"] = combined["calories"] * combined["servings"]
daily_totals = combined.groupby("date").total_calories.sum()
specific_date =combined.loc[combined.date == "2026-12-01" ]
#print(specific_date)
#print(meal.head())
#print(combined.head())
#print(combined.shape)
#print(daily_totals)
target_calories = 2000
def label_day(total_calories):
    if total_calories > target_calories:
        return "over"
    elif total_calories == target_calories:
        return "on target"
    else:
        return "under"
daily_labels = daily_totals.apply(label_day)
#print(daily_labels)
average_calories = np.mean(daily_totals)

standard = np.std(daily_totals)


day_check =np.where(daily_totals > target_calories,"over", "under")
#print(day_check)
day_check_series = pd.Series(data = day_check, index=daily_totals.index)
#print(day_check_series)
daily_summary = pd.DataFrame({"daily progress" : daily_totals,
                "daily_label":daily_labels,
                "numpy_flag":day_check_series              })
print("WEEKLY MEAL SUMMARY")
print(daily_summary)
print("The std deviation", standard)
print("The average calories: ", average_calories)