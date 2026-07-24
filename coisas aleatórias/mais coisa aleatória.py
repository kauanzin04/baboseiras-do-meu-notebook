import pandas as pd
import numpy as np

df_salarios = pd.DataFrame({
    "nome": ["Maria", "Bruna", "Carlos", "Daniel"],
    "salario": [4000, np.nan, 5000, np.nan]
})

df_salarios["salario_media"] = df_salarios["salario"].fillna(df_salarios["salario"].mean().round(2))

print (df_salarios)