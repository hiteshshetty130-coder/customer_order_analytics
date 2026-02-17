import unittest
from unittest.mock import Mock
from src.loyalty_engine import loyalty_calculation
import pandas as pd


class TestbillingEngine(unittest.TestCase):
    def test_platinum(self):
        order_data=Mock(spec=pd.DataFrame)
        order_d = pd.DataFrame([
            {"order_id":"O001","customer_id":"C001","order_status":"DELIVERED",
             "order_date":"2024-05-02","total_orders":1,"total_spent":11000,
             "average_order_value":100,"status":"ACTIVE"}
        ])
        order_data.copy.return_value=order_d
        
        result=loyalty_calculation(order_data.copy())
        self.assertEqual(result.loc[0,"loyal_segment"],"PLATINUM")

    def test_gold(self):
        order_data=Mock(spec=pd.DataFrame)
        order_d = pd.DataFrame([
            {"order_id":"O001","customer_id":"C001","order_status":"DELIVERED",
             "order_date":"2024-05-02","total_orders":1,"total_spent":7000,
             "average_order_value":100,"status":"ACTIVE"}
        ])
        order_data.copy.return_value=order_d
        
        result=loyalty_calculation(order_data.copy())
        self.assertEqual(result.loc[0,"loyal_segment"],"GOLD")

    def test_silver(self):
        order_data=Mock(spec=pd.DataFrame)       
        order_d = pd.DataFrame([
            {"order_id":"O001","customer_id":"C001","order_status":"DELIVERED",
             "order_date":"2024-05-02","total_orders":1,"total_spent":2000,
             "average_order_value":100,"status":"ACTIVE"}
        ])       
        order_data.copy.return_value=order_d
        
        result=loyalty_calculation(order_data.copy())
        self.assertEqual(result.loc[0,"loyal_segment"],"SILVER")

    def test_bronze(self):
        order_data=Mock(spec=pd.DataFrame)       
        order_d = pd.DataFrame([
            {"order_id":"O001","customer_id":"C001","order_status":"DELIVERED",
             "order_date":"2024-05-02","total_orders":1,"total_spent":100,
             "average_order_value":100,"status":"ACTIVE"}
        ])        
        order_data.copy.return_value=order_d
        
        result=loyalty_calculation(order_data.copy())
        self.assertEqual(result.loc[0,"loyal_segment"],"BRONZE")

    def test_active_orders(self):
        order_data=Mock(spec=pd.DataFrame)       
        order_d = pd.DataFrame([
            {"order_id":"O001","customer_id":"C001","order_status":"DELIVERED",
             "order_date":"2024-05-02","total_orders":1,"total_spent":100,
             "average_order_value":100,"status":"ACTIVE"}
        ])       
        order_data.copy.return_value=order_d
        
        result=loyalty_calculation(order_data.copy())
        self.assertEqual(result.loc[0,"customer_activity_status"],"ACTIVE_CUSTOMER")

    def test_active_without_orders(self):
        order_data=Mock(spec=pd.DataFrame)       
        order_d = pd.DataFrame([
            {"order_id":"O001","customer_id":"C001","order_status":"DELIVERED",
             "order_date":"2024-05-02","total_orders":0,"total_spent":0,
             "average_order_value":0,"status":"ACTIVE"}
        ])       
        order_data.copy.return_value=order_d
        
        result=loyalty_calculation(order_data.copy())
        self.assertEqual(result.loc[0,"customer_activity_status"],"INACTIVE_CUSTOMER")

        
    def test_inactive_customers(self):
        order_data=Mock(spec=pd.DataFrame)        
        order_d = pd.DataFrame([
            {"order_id":"O001","customer_id":"C001","order_status":"DELIVERED",
             "order_date":"2024-05-02","total_orders":1,"total_spent":20000,
             "average_order_value":20000,"status":"INACTIVE"}
        ])       
        order_data.copy.return_value=order_d
        
        result=loyalty_calculation(order_data.copy())
        self.assertEqual(result.loc[0,"customer_activity_status"],"INACTIVE_CUSTOMER")



if __name__=="__main__":
    unittest.main()