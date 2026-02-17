import pandas as pd
import logging


logging.basicConfig(level=logging.INFO,filename="logs/analytics.log",filemode="w")

def order_process(cust_data,or_data):
    try:
        or_data=or_data.copy()
        '''converts the order date to date and time and all the invalid dates are 
         ignored '''
        or_data["order_date"]=pd.to_datetime(or_data["order_date"],errors="coerce")
        invalid_dates=or_data[or_data["order_date"].isna()]
        for rows in invalid_dates.iterrows():
            logging.warning(f"Invalid date ----{rows}")
        or_data=or_data[or_data["order_date"].between("2024-05-01","2024-05-31")]

        #only Amount which are posistive are considered
        negative_amount=or_data[or_data["order_amount"]<0]
        for _,r in negative_amount.iterrows():
            logging.warning(f"Negative Amount Skipped ---{r}")
        or_data=or_data[or_data["order_amount"]>=0]

        #only order with status of delevired are considered others are logged
        wrong_status=or_data[or_data["order_status"]!="DELIVERED"]
        for _,rows in wrong_status.iterrows():
            logging.warning(f"Order status Wrong ---{rows}")
        or_data=or_data[or_data["order_status"]=="DELIVERED"]

        
    
    
        or_data=or_data.groupby("customer_id").agg(total_orders=("order_id","count"),total_spent=("order_amount","sum"))
        merge_df=cust_data.merge(or_data,on="customer_id",how="left")

        merge_df["average_order_value"]=merge_df["total_spent"]/merge_df["total_orders"]


        merge_df["total_orders"]=merge_df["total_orders"].fillna(0).astype(int)
        merge_df["total_spent"]=merge_df["total_spent"].fillna(0).astype(int)
        merge_df["average_order_value"]=merge_df["average_order_value"].fillna(0.0)
        return merge_df
    
    except Exception as e:
        logging.error("Failed to calculate some metrics!!!")