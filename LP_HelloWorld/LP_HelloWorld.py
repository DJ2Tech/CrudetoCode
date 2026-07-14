from pulp import *

# ----------------------------
# Simple Refinery LP Model
# ----------------------------

model = LpProblem("Simple_Refinery", LpMaximize)

# Decision Variables
crude = LpVariable("Crude_Processed", lowBound=0)

gasoline = LpVariable("Gasoline", lowBound=0)
diesel = LpVariable("Diesel", lowBound=0)
kerosene = LpVariable("Kerosene", lowBound=0)
fuel_oil = LpVariable("Fuel_Oil", lowBound=0)

# ----------------------------
# Economic Data ($/bbl)
# ----------------------------

crude_cost = 55

gasoline_price = 95
diesel_price = 85
kerosene_price = 80
fuel_oil_price = 50

# ----------------------------
# Objective Function
# Maximize Net Profit
# ----------------------------

model += (
    gasoline_price * gasoline +
    diesel_price * diesel +
    kerosene_price * kerosene +
    fuel_oil_price * fuel_oil -
    crude_cost * crude
)

# ----------------------------
# Process Yield Constraints
# (Simple fixed yields)
# ----------------------------

model += gasoline <= 0.40 * crude
model += diesel <= 0.30 * crude
model += kerosene <= 0.15 * crude
model += fuel_oil <= 0.15 * crude


# Refinery Capacity


model += crude <= 100

# ----------------------------
# Market Demand Constraints
# ----------------------------

model += gasoline <= 35
model += diesel >= 20
model += kerosene >= 10

# ----------------------------
# Product Balance
# ----------------------------

model += (
    gasoline +
    diesel +
    kerosene +
    fuel_oil
    <= crude
)

# ----------------------------
# Solve
# ----------------------------

model.solve()

print(f"Status: {LpStatus[model.status]}")

print("\nOptimal Production Plan")
print("-" * 30)

print(f"Crude     : {crude.varValue:.1f} bbl")
print(f"Gasoline  : {gasoline.varValue:.1f} bbl")
print(f"Diesel    : {diesel.varValue:.1f} bbl")
print(f"Kerosene  : {kerosene.varValue:.1f} bbl")
print(f"Fuel Oil  : {fuel_oil.varValue:.1f} bbl")

print(f"\nMaximum Profit = ${value(model.objective):,.2f}")
