import unittest
from unittest.mock import Mock
from src.order_processor import order_process
import pandas as pd

class TestbillingEngine(unittest.TestCase):
    def test_order_aggregation(self):
        order_data=Mock(spec=pd.DataFrame)
        customer_data=Mock(spec=pd.DataFrame)
        order_d = pd.DataFrame([
            {"order_id":"O001","customer_id":"C001","order_amount":100,"order_status":"DELIVERED","order_date":"2024-05-02"},
            {"order_id":"O002","customer_id":"C001","order_amount":500,"order_status":"DELIVERED","order_date":"2024-05-01"},
            {"order_id":"O001","customer_id":"C001","order_amount":100,"order_status":"DELIVERED","order_date":"2024-05-03"}
        ])
        
        customer_d=pd.DataFrame([{"customer_id":"C001","customer_name":"Hitesh",
                                  "email":"anita@gmail.com","status":"ACTIVE",
                                  "signup_date":"2023-11-01"}])

        order_data.copy.return_value=order_d
        customer_data.copy.return_value=customer_d

        result=order_process(customer_data.copy(),order_data.copy())

        self.assertEqual(result.loc[0,"total_spent"],700)

    def test_invalid_dates(self):
        order_data=Mock(spec=pd.DataFrame)
        customer_data=Mock(spec=pd.DataFrame)
        order_d = pd.DataFrame([
            {"order_id":"O001","customer_id":"C001","order_amount":100,"order_status":"DELIVERED","order_date":"2024-05-02"},
            {"order_id":"O002","customer_id":"C001","order_amount":500,"order_status":"DELIVERED","order_date":"invalid-date"},
            {"order_id":"O001","customer_id":"C001","order_amount":100,"order_status":"DELIVERED","order_date":"2024-05-03"}
        ])
        
        customer_d=pd.DataFrame([{"customer_id":"C001","customer_name":"Hitesh",
                                  "email":"anita@gmail.com","status":"ACTIVE",
                                  "signup_date":"2023-11-01"}])

        order_data.copy.return_value=order_d
        customer_data.copy.return_value=customer_d

        result=order_process(customer_data.copy(),order_data.copy())
        self.assertEqual(result.loc[0,"total_spent"],200)

    def test_negative_amount(self):
        order_data=Mock(spec=pd.DataFrame)
        customer_data=Mock(spec=pd.DataFrame)
        order_d = pd.DataFrame([
            {"order_id":"O001","customer_id":"C001","order_amount":100,"order_status":"DELIVERED","order_date":"2024-05-02"},
            {"order_id":"O002","customer_id":"C001","order_amount":-500,"order_status":"DELIVERED","order_date":"2024-05-01"},
            {"order_id":"O001","customer_id":"C001","order_amount":100,"order_status":"DELIVERED","order_date":"2024-05-03"}
        ])
        
        customer_d=pd.DataFrame([{"customer_id":"C001","customer_name":"Hitesh",
                                  "email":"anita@gmail.com","status":"ACTIVE",
                                  "signup_date":"2023-11-01"}])

        order_data.copy.return_value=order_d
        customer_data.copy.return_value=customer_d

        result=order_process(customer_data.copy(),order_data.copy())
        self.assertEqual(result.loc[0,"total_spent"],200)

    

    

if __name__=="__main__":
    unittest.main()