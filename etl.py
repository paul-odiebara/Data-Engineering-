## Extracting the Data from a CSV file

import pandas as pd
customers = pd.read_csv('dataset/olist_customers_dataset.csv')
order_items = pd.read_csv('dataset/olist_order_items_dataset.csv')
order_payments = pd.read_csv('dataset/olist_order_payments_dataset.csv')
order_reviews = pd.read_csv('dataset/olist_order_reviews_dataset.csv')
orders = pd.read_csv('dataset/olist_orders_dataset.csv')
products = pd.read_csv('dataset/olist_products_dataset.csv')

## Transformation of the Data (cleaning the data, dropping and splitting some columns where necessary)

customers_df = customers[['customer_id', 'customer_unique_id', 'customer_city', 'customer_state']]

order_items_df = order_items[['order_id', 'order_item_id', 'product_id', 'seller_id', 'price', 'freight_value']]
order_items_df.rename(columns = {'freight_value':'shipping_cost'}, inplace = True)

order_payments_df = order_payments

order_reviews_df = order_reviews[['review_id', 'order_id', 'review_score']]

orders_df = orders[['order_id', 'customer_id', 'order_status', 'order_purchase_timestamp']]
orders_df['order_purchase_date'] = pd.to_datetime(orders_df['order_purchase_timestamp']).dt.date
orders_df['order_purchase_time'] = pd.to_datetime(orders_df['order_purchase_timestamp']).dt.time
orders_df.drop('order_purchase_timestamp', axis = 'columns', inplace = True)

products_df = products[['product_id', 'product_category_name', 'product_weight_g']]

#Connecting details of the postgrelsql
import psycopg2
from sqlalchemy import create_engine
# Replace with your actual database credentials
username = 'postgres'
password = '*******'
host = 'localhost'
port = '5432'
database = 'pb_dw1'
engine = create_engine(f'postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}')

# Load data into PostgreSQL
customers_df.to_sql('Customer', engine, if_exists='replace', index=False)
order_items_df.to_sql('OrderItem', engine, if_exists='replace', index=False)
order_payments_df.to_sql('OrderPayment', engine, if_exists='replace', index=False)
order_reviews_df.to_sql('OrderReview', engine, if_exists='replace', index=False)
orders_df.to_sql('Order', engine, if_exists='replace', index=False)
products_df.to_sql('Product', engine, if_exists='replace', index=False)


import numpy as np
# Create fact table
# Generate Cartesian product of all dimensions
fact_table_df = customers_df.merge(orders_df)
fact_table_df = fact_table_df.merge(order_items_df)
fact_table_df = fact_table_df.merge(products_df)
fact_table_df = fact_table_df.merge(order_reviews_df)
fact_table_df = fact_table_df.merge(order_payments)

#Drop tables that you feel is not needed or important
fact_table_df.drop(['customer_city', 'customer_unique_id', 'order_status', 'order_item_id', 'seller_id', 'review_id', 'payment_sequential'],
                   axis = 'columns', inplace = True)

# Add index as a primary key for the Fact table
fact_table_df['Fact_ID'] = fact_table_df.index + 1

#Restructure and arrange the fact table
fact_table_df = fact_table_df[['Fact_ID','customer_id', 'order_id', 'product_id', 'customer_state', 'order_purchase_date',
                               'order_purchase_time', 'price', 'shipping_cost', 'product_category_name', 'product_weight_g', 'review_score',
                               'payment_type', 'payment_installments', 'payment_value']]

#Load facts table to sql
fact_table_df.to_sql('Facts', engine, if_exists='replace', index=False)

# Test the connection
connection = engine.connect()
print("Connected to PostgreSQL")
connection.close()