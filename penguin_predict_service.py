import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

def predict_penguin_single(penguin, dv, model):

    #Dado que los datos los tenemos estadarizados en el modelo de prediccion, hay que estandarizarlos aquí también
    scaler = StandardScaler()
    
    #Definir las columnas categóricas y numéricas en el mismo orden que el modelo de predicción
    categorical = ['island', 'sex']
    numerical = ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm','body_mass_g']

    #Tenemos que tener el mismo tipo de dato que el modelo de predicción, ya que el json lo pasa todo a string
    df_penguin = pd.DataFrame([penguin])

    #Convertimos los tipos de datos a los del modelo de predicción
    df_penguin[numerical] = df_penguin[numerical].astype(float)
    df_penguin[categorical] = df_penguin[categorical].astype(str)

    #Solucion de problema que habia que habia entranado los modelos de predicción con todo en el DicVectorizer, ahora van por separado como decia los apuntes.
    
    #Escalamos los valores numéricos 
    numerical_scaled = scaler.fit_transform(df_penguin[numerical])

    val_dict = df_penguin[categorical].to_dict(orient='records')
    #Vectorizamos los datos categóricos
    categorical_vectorize = dv.transform(val_dict)

    #Unimos los datos numéricos y categóricos
    penguin_predict = np.hstack((numerical_scaled, categorical_vectorize))
    #Realizamos la predicción
    y_pred = model.predict(penguin_predict)

    return y_pred[0]