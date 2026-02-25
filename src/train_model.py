from sklearn.ensemble import RandomForestRegressor
def train(X, y):
    model = RandomForestRegressor()
    model.fit(X, y)
    return model