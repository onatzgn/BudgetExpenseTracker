# tests for analytics module

import pytest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from app import analytics


class TestMonthlySummary:
    
    def test_monthly_summary_returns_dict(self):
        result = analytics.monthly_summary('2025-11')
        assert isinstance(result, dict)
    
    def test_monthly_summary_has_required_keys(self):
        result = analytics.monthly_summary('2025-11')
        assert 'month' in result
        assert 'total_income' in result
        assert 'total_expense' in result
        assert 'net_cashflow' in result
        assert 'transaction_count' in result
    
    def test_monthly_summary_values_are_numeric(self):
        result = analytics.monthly_summary('2025-11')
        assert isinstance(result['total_income'], (int, float))
        assert isinstance(result['total_expense'], (int, float))
        assert isinstance(result['net_cashflow'], (int, float))
    
    def test_net_cashflow_calculation(self):
        result = analytics.monthly_summary('2025-11')
        expected_net = result['total_income'] - result['total_expense']
        assert abs(result['net_cashflow'] - expected_net) < 0.01


class TestCategoryBreakdown:
    
    def test_category_breakdown_returns_list(self):
        result = analytics.category_breakdown('2025-11', 'expense')
        assert isinstance(result, list)
    
    def test_category_breakdown_items_have_required_keys(self):
        result = analytics.category_breakdown('2025-11', 'expense')
        if len(result) > 0:
            item = result[0]
            assert 'category' in item
            assert 'amount' in item
            assert 'percentage' in item
    
    def test_percentages_sum_to_100(self):
        result = analytics.category_breakdown('2025-11', 'expense')
        if len(result) > 0:
            total_pct = sum(item['percentage'] for item in result)
            assert abs(total_pct - 100) < 1  # allow small rounding error


class TestBudgetVsActual:
    
    def test_budget_vs_actual_returns_list(self):
        result = analytics.budget_vs_actual('2025-11')
        assert isinstance(result, list)
    
    def test_budget_vs_actual_has_status(self):
        result = analytics.budget_vs_actual('2025-11')
        if len(result) > 0:
            item = result[0]
            assert 'status' in item
            assert item['status'] in ['ok', 'warning', 'over']


class TestTrendAnalysis:
    
    def test_trend_analysis_returns_dataframe(self):
        result = analytics.trend_analysis(3)
        assert hasattr(result, 'columns')  # pandas dataframe
    
    def test_trend_analysis_has_columns(self):
        result = analytics.trend_analysis(3)
        if len(result) > 0:
            assert 'month' in result.columns
            assert 'income' in result.columns
            assert 'expense' in result.columns


class TestTopVendors:
    
    def test_top_vendors_returns_list(self):
        result = analytics.top_vendors('2025-11', 5)
        assert isinstance(result, list)
    
    def test_top_vendors_respects_limit(self):
        result = analytics.top_vendors('2025-11', 5)
        assert len(result) <= 5


class TestAnomalyDetection:
    
    def test_anomaly_detection_returns_list(self):
        result = analytics.anomaly_detection(50.0)
        assert isinstance(result, list)
    
    def test_anomaly_has_severity(self):
        result = analytics.anomaly_detection(25.0)
        if len(result) > 0:
            item = result[0]
            assert 'severity' in item
            assert item['severity'] in ['info', 'warning', 'critical']


class TestCashflowForecast:
    
    def test_forecast_returns_dict(self):
        result = analytics.cashflow_forecast(1)
        assert isinstance(result, dict)
    
    def test_forecast_has_projections(self):
        result = analytics.cashflow_forecast(1)
        assert 'projected_income' in result
        assert 'projected_expense' in result
        assert 'projected_net' in result


class TestDataQuality:
    
    def test_data_quality_returns_dict(self):
        result = analytics.data_quality_report()
        assert isinstance(result, dict)
    
    def test_data_quality_has_metrics(self):
        result = analytics.data_quality_report()
        assert 'total_transactions' in result
        assert 'overall_quality' in result
