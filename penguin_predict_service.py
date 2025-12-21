from sklearn.preprocessing import StandardScaler
import pandas as pd
def predict_single(penguin, dv, model):

    df_penguin = pd.DataFrame([penguin])

    categorical = ['island', 'sex']
    numerical = ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm','body_mass_g']
    
   
    scaler = StandardScaler()
    df_penguin[numerical] = scaler.fit_transform(df_penguin[numerical])

    val_dict = df_penguin[categorical + numerical].to_dict(orient='records')
    x = dv.transform(val_dict)
    y_pred = model.predict(x)

    return y_pred[0]