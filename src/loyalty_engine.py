import pandas as pd
import logging


logging.basicConfig(level=logging.INFO,filename="logs/analytics.log",filemode="w")


def classify_loyalty(data):
    if data<1000:
        return "BRONZE"
    elif data>=1000 and data<5000:
        return "SILVER"
    elif data>=5000 and data<10000:
        return "GOLD"
    else:
        return "PLATINUM"
    
def customer_activity_calculation(df):
    df=df.copy()
    if df["status"]=="ACTIVE" and df["total_orders"]>0:
        return "ACTIVE_CUSTOMER"
    else:
        return "INACTIVE_CUSTOMER"


def loyalty_calculation(df):
    df=df.copy()
    try:
        df["loyal_segment"]=df["total_spent"].apply(classify_loyalty)
        df["customer_activity_status"]=df.apply(customer_activity_calculation,axis=1)
        return df
    
    except Exception as e:
        logging.error("failed to classify loyalty and status!!",e)
        return pd.DataFrame()