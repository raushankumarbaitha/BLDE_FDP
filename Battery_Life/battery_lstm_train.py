import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from tensorflow.keras.losses import MeanSquaredError

data = pd.read_csv("battery_dataset.csv")

features = data[['Capacity', 'Temperature', 'Charge_Rate']].values

scaler = MinMaxScaler()
features_scaled = scaler.fit_transform(features)

X, y = [], []
window = 10

for i in range(window, len(features_scaled)):
    X.append(features_scaled[i-window:i])
    y.append(features_scaled[i][0])

X = np.array(X)
y = np.array(y)

split = int(0.8 * len(X))
X_train, y_train = X[:split], y[:split]

model = Sequential()
model.add(LSTM(64, return_sequences=True, input_shape=(window, 3)))
model.add(LSTM(64))
model.add(Dense(1))

model.compile(
    optimizer="adam",
    loss=MeanSquaredError()
)

model.fit(X_train, y_train, epochs=20, batch_size=16)

model.save("battery_lstm_model.h5")

print("✅ Model trained and saved successfully")