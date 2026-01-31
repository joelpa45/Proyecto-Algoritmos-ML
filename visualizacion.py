import plotly.express as px
import plotly.io as pio
def generar_grafico_html(X_test, y_test, y_pred, algoritmo):
    fig = px.scatter(x=X_test['n'], y=y_test, title=f'Predicción {algoritmo}')
    fig.add_scatter(x=X_test['n'], y=y_pred, mode='lines', name='Predicción')
    return pio.to_html(fig, full_html=False)