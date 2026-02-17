from  loader import customer_order_load
from order_processor import order_process
from loyalty_engine import loyalty_calculation
from reporter import csv_report_generator,json_metrics
import logging

logging.basicConfig(level=logging.INFO,filename="logs/analytics.log",filemode="w")


def main():
    try:
        logging.info("inventory Pipeline Started!!!")

        cust_data,or_data=customer_order_load("data/customers.csv","data/orders.csv")

        order_valid_df=order_process(cust_data,or_data)
        

        final_df=loyalty_calculation(order_valid_df)
        logging.info(final_df)
        csv_report_generator(final_df)
        json_metrics(final_df)
        logging.info("inventory pipeline Ended!!")

    except Exception as e:
        logging.error("Application failed!!",e)

if __name__=="__main__":
    main()