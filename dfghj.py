import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler, LabelEncoder
from imblearn.over_sampling import SMOTE
from imblearn.under_sampling import RandomUnderSampler
import seaborn as sns

# 1. Медициналық деректерді жүктеу
df = pd.read_csv("medical_data.csv")

# 2. Жетпейтін мәндерді өңдеу
df["blood_pressure"].fillna(df["blood_pressure"].mean(), inplace=True)
df["glucose"].fillna(df["glucose"].median(), inplace=True)
df["heart_rate"] = df["heart_rate"].interpolate()
df.dropna(axis=1, thresh=len(df)*0.7, inplace=True)

# 3. Деректерді қалыпқа келтіру
scaler = MinMaxScaler()
df[["age", "blood_pressure", "glucose"]] = scaler.fit_transform(df[["age", "blood_pressure", "glucose"]])

scaler = StandardScaler()
df[["cholesterol", "heart_rate"]] = scaler.fit_transform(df[["cholesterol", "heart_rate"]])

# 4. Аномалияларды жою (IQR әдісі)
Q1 = df["blood_pressure"].quantile(0.25)
Q3 = df["blood_pressure"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
df = df[(df["blood_pressure"] > lower_bound) & (df["blood_pressure"] < upper_bound)]

# 5. Санаттық деректерді түрлендіру
df = pd.get_dummies(df, columns=["gender", "diagnosis"])
le = LabelEncoder()
df["diagnosis"] = le.fit_transform(df["diagnosis"])

# 6. Деректер теңгерімін сақтау (SMOTE және undersampling)
X = df.drop("diagnosis", axis=1)
y = df["diagnosis"]

X_resampled, y_resampled = SMOTE().fit_resample(X, y)
rus = RandomUnderSampler()
X_resampled, y_resampled = rus.fit_resample(X, y)

# Нәтижені тексеру
print(df.head())