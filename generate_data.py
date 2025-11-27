import pandas as pd
import random
import datetime

# 1. Setup Lists for Random Selection
banks = ['Chase', 'Bank of America', 'Wells Fargo', 'Citi', 'HSBC', 'Barclays']
regions = ['North America', 'Europe', 'Asia Pacific', 'LATAM', 'Middle East']
payment_types = ['Wire Transfer', 'Credit Card', 'UPI', 'ACH', 'Crypto']
statuses = ['Success', 'Success', 'Success', 'Success', 'Failed', 'Pending'] # Higher weight for Success

# 2. Function to generate dummy data
def generate_data(num_rows):
    data = []
    start_date = datetime.date(2023, 1, 1)
    
    for i in range(1, num_rows + 1):
        trans_id = f"TRX-{100000+i}"
        cust_id = random.randint(1000, 5000)
        bank = random.choice(banks)
        region = random.choice(regions)
        
        # Random Date in last 365 days
        trans_date = start_date + datetime.timedelta(days=random.randint(0, 365))
        
        # Amount logic (some anomalies)
        amount = round(random.uniform(10.0, 5000.0), 2)
        if random.random() < 0.02: # 2% chance of anomaly
            amount = round(random.uniform(10000.0, 50000.0), 2)
            
        pay_type = random.choice(payment_types)
        status = random.choice(statuses)
        
        # Cross border logic
        is_cross_border = random.choice([True, False])
        
        # Processing time (Failed usually takes longer or instant)
        proc_time = random.randint(1, 15) if status == 'Success' else random.randint(0, 5)

        data.append([trans_id, cust_id, bank, region, trans_date, amount, pay_type, status, proc_time, is_cross_border])

    return data

# 3. Create DataFrame and Save
print("Generating 50,000 transactions...")
df = pd.DataFrame(generate_data(50000), columns=[
    'TransactionID', 'CustomerID', 'BankName', 'Region', 
    'TransactionDate', 'Amount', 'PaymentType', 'Status', 
    'ProcessingTime_Seconds', 'IsCrossBorder'
])

df.to_csv('financial_transactions.csv', index=False)
print("Done! File saved as 'financial_transactions.csv'")
