from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

# ---------------- Load objects ----------------
with open("kmeans_model.pkl", "rb") as f:
    kmeans = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

with open("label_encoders.pkl", "rb") as f:
    label_encoders = pickle.load(f)

# ---------------- Mappings ----------------
cluster_mapping = {
    0: "High-Value Loyal Customers",
    1: "Value-Seeking Regular Customers",
    2: "Price-Sensitive Occasional Customers"
}

offer_mapping = {
    0: "Exclusive early access + Premium membership with free express delivery",
    1: "Festival discounts (10–15%) + Loyalty reward points",
    2: "Flash sales, coupons, and free shipping on minimum order"
}

# ---------------- App ----------------
app = FastAPI(title="Customer Clustering API")

# ---------------- Input schema ----------------
class CustomerInput(BaseModel):
    Age: int
    Gender: str
    AnnualIncome: float
    TotalSpent: float
    MonthlyPurchases: int
    AvgOrderValue: float
    AppTimeMinutes: float
    DiscountUsage: str
    PreferredShoppingTime: str

# ---------------- Endpoint ----------------
@app.post("/predict")
def predict_cluster(customer: CustomerInput):

    gender = label_encoders["Gender"].transform([customer.Gender])[0]
    discount = label_encoders["DiscountUsage"].transform([customer.DiscountUsage])[0]
    time = label_encoders["PreferredShoppingTime"].transform([customer.PreferredShoppingTime])[0]

    features = [[
        customer.Age,
        customer.AnnualIncome,
        customer.TotalSpent,
        customer.MonthlyPurchases,
        customer.AvgOrderValue,
        customer.AppTimeMinutes,
        discount
    ]]

    scaled = scaler.transform(features)
    cluster = int(kmeans.predict(scaled)[0])

    return {
        "cluster": cluster,
        "customer_segment": cluster_mapping[cluster],
        "recommended_offer": offer_mapping[cluster]
    }