import pandas as pd
import numpy as np
from os.path import dirname, join
def exec_code(code, mn_data, st_data, nc_data):
    local_vars={}
    try:
        exec(code, globals(), local_vars)
    except Exception as e:
        return f"Error while executing code string: {e}"
    get_response = local_vars["get_response"]
    try:
        result = get_response(mn_data, st_data, nc_data)
        return(result)
    except Exception as e:
        return f"Error while executing code string: {e}"
def main(code):
    main_data_location = join(dirname(__file__), "main_data.pkl")
    ncap_data_location = join(dirname(__file__), "ncap_funding_data.pkl")
    states_data_location = join(dirname(__file__), "states_data.pkl")
    main_data = pd.read_pickle(main_data_location)
    ncap_data = pd.read_pickle(ncap_data_location)
    states_data = pd.read_pickle(states_data_location)
    code = code.replace("<code>", "")
    code = code.replace("</code>", "")
    code = code.replace("def get_response(data: pd.DataFrame, states_ data: pd.DataFrame, ncap_ funding_ data: pd.DataFrame):", "def get_response(main_data: pd.DataFrame, states_data: pd.DataFrame, ncap_funding_data: pd.DataFrame):")
    print(code)
    output = exec_code(code, main_data, states_data, ncap_data)
    return output

