import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

## print(pd.__version__)

df = pd.read_csv("Health_final.csv")

## print(df.columns)    // Excel mai jo deya hai uska dekhayega !!

## New columns banaye for easy handeling data...
df.columns = ['age', 'height_m', 'weight_kg', 'bmi', 'activity_type', 'calories_burn', 'gender', 'heart_rate']

print(df.columns)

print(df.info())


## Classification of BMI (underweight, overweight, normal, obses(Obeycity))
def bmi_category(bmi):
    if bmi<18.5:
        return 'Underwight'
    elif bmi<25:
        return 'Normal'
    elif bmi<30:
        return 'Overweight'
    else:
        return 'Obese'
df['bmi_category'] = df['bmi'].apply(bmi_category)

print(df['bmi_category'].value_counts())


## Calories by activity
df.groupby('activity_type')['calories_burn'].count().sort_values(ascending=False) ## Decending Order    


## Heart rate by activity
# print(df.groupby('activity_type')['heart_rate'].mean())
# print(df.groupby('activity_type')['heart_rate'].describe())
print(df.groupby('activity_type')['heart_rate'].agg(['mean','max','min']))


'''|----------------Knowledge-------------|
Code            it do
.mean()         Average heart rate
.max()          Highest heart rate
.min()          Lowest heart rate
.sum()          Total heart rate
.count()        Entries kitni hain
.describe()     Full statistics
'''


## Gender based analysis for BMI, Calories, Heart rate ---> activity_type
print(df.groupby('activity_type')[['bmi','calories_burn','heart_rate']].mean())


##-----------------------------VISUALIZATION-------------------------------------##


## BMI category distribution 
df['bmi_category'].value_counts().plot(kind='bar')
plt.title("BMI Category Distribution")
plt.xlabel("BMI Category")
plt.ylabel("Count")
plt.show()



## Calories Burn by activites
df.groupby('activity_type')['calories_burn'].mean().plot(kind='bar')    
plt.title("Average Calories Burn by Activity")
plt.xlabel("Activity Type")
plt.ylabel("Calories Burn")
plt.show()



## BMI and Calories visualization
plt.scatter(df['bmi'], df['calories_burn'])
plt.title("BMI vs Calories Burn")
plt.xlabel("BMI")
plt.ylabel("Calories Burn")
plt.show()



## Heart rate by Gender
df.groupby('gender')['heart_rate'].mean().plot(kind='bar')
plt.title("Average Heart Rate by Gender")
plt.show()

