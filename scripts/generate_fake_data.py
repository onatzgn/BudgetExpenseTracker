#!/usr/bin/env python3
# generates fake data for testing
# uses faker library with turkish locale

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

try:
    from faker import Faker
except ImportError:
    print("faker not installed. run: pip install faker")
    exit(1)

# init faker with turkish locale
fake = Faker('tr_TR')
Faker.seed(42)
random.seed(42)

# output dir
DATA_DIR = Path(__file__).parent.parent / 'data'
DATA_DIR.mkdir(exist_ok=True)

# categories
EXPENSE_CATEGORIES = [
    (1, 'Kira (Rent)'),
    (2, 'Personel (Payroll)'),
    (3, 'Faturalar (Utilities)'),
    (4, 'Ofis Giderleri (Office Supplies)'),
    (5, 'Pazarlama (Marketing)'),
    (6, 'Seyahat (Travel)'),
    (7, 'Yemek (Meals)'),
    (8, 'Yazılım (Software)'),
    (9, 'Profesyonel Hizmetler'),
    (10, 'Ekipman (Equipment)'),
    (11, 'Sigorta (Insurance)'),
    (12, 'Vergiler (Taxes)'),
    (13, 'Eğitim (Training)'),
    (14, 'Bakım (Maintenance)'),
    (15, 'Diğer Giderler'),
]

INCOME_CATEGORIES = [
    (16, 'Satış Geliri (Sales Revenue)'),
    (17, 'Danışmanlık (Consulting)'),
    (18, 'Diğer Gelir (Other Income)'),
]

# vendors
VENDORS = {
    1: ['Emlakçı Ahmet', 'Gayrimenkul AŞ', 'Ofis Kiralama Ltd'],
    2: ['Personel'],
    3: ['BEDAŞ', 'İGDAŞ', 'İSKİ', 'Türk Telekom', 'Vodafone', 'Turkcell'],
    4: ['Migros', 'BİM', 'A101', 'Teknosa', 'MediaMarkt', 'IKEA', 'Koçtaş'],
    5: ['Google', 'Meta', 'LinkedIn', 'Twitter', 'Dijital Ajans', 'Reklam AŞ'],
    6: ['THY', 'Pegasus', 'AnadoluJet', 'Uber', 'BiTaksi', 'Avis'],
    7: ['Starbucks', 'Kahve Dünyası', 'Big Chefs', 'Nusr-Et', 'Kebapçı'],
    8: ['Slack', 'Adobe', 'Microsoft', 'Atlassian', 'Zoom', 'Notion'],
    9: ['Av. Mehmet', 'SMMM Fatma', 'Danışman Ltd'],
    10: ['Apple Store', 'MediaMarkt', 'Teknosa', 'Amazon TR'],
    11: ['Allianz', 'Axa', 'HDI Sigorta', 'Anadolu Sigorta'],
    12: ['Vergi Dairesi'],
    13: ['Udemy', 'Coursera', 'Eğitim AŞ'],
    14: ['Teknik Servis', 'Elektrikçi', 'Tesisatçı'],
    15: ['Çeşitli'],
}

PAYMENT_METHODS = ['Nakit', 'Kredi Kartı', 'Havale/EFT', 'Otomatik Ödeme']

# amount ranges by category
AMOUNT_RANGES = {
    1: (20000, 30000),
    2: (5000, 20000),
    3: (500, 5000),
    4: (100, 2000),
    5: (500, 10000),
    6: (200, 5000),
    7: (100, 2000),
    8: (50, 3000),
    9: (1000, 10000),
    10: (500, 10000),
    11: (500, 5000),
    12: (1000, 10000),
    13: (500, 5000),
    14: (200, 2000),
    15: (50, 1000),
}


def generate_transactions(num_transactions: int, start_date: datetime, end_date: datetime) -> list:
    # generates random transactions
    transactions = []
    date_range = (end_date - start_date).days
    
    for i in range(num_transactions):
        random_days = random.randint(0, date_range)
        tx_date = start_date + timedelta(days=random_days)
        
        # 80% expense, 20% income
        is_expense = random.random() < 0.8
        
        if is_expense:
            cat_id, cat_name = random.choice(EXPENSE_CATEGORIES)
            tx_type = 'expense'
            min_amt, max_amt = AMOUNT_RANGES.get(cat_id, (100, 1000))
            amount = round(random.uniform(min_amt, max_amt), 2)
        else:
            cat_id, cat_name = random.choice(INCOME_CATEGORIES)
            tx_type = 'income'
            amount = round(random.uniform(5000, 50000), 2)
        
        vendor_options = VENDORS.get(cat_id, ['Genel'])
        vendor = random.choice(vendor_options)
        payment_method = random.choice(PAYMENT_METHODS)
        
        # 95% try, 5% foreign
        if random.random() < 0.05:
            currency = random.choice(['USD', 'EUR'])
            exchange_rate = 32.5 if currency == 'USD' else 35.0
            amount = round(random.uniform(20, 500), 2)
        else:
            currency = 'TRY'
            exchange_rate = 1.0
        
        description = fake.sentence(nb_words=4)
        
        transactions.append({
            'id': i + 1,
            'transaction_date': tx_date.strftime('%Y-%m-%d'),
            'amount': amount,
            'type': tx_type,
            'category_id': cat_id,
            'category_name': cat_name,
            'description': description,
            'vendor_name': vendor,
            'payment_method': payment_method,
            'currency': currency,
            'exchange_rate': exchange_rate,
        })
    
    return sorted(transactions, key=lambda x: x['transaction_date'])


def generate_budgets(months: list) -> list:
    # generates budget entries
    budgets = []
    budget_id = 1
    
    for month in months:
        for cat_id, cat_name in EXPENSE_CATEGORIES:
            min_amt, max_amt = AMOUNT_RANGES.get(cat_id, (1000, 5000))
            budget_amount = round(max_amt * random.uniform(1.0, 1.3), 2)
            
            budgets.append({
                'id': budget_id,
                'category_id': cat_id,
                'category_name': cat_name,
                'month': month,
                'amount': budget_amount,
                'notes': f'{cat_name} budget for {month}',
            })
            budget_id += 1
    
    return budgets


def write_csv(filename: str, data: list, fieldnames: list):
    # writes data to csv
    filepath = DATA_DIR / filename
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    print(f"generated: {filepath}")


def main():
    print("generating fake data...")
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=180)
    
    # transactions
    transactions = generate_transactions(500, start_date, end_date)
    write_csv(
        'generated_transactions.csv',
        transactions,
        ['id', 'transaction_date', 'amount', 'type', 'category_id', 'category_name',
         'description', 'vendor_name', 'payment_method', 'currency', 'exchange_rate']
    )
    
    # budgets
    months = [
        (datetime.now() - timedelta(days=60)).strftime('%Y-%m-01'),
        (datetime.now() - timedelta(days=30)).strftime('%Y-%m-01'),
        datetime.now().strftime('%Y-%m-01'),
    ]
    budgets = generate_budgets(months)
    write_csv(
        'generated_budgets.csv',
        budgets,
        ['id', 'category_id', 'category_name', 'month', 'amount', 'notes']
    )
    
    print(f"\ngenerated {len(transactions)} transactions and {len(budgets)} budget entries")


if __name__ == '__main__':
    main()
