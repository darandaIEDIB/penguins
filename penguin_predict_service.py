import pandas as pd
from sklearn.preprocessing import StandardScaler

def predict_penguin_single(penguin, dv, model):

    #Dado que los datos los tenemos estadarizados en el modelo de prediccion, hay que estandarizarlos aquí también
    scaler = StandardScaler()
    
    #Definir las columnas categóricas y numéricas en el mismo orden que el modelo de predicción
    categorical = ['island', 'sex']
    numerical = ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm','body_mass_g']

    #Pasamos variable penguin a DataFrame de pandas con el orden correcto de columnas
    penguin = pd.DataFrame([penguin], columns=categorical + numerical)

    #Escalamos los valores numéricos
    penguin[numerical] = scaler.fit_transform(penguin[numerical])

    #Transformamos los datos y hacemos la predicción
    val_dict = penguin[categorical + numerical].to_dict(orient='records')
    x = dv.transform(val_dict)
    y_pred = model.predict(x)

    return y_pred[0]