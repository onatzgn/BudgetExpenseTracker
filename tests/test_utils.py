# tests for utils module

import pytest
from datetime import date, datetime
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from app import utils


class TestFormatCurrency:
    
    def test_format_try(self):
        result = utils.format_currency(1234.56, 'TRY')
        assert '1' in result
        assert '234' in result
    
    def test_format_usd(self):
        result = utils.format_currency(100, 'USD')
        assert '$' in result
    
    def test_format_eur(self):
        result = utils.format_currency(100, 'EUR')
        assert '€' in result
    
    def test_format_none(self):
        result = utils.format_currency(None)
        assert result == "₺0"


class TestFormatDate:
    
    def test_format_string_date(self):
        result = utils.format_date('2026-01-15')
        assert '15' in result
        assert '01' in result
        assert '2026' in result
    
    def test_format_date_object(self):
        d = date(2026, 1, 15)
        result = utils.format_date(d)
        assert '15' in result
    
    def test_format_none(self):
        result = utils.format_date(None)
        assert result == ""


class TestGetMonthName:
    
    def test_january(self):
        result = utils.get_month_name('2026-01')
        assert 'Ocak' in result
        assert '2026' in result
    
    def test_december(self):
        result = utils.get_month_name('2025-12')
        assert 'Aralık' in result


class TestGetCurrentMonth:
    
    def test_returns_string(self):
        result = utils.get_current_month()
        assert isinstance(result, str)
    
    def test_format(self):
        result = utils.get_current_month()
        assert len(result) == 7  # YYYY-MM
        assert '-' in result


class TestGetMonthRange:
    
    def test_returns_list(self):
        result = utils.get_month_range(3)
        assert isinstance(result, list)
    
    def test_respects_count(self):
        result = utils.get_month_range(6)
        assert len(result) == 6


class TestCalculatePercentage:
    
    def test_normal_case(self):
        result = utils.calculate_percentage(50, 100)
        assert result == 50.0
    
    def test_zero_total(self):
        result = utils.calculate_percentage(50, 0)
        assert result == 0.0


class TestGetStatusColor:
    
    def test_over_budget(self):
        color = utils.get_status_color(100)
        assert color == '#FF4444'
    
    def test_warning(self):
        color = utils.get_status_color(85)
        assert color == '#FFAA00'
    
    def test_ok(self):
        color = utils.get_status_color(50)
        assert color == '#44AA44'


class TestGetStatusLabel:
    
    def test_over(self):
        label = utils.get_status_label(100)
        assert label == 'Over'
    
    def test_warning(self):
        label = utils.get_status_label(85)
        assert label == 'Warning'
    
    def test_ok(self):
        label = utils.get_status_label(50)
        assert label == 'OK'


class TestValidateAmount:
    
    def test_valid_number(self):
        # turkish format uses . for thousands separator
        result = utils.validate_amount('1234,56')
        assert result == 1234.56
    
    def test_empty_string(self):
        result = utils.validate_amount('')
        assert result is None
    
    def test_invalid_string(self):
        result = utils.validate_amount('abc')
        assert result is None


class TestValidateDate:
    
    def test_valid_date(self):
        result = utils.validate_date('2025-01-15')
        assert result is True
    
    def test_empty_string(self):
        result = utils.validate_date('')
        assert result is False
    
    def test_invalid_format(self):
        result = utils.validate_date('15-01-2025')
        assert result is False


class TestTruncateText:
    
    def test_short_text(self):
        result = utils.truncate_text('hello', 10)
        assert result == 'hello'
    
    def test_long_text(self):
        result = utils.truncate_text('this is a very long text', 10)
        assert len(result) == 10
        assert result.endswith('...')
    
    def test_empty(self):
        result = utils.truncate_text('', 10)
        assert result == ''
