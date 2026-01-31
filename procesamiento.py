import pandas as pd
class ArchivoInvalidoError(Exception): pass
def cargar_y_preprocesar(archivo_csv):
    df = pd.read_csv(archivo_csv)
    if 'n' not in df.columns: raise ArchivoInvalidoError("Faltan columnas")
    df = df.dropna()
    return df