import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

#Data Setup
data = {'Hours_Studied': [1, 2, 4, 5, 6],
        'Exam_Score': [55, 60, 75, 80, 90]}
df = pd.DataFrame(data)

#Data Visualization
plt.scatter(df['Hours_Studied'], df['Exam_Score'], color='blue')
plt.title('Study Hours vs Exam Score')
plt.xlabel('Hours Studied')
plt.ylabel('Exam Score')
plt.grid(True)
plt.show()

#Train Linear Regression Model
X = df[['Hours_Studied']]  # input feature must be 2D
y = df['Exam_Score']

model = LinearRegression()
model.fit(X, y)

#Make a Prediction
hours = np.array([[7]])
predicted_score = model.predict(hours)

#Print the Prediction
print(f"Predicted Exam Score for 7 hours of study: {predicted_score[0]:.2f}")
