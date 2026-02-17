import logging
import pandas as pd

logging.basicConfig(level=logging.INFO,filename="logs/analytics.log",filemode="w")

def customer_order_load(c_data,o_data):
    '''loads the customer and order csv file and converts to DataFrame 
    if any errors occur then it handles Gracefully'''
    try:
        customer_data=pd.read_csv(c_data)
        order_data=pd.read_csv(o_data)

        return customer_data,order_data

    except Exception as e:
        logging.error("failed to load both files!!",e)
        return pd.DataFrame()

