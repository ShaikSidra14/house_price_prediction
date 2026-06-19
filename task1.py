import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("train.csv")

# Select features and target
X = data[['GrLivArea', 'BedroomAbvGr', 'FullBath']]
y = data['SalePrice']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Display model accuracy
score = model.score(X_test, y_test)
print("Model Score:", score)

# Get user input
area = float(input("Enter living area (square feet): "))
bedrooms = int(input("Enter number of bedrooms: "))
bathrooms = int(input("Enter number of bathrooms: "))

# Create input data
new_house = pd.DataFrame(
    [[area, bedrooms, bathrooms]],
    columns=['GrLivArea', 'BedroomAbvGr', 'FullBath']
)

# Predict house price
predicted_price = model.predict(new_house)

print("Predicted House Price: $", round(predicted_price[0], 2))