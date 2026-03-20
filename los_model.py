import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

def train_los_model(df):
    X = df[['age','icu']]
    y = df['los_days']
    X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)
    model = RandomForestRegressor()
    model.fit(X_train,y_train)
    return model
