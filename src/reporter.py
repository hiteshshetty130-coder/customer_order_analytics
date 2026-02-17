import pandas as pd
import logging
import json


logging.basicConfig(level=logging.INFO,filename="logs/analytics.log",filemode="w")

def csv_report_generator(df):
    try:
        df=df.copy()
        columns=["customer_id","customer_name","total_orders",
                "total_spent","average_order_value",
                "loyal_segment","customer_activity_status"]
        
        df.to_csv("customer_loyalty_report.csv",columns=columns)

    except Exception as e:
        logging.error("Failed to generate output csv file---",e)



def json_metrics(df):
    try:
        file="analytics_summary.json"

        summary={
            "total_customers":len(df),
            "active_customers":int((df["customer_activity_status"]=="ACTIVE_CUSTOMER").sum()),
            "inactive_customers":int((df["customer_activity_status"]=="INACTIVE_CUSTOMER").sum()),
            "platinum_customers":int((df["loyal_segment"]=="PLATINUM").sum()),
            "gold_customers":int((df["loyal_segment"]=="GOLD").sum()),
            "silver_customers":int((df["loyal_segment"]=="SILVER").sum()),
            "bronze_customers":int((df["loyal_segment"]=="BRONZE").sum()),
            "total_renvenue":int((df["total_spent"]).sum())
        }

        with open(file,"w")as f:
            json.dump(summary,f,indent=4)
        logging.info("json file sucessfully filled with all the metrics")
    except Exception as e:
        logging.error("Failed to generate json metrics file---",e)
