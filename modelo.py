from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
def entrenar_modelo(df, algoritmo):
    X, y = df[['n']], df[f'{algoritmo}_time']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
    modelo = LinearRegression().fit(X_train, y_train)
    return X_test, y_test, modelo.predict(X_test)