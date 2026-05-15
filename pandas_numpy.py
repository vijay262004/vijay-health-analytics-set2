
# Import Libraries
import numpy as np
import pandas as pd
print("===== NUMPY SECTION =====")

# 1. Create NumPy Arrays

ages = np.array([20, 25, 30, 35, 40])
print("\nOriginal Array:")
print(ages)

# 2. Array Operations

print(ages + 5)
print(ages - 2)
print(ages * 2)
print(ages / 2)

# 3. Statistical Functions

print(np.mean(ages))
print(np.std(ages))
print(np.max(ages))
print(np.min(ages))
print(np.sum(ages))

# 4. NumPy vs Python List

list1 = [1, 2, 3]
list2 = [4, 5, 6]

print("\nPython List Addition:")
print(list1 + list2)

arr1 = np.array(list1)
arr2 = np.array(list2)

print("\nNumPy Array Addition:")
print(arr1 + arr2)

# 5. 2D Arrays

arr_2d = np.array([[1, 2, 3],[4, 5, 6]])

print("\n2D Array:")
print(arr_2d)

# 6. Broadcasting

print("\nBroadcasting (+10):")
print(arr_2d + 10)

# 7. Axis Operations

print("\nSum Along Columns (axis=0):")
print(np.sum(arr_2d, axis=0))

print("\nSum Along Rows (axis=1):")
print(np.sum(arr_2d, axis=1))

# 8. Reshape Arrays

reshape_array = np.array([1, 2, 3, 4, 5, 6])

reshaped = reshape_array.reshape(2, 3)

print("\nReshaped Array (2x3):")
print(reshaped)

# 9. Random Normal Distribution

patient_ages = np.random.normal(30, 5, 10)

print("\nRandom Patient Ages:")
print(patient_ages)

print("\nAverage Patient Age:")
print(patient_ages.mean())

# 10. Healthcare Temperature Example

temps = np.array([98.4, 99.1, 100.2, 97.9])

print("\nPatient Temperatures:")
print(temps)

print("\nAverage Temperature:")
print(np.mean(temps))

print("\nHighest Temperature:")
print(np.max(temps))

# PANDAS SECTION

print("\n\n===== PANDAS SECTION =====")

# 11. Create DataFrame

df = pd.DataFrame({
    'Patient': ['Vijay', 'Kumar', 'Ravi'],
    'Age': [20, 30, 25],
    'BMI': [22.5, 24.0, np.nan],
    'Department': ['Cardiology', 'Neurology', 'Cardiology']
})

print("\nOriginal DataFrame:")
print(df)

# 12. Data Cleaning - fillna()

df = df.fillna(0)

print("\nCleaned DataFrame:")
print(df)

# 13. DataFrame Information

print("\nData Types:")
print(df.dtypes)

print("\nShape of DataFrame:")
print(df.shape)

# 14. Select Columns

print("\nPatient Names:")
print(df['Patient'])

print("\nBMI Column:")
print(df['BMI'])

# 15. Mean BMI

print("\nAverage BMI:")
print(df['BMI'].mean())

# 16. GroupBy Example

print("\nAverage BMI by Department:")
print(df.groupby('Department')['BMI'].mean())

# 17. Convert Column to NumPy Array

age_array = np.array(df['Age'])

print("\nAge NumPy Array:")
print(age_array)

print("\nAverage Age:")
print(age_array.mean())

# 18. Add New Column

df['Age After 5 Years'] = df['Age'] + 5

print("\nDataFrame with New Column:")
print(df)

# 19. Sorting Data

sorted_df = df.sort_values(by='Age')
print("\nSorted by Age:")
print(sorted_df)

# 20. Filtering Data

print("\nPatients Age > 22:")
print(df[df['Age'] > 22])

# 21. Export CSV File

df.to_csv('patient_data.csv', index=False)
print("\nCSV File Saved Successfully")
