import pandas as pd
def f_pandas():
    df = pd.DataFrame({"Ім'я": ["Оля", "Іван"], "Вік": [20, 22]})
    print("Pandas:\n" + df.to_string(index=False))