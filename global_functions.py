import pandas as pd
import numpy as np
import matplotlib as plt
from datetime import date

data = pd.read_json("data/planets.json", orient="index")




def get_user_date() -> date:
    while True:
        data_input_user = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            return date.fromisoformat(data_input_user)
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD, e.g. 2026-12-18.")

