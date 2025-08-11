import pandas as pd
import matplotlib.pyplot as plt 
from tabulate import tabulate
import seaborn as sns

from sklearn import neighbors,datasets,preprocessing
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier


df = pd.read_csv("diabetes.csv", header=0)
# print(tabulate(df, headers='keys', tablefmt='psql'))

df.dropna(inplace=True)

# sns.histplot(data=df['Age'], kde=True)
# plt.title("Age Distribution of Patients")
# plt.xlabel("Age", fontsize=30)
# plt.ylabel("Count", fontsize=30)
# plt.show()

# mean_age = df[df['Outcome'] == 1]['Age'].mean()
# print(f"Mean age of patients with diabetes: {mean_age:.2f}")
X_features = df[['Pregnancies','Glucose','BloodPressure','SkinThickness','Insulin','BMI','DiabetesPedigreeFunction','Age']][:int(len(df)*0.9)]
Y_output = df['Outcome'][:int(len(df)*0.9)]

X_test = df[['Pregnancies','Glucose','BloodPressure','SkinThickness','Insulin','BMI','DiabetesPedigreeFunction','Age']][int(len(df)*0.9):]
Y_test = df['Outcome'][int(len(df)*0.9):]

scaler = StandardScaler()
X_features = scaler.fit_transform(X_features)
X_test = scaler.transform(X_test)

knn = KNeighborsClassifier(n_neighbors=9)

#huan luyen knn = training set
knn.fit(X= X_features, y= Y_output)

Y_prediction = knn.predict(X_test)
accuracy = accuracy_score(y_true = Y_test, y_pred= Y_prediction)
print(accuracy)
