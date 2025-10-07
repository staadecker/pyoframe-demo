import pandas as pd
import pyoframe as pf

foods = pd.read_csv("foods.csv")
min_nutrients = pd.read_csv("min_nutrients.csv")

nutrients = foods.drop(columns=["Unit", "1939 price (cents)"]).melt(
    var_name="Nutrient", id_vars=["Commodity"]
)

m = pf.Model()

m.Quantity = pf.Variable(nutrients.Commodity.drop_duplicates(), lb=0)

m.con_min_nutrients = (m.Quantity * nutrients).sum_by("Nutrient") >= min_nutrients

m.minimize = (m.Quantity * foods[["Commodity", "1939 price (cents)"]]).sum()
m.optimize()

m.Quantity.solution.write_csv("solution.csv")

print(f"Cost of subsistence in 1939: {round(m.objective.value)} ￠ / day")