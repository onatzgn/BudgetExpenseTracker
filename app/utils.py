# utility functions for formatting and validation

from datetime import datetime, date
from typing import Optional, Union
import locale

# try to set turkish locale for currency
try:
    locale.setlocale(locale.LC_ALL, 'tr_TR.UTF-8')
except:
    try:
        locale.setlocale(locale.LC_ALL, 'tr_TR')
    except:
        pass


def format_currency(amount: Union[float, int], currency: str = 'TRY') -> str:
    # formats amount as currency string
    if amount is None:
        return "₺0"
    
    if currency == 'TRY':
        return f"₺{amount:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    elif currency == 'USD':
        return f"${amount:,.2f}"
    elif currency == 'EUR':
        return f"€{amount:,.2f}"
    else:
        return f"{amount:,.2f} {currency}"


def format_date(date_value: Union[str, date, datetime], format_str: str = '%d.%m.%Y') -> str:
    # formats date to dd.mm.yyyy
    if date_value is None:
        return ""
    
    if isinstance(date_value, str):
        try:
            date_value = datetime.strptime(date_value, '%Y-%m-%d')
        except ValueError:
            return date_value
    
    return date_value.strftime(format_str)


def parse_date(date_str: str, format_str: str = '%Y-%m-%d') -> Optional[date]:
    # parses date string to date object
    if not date_str:
        return None
    try:
        return datetime.strptime(date_str, format_str).date()
    except ValueError:
        return None


def get_month_name(month_str: str) -> str:
    # returns turkish month name from yyyy-mm
    months = {
        '01': 'Ocak', '02': 'Şubat', '03': 'Mart',
        '04': 'Nisan', '05': 'Mayıs', '06': 'Haziran',
        '07': 'Temmuz', '08': 'Ağustos', '09': 'Eylül',
        '10': 'Ekim', '11': 'Kasım', '12': 'Aralık'
    }
    if not month_str or len(month_str) < 7:
        return month_str
    
    year = month_str[:4]
    month = month_str[5:7]
    return f"{months.get(month, month)} {year}"


def get_current_month() -> str:
    # returns current month as yyyy-mm
    return datetime.now().strftime('%Y-%m')


def get_month_range(months_back: int = 6) -> list:
    # returns list of month strings for last n months
    today = datetime.now()
    months = []
    for i in range(months_back):
        month_date = datetime(today.year, today.month, 1)
        for _ in range(i):
            month_date = datetime(
                month_date.year - (1 if month_date.month == 1 else 0),
                12 if month_date.month == 1 else month_date.month - 1,
                1
            )
        months.append(month_date.strftime('%Y-%m'))
    return months


def calculate_percentage(value: float, total: float) -> float:
    # calculates percentage safely
    if total == 0:
        return 0.0
    return round((value / total) * 100, 1)


def get_status_color(percentage: float) -> str:
    # returns color code based on budget percentage
    if percentage >= 100:
        return '#FF4444'  # red - over budget
    elif percentage >= 80:
        return '#FFAA00'  # yellow - warning
    else:
        return '#44AA44'  # green - ok


def get_status_label(percentage: float) -> str:
    # returns status label based on percentage
    if percentage >= 100:
        return 'Over'
    elif percentage >= 80:
        return 'Warning'
    else:
        return 'OK'


def validate_amount(amount: str) -> Optional[float]:
    # validates and parses amount string
    if not amount:
        return None
    
    try:
        # handle turkish format
        cleaned = amount.replace('.', '').replace(',', '.')
        return float(cleaned)
    except ValueError:
        return None


def validate_date(date_str: str) -> bool:
    # validates date string
    if not date_str:
        return False
    
    try:
        parsed = datetime.strptime(date_str, '%Y-%m-%d')
        if parsed.date() > datetime.now().date():
            return False
        return True
    except ValueError:
        return False


def format_change(current: float, previous: float) -> str:
    # formats percentage change with arrow
    if previous == 0:
        return "-"
    
    change = ((current - previous) / previous) * 100
    if change > 0:
        return f"+{change:.1f}%"
    elif change < 0:
        return f"{change:.1f}%"
    else:
        return "0%"


def truncate_text(text: str, max_length: int = 50) -> str:
    # truncates text with ellipsis
    if not text:
        return ""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


# payment method options
PAYMENT_METHODS = [
    'Nakit',
    'Kredi Kartı',
    'Banka Kartı',
    'Havale/EFT',
    'Çek',
    'Otomatik Ödeme'
]

# currency options
CURRENCIES = [
    ('TRY', 'Türk Lirası'),
    ('USD', 'US Dollar'),
    ('EUR', 'Euro'),
    ('GBP', 'British Pound')
]


if __name__ == '__main__':
    # quick test
    print(f"currency: {format_currency(12345.67)}")
    print(f"date: {format_date('2026-01-15')}")
    print(f"month: {get_month_name('2026-01')}")
    print(f"current month: {get_current_month()}")
