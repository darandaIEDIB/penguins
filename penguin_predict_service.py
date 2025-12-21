import pandas as pd

def predict_penguin_single(penguin, dv, model, scaler):
    
    #Definir las columnas categóricas y numéricas en el mismo orden que el modelo de predicción
    categorical = ['island', 'sex']
    numerical = ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm','body_mass_g']

    #Tenemos que tener el mismo tipo de dato que el modelo de predicción, ya que el json lo pasa todo a string
    df_penguin = pd.DataFrame([penguin])

    #Convertimos los tipos de datos a los del modelo de predicción
    df_penguin_numerical = df_penguin[numerical].astype(float)
    df_penguin_categorical = df_penguin[categorical].astype(str)

    #Solucion de problema que en el que habia entrenado los modelos de predicción con todos los campos en el DicVectorizer, ahora van por separado como decia la entrega.
    
    #Escalamos los valores numéricos 
    numerical_scaled = scaler.transform(df_penguin_numerical)

    #Vectorizamos los datos categóricos
    val_dict = df_penguin_categorical.to_dict(orient='records')
    categorical_vectorize = dv.transform(val_dict)

    #Creamos dataframes para poder concatenar siguiendo el orden correcto
    df_penguin_numerical = pd.DataFrame(numerical_scaled, columns=numerical)
    df_penguin_categorical = pd.DataFrame(categorical_vectorize, columns=dv.get_feature_names_out())
    
    #Respetamos los indices por si acaso
    penguin_predict = pd.concat([df_penguin_numerical, df_penguin_categorical], axis=1)

    #Realizamos la predicción
    y_pred = model.predict(penguin_predict.values)

    return y_pred[0]