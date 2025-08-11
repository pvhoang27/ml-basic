import pandas as pd
import matplotlib.pyplot as plt
from tabulate import tabulate
import seaborn as sns


#đọc dữ liệu
df = pd.read_csv("train.csv", header=0)

df = df[['PassengerId', 'Survived', 'Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare']]
df.dropna(inplace=True)


#ghep attribute
df['num_family_members'] = df['SibSp'] + df['Parch']
df.drop(['SibSp', 'Parch'], axis=1, inplace=True)


#Convert
df['Sex'] = df['Sex'].map({'male': 0, 'female': 1})
print(tabulate(df, headers='keys', tablefmt='psql'))

#visualization

sns.histplot(data =df['Fare'], kde = True)
plt.title("Ticket price of Passengers ")
plt.xlabel("Fare", fontsize=30)
plt.ylabel('Count', fontsize=30)
plt.show()