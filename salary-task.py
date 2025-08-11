import pandas as pd
import numpy as np

df = pd.read_csv("ds_salaries.csv")

task1_result = df.groupby("job_title")["salary_in_usd"].mean().sort_values(ascending=False).reset_index()

# print(task1_result.head(1))  # Hiển thị 10 công việc có mức lương trung bình cao nhất


#task2
# task2_result = df[df['job_title'] == 'Data Scientist'].groupby("employee_residence")["salary_in_usd"].mean().sort_values(ascending=False).reset_index()

# print(task2_result.head(1))  # Hiển thị 10 địa điểm có mức lương trung bình cao nhất cho Data Scientist

df_data_scientist = df[df['job_title'] == 'Data Scientist']

avg_salary_by_country = df_data_scientist.groupby("employee_residence")["salary_in_usd"].mean()

avg_salary_sorted = avg_salary_by_country.sort_values(ascending=False)

task2_result = avg_salary_sorted.reset_index()

print(task2_result.head(1))
