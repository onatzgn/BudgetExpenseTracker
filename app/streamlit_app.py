# budget tracker - streamlit dashboard
# main application with 4 pages: overview, transactions, budgets, reports

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, date
from pathlib import Path
import sys

# add app dir to path
APP_DIR = Path(__file__).parent
sys.path.insert(0, str(APP_DIR.parent))

from app import db, analytics
from app.utils import (
    format_currency, format_date, get_month_name, get_current_month,
    get_month_range, get_status_color, get_status_label,
    PAYMENT_METHODS, CURRENCIES
)

# page config
st.set_page_config(
    page_title="Budget Tracker",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# custom css
st.markdown("""
<style>
    .main-header { font-size: 2rem; font-weight: bold; color: #1E3A5F; margin-bottom: 0.5rem; }
    .stMetric > div { background-color: #f8f9fa; padding: 1rem; border-radius: 0.5rem; }
    .stMetric label { color: #333333 !important; font-size: 0.85rem !important; }
    .stMetric [data-testid="stMetricValue"] { color: #1a1a1a !important; font-size: 1.4rem !important; }
    .stMetric [data-testid="stMetricDelta"] { color: #666666 !important; font-size: 0.75rem !important; }
</style>
""", unsafe_allow_html=True)


def check_database():
    # checks if db exists and has data
    db_path = APP_DIR / 'data.db'
    if not db_path.exists():
        st.error("Database not found. Run: python app/seed_db.py")
        st.stop()
    
    try:
        count = db.get_table_count('transactions')
        if count == 0:
            st.warning("Database empty. Run seed_db.py to load sample data.")
    except Exception as e:
        st.error(f"Database error: {e}")
        st.stop()


def render_sidebar():
    # renders sidebar navigation
    st.sidebar.title("Budget Tracker")
    st.sidebar.markdown("---")
    
    page = st.sidebar.radio(
        "Menu",
        ["Overview", "Transactions", "Budgets", "Reports"],
        label_visibility="collapsed"
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("**Period**")
    
    months = get_month_range(6)
    month_options = {get_month_name(m): m for m in months}
    selected_month_name = st.sidebar.selectbox(
        "Month",
        options=list(month_options.keys()),
        index=0,
        label_visibility="collapsed"
    )
    selected_month = month_options[selected_month_name]
    
    return page, selected_month


def render_dashboard(month: str):
    # renders overview dashboard
    st.markdown('<p class="main-header">Financial Overview</p>', unsafe_allow_html=True)
    st.markdown(f"**{get_month_name(month)}**")
    st.markdown("---")
    
    summary = analytics.monthly_summary(month)
    
    # key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Income", format_currency(summary['total_income']))
    with col2:
        st.metric("Total Expense", format_currency(summary['total_expense']))
    with col3:
        net = summary['net_cashflow']
        st.metric("Net Cash Flow", format_currency(net), delta="Positive" if net > 0 else "Negative")
    with col4:
        st.metric("Transactions", summary['transaction_count'])
    
    st.markdown("---")
    
    # charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Category Breakdown")
        breakdown = analytics.category_breakdown(month, 'expense')
        
        if breakdown:
            fig, ax = plt.subplots(figsize=(8, 6))
            categories = [item['category'][:20] for item in breakdown[:8]]
            amounts = [item['amount'] for item in breakdown[:8]]
            colors = plt.cm.Blues([(i + 3) / 12 for i in range(len(categories))])
            
            bars = ax.barh(categories, amounts, color=colors)
            ax.set_xlabel('Amount (TRY)')
            ax.set_title(f'{get_month_name(month)} Expenses by Category')
            ax.invert_yaxis()
            
            for bar, amount in zip(bars, amounts):
                ax.text(bar.get_width() + 100, bar.get_y() + bar.get_height()/2,
                       f'{amount:,.0f}', va='center', fontsize=9)
            
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()
        else:
            st.info("No data for this period.")
    
    with col2:
        st.subheader("Budget Status")
        budget_data = analytics.budget_vs_actual(month)
        
        if budget_data:
            budget_data = [b for b in budget_data if b['budget'] > 0][:6]
            
            if budget_data:
                fig, ax = plt.subplots(figsize=(8, 6))
                categories = [item['category_name'][:15] for item in budget_data]
                budgets = [item['budget'] for item in budget_data]
                actuals = [item['actual'] for item in budget_data]
                
                x = range(len(categories))
                width = 0.35
                
                ax.bar([i - width/2 for i in x], budgets, width, label='Budget', color='#4CAF50', alpha=0.7)
                ax.bar([i + width/2 for i in x], actuals, width, label='Actual', color='#2196F3', alpha=0.7)
                
                ax.set_ylabel('Amount (TRY)')
                ax.set_title('Budget vs Actual')
                ax.set_xticks(x)
                ax.set_xticklabels(categories, rotation=45, ha='right')
                ax.legend()
                
                plt.tight_layout()
                st.pyplot(fig)
                plt.close()
            else:
                st.info("No budgets defined for this period.")
        else:
            st.info("No budget data.")
    
    st.markdown("---")
    
    # alerts
    st.subheader("Alerts")
    anomalies = analytics.anomaly_detection(25)
    
    if anomalies:
        for a in anomalies[:5]:
            if a['severity'] == 'critical':
                st.error(f"**{a['category']}**: {a['deviation_pct']:.0f}% above average")
            elif a['severity'] == 'warning':
                st.warning(f"**{a['category']}**: {a['deviation_pct']:.0f}% above average")
    else:
        st.success("No unusual spending detected.")
    
    # recent transactions
    st.markdown("---")
    st.subheader("Recent Transactions")
    
    transactions = db.get_all_transactions(limit=5)
    if transactions:
        df = pd.DataFrame(transactions)
        df['transaction_date'] = pd.to_datetime(df['transaction_date']).dt.strftime('%d.%m.%Y')
        df['amount_display'] = df.apply(
            lambda x: f"{'+ ' if x['type'] == 'income' else '- '}{x['amount_try']:,.2f}",
            axis=1
        )
        
        st.dataframe(
            df[['transaction_date', 'category_name', 'description', 'amount_display']].rename(columns={
                'transaction_date': 'Date',
                'category_name': 'Category',
                'description': 'Description',
                'amount_display': 'Amount'
            }),
            hide_index=True,
            use_container_width=True
        )


def render_transactions(month: str):
    # renders transactions page
    st.markdown('<p class="main-header">Transactions</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["List", "Add New", "Import CSV"])
    
    with tab1:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            start_date = st.date_input("Start", value=date(2025, 11, 1))
        with col2:
            end_date = st.date_input("End", value=date.today())
        with col3:
            tx_type = st.selectbox("Type", ["All", "Expense", "Income"])
        
        tx_type_filter = None
        if tx_type == "Expense":
            tx_type_filter = "expense"
        elif tx_type == "Income":
            tx_type_filter = "income"
        
        transactions = db.get_all_transactions(
            start_date=str(start_date),
            end_date=str(end_date),
            tx_type=tx_type_filter,
            limit=500
        )
        
        if transactions:
            df = pd.DataFrame(transactions)
            df['transaction_date'] = pd.to_datetime(df['transaction_date']).dt.strftime('%d.%m.%Y')
            df['type_label'] = df['type'].apply(lambda x: 'Income' if x == 'income' else 'Expense')
            df['amount_try'] = df['amount_try'].apply(lambda x: f"{x:,.2f}")
            
            st.dataframe(
                df[['transaction_date', 'type_label', 'category_name', 'description', 'vendor_name', 'amount_try']].rename(columns={
                    'transaction_date': 'Date',
                    'type_label': 'Type',
                    'category_name': 'Category',
                    'description': 'Description',
                    'vendor_name': 'Vendor',
                    'amount_try': 'Amount (TRY)'
                }),
                hide_index=True,
                use_container_width=True,
                height=500
            )
            
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button("Download CSV", csv, f"transactions_{start_date}_{end_date}.csv", "text/csv")
        else:
            st.info("No transactions found.")
    
    with tab2:
        st.subheader("Add Transaction")
        
        with st.form("new_transaction"):
            col1, col2 = st.columns(2)
            
            with col1:
                tx_date = st.date_input("Date", value=date.today())
                amount = st.number_input("Amount", min_value=0.01, step=0.01)
                tx_type = st.selectbox("Type", ["expense", "income"], format_func=lambda x: "Expense" if x == "expense" else "Income")
            
            with col2:
                categories = db.get_categories_by_type(tx_type)
                category_options = {c['name']: c['id'] for c in categories}
                category_name = st.selectbox("Category", options=list(category_options.keys()))
                category_id = category_options.get(category_name)
                payment = st.selectbox("Payment Method", PAYMENT_METHODS)
            
            description = st.text_input("Description")
            
            col1, col2 = st.columns(2)
            with col1:
                currency = st.selectbox("Currency", [c[0] for c in CURRENCIES])
            with col2:
                exchange_rate = st.number_input("Exchange Rate", value=1.0, min_value=0.01, step=0.01)
            
            submitted = st.form_submit_button("Save", use_container_width=True)
            
            if submitted:
                if amount > 0 and category_id:
                    tx_id = db.add_transaction(
                        transaction_date=str(tx_date),
                        amount=amount,
                        tx_type=tx_type,
                        category_id=category_id,
                        description=description,
                        payment_method=payment,
                        currency=currency,
                        exchange_rate=exchange_rate
                    )
                    st.success(f"Transaction #{tx_id} saved")
                    st.rerun()
                else:
                    st.error("Enter amount and category")
    
    with tab3:
        st.subheader("Import from CSV")
        
        st.markdown("""
        Expected CSV format:
        - transaction_date (YYYY-MM-DD)
        - amount
        - type (income/expense)
        - category_id
        - description (optional)
        """)
        
        uploaded_file = st.file_uploader("Select CSV file", type=['csv'])
        
        if uploaded_file:
            try:
                df = pd.read_csv(uploaded_file)
                st.write(f"{len(df)} rows loaded")
                st.dataframe(df.head(10))
                
                if st.button("Import"):
                    success_count = 0
                    for _, row in df.iterrows():
                        try:
                            db.add_transaction(
                                transaction_date=str(row['transaction_date']),
                                amount=float(row['amount']),
                                tx_type=row['type'],
                                category_id=int(row['category_id']),
                                description=row.get('description', ''),
                                payment_method=row.get('payment_method', '')
                            )
                            success_count += 1
                        except Exception as e:
                            st.warning(f"Row error: {e}")
                    
                    st.success(f"{success_count}/{len(df)} transactions imported")
            except Exception as e:
                st.error(f"CSV error: {e}")


def render_budgets(month: str):
    # renders budgets page
    st.markdown('<p class="main-header">Budget Management</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    tab1, tab2 = st.tabs(["Status", "Set Budget"])
    
    with tab1:
        st.subheader(f"{get_month_name(month)} Budget Status")
        
        budget_data = analytics.budget_vs_actual(month)
        
        if budget_data:
            with_budget = [b for b in budget_data if b['budget'] > 0]
            
            if with_budget:
                total_budget = sum(b['budget'] for b in with_budget)
                total_actual = sum(b['actual'] for b in with_budget)
                overall_pct = (total_actual / total_budget * 100) if total_budget > 0 else 0
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Total Budget", format_currency(total_budget))
                with col2:
                    st.metric("Total Spent", format_currency(total_actual))
                with col3:
                    st.metric("Usage", f"{overall_pct:.0f}%")
                
                st.markdown("---")
                
                # chart
                fig, ax = plt.subplots(figsize=(12, 6))
                
                categories = [b['category_name'][:20] for b in with_budget]
                budget_vals = [b['budget'] for b in with_budget]
                actual_vals = [b['actual'] for b in with_budget]
                
                x = range(len(categories))
                width = 0.35
                
                ax.bar([i - width/2 for i in x], budget_vals, width, label='Budget', color='#4CAF50', alpha=0.8)
                ax.bar([i + width/2 for i in x], actual_vals, width, label='Actual', color='#2196F3', alpha=0.8)
                
                ax.set_ylabel('Amount (TRY)')
                ax.set_title('Budget vs Actual by Category')
                ax.set_xticks(x)
                ax.set_xticklabels(categories, rotation=45, ha='right')
                ax.legend()
                
                plt.tight_layout()
                st.pyplot(fig)
                plt.close()
                
                # table
                st.markdown("---")
                st.subheader("Details")
                
                df = pd.DataFrame(with_budget)
                df['budget'] = df['budget'].apply(lambda x: f"{x:,.0f}")
                df['actual'] = df['actual'].apply(lambda x: f"{x:,.0f}")
                df['remaining'] = df['remaining'].apply(lambda x: f"{x:,.0f}")
                df['pct_used'] = df['pct_used'].apply(lambda x: f"{x:.0f}%")
                
                st.dataframe(
                    df[['category_name', 'budget', 'actual', 'remaining', 'pct_used', 'status_label']].rename(columns={
                        'category_name': 'Category',
                        'budget': 'Budget',
                        'actual': 'Actual',
                        'remaining': 'Remaining',
                        'pct_used': 'Used',
                        'status_label': 'Status'
                    }),
                    hide_index=True,
                    use_container_width=True
                )
            else:
                st.info("No budgets defined. Use 'Set Budget' tab to create budgets.")
        else:
            st.info("No data.")
    
    with tab2:
        st.subheader("Set Budget")
        
        with st.form("set_budget"):
            col1, col2 = st.columns(2)
            
            with col1:
                categories = db.get_categories_by_type('expense')
                category_options = {c['name']: c['id'] for c in categories}
                category_name = st.selectbox("Category", options=list(category_options.keys()))
                category_id = category_options.get(category_name)
            
            with col2:
                months = get_month_range(12)
                month_options = {get_month_name(m): m for m in months}
                budget_month_name = st.selectbox("Month", options=list(month_options.keys()))
                budget_month = month_options[budget_month_name]
            
            budget_amount = st.number_input("Amount (TRY)", min_value=0.0, step=100.0)
            notes = st.text_input("Notes (optional)")
            
            submitted = st.form_submit_button("Save", use_container_width=True)
            
            if submitted:
                if category_id and budget_amount > 0:
                    db.set_budget(
                        category_id=category_id,
                        month=budget_month,
                        amount=budget_amount,
                        notes=notes
                    )
                    st.success(f"Budget saved: {category_name} for {budget_month_name}")
                    st.rerun()
                else:
                    st.error("Enter category and amount")


def render_reports(month: str):
    # renders reports page
    st.markdown('<p class="main-header">Reports</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    tab1, tab2, tab3, tab4 = st.tabs(["Monthly", "Trends", "Vendors", "Export"])
    
    with tab1:
        st.subheader(f"{get_month_name(month)} Monthly Report")
        
        summary = analytics.monthly_summary(month)
        breakdown = analytics.category_breakdown(month, 'expense')
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Income", format_currency(summary['total_income']))
        with col2:
            st.metric("Expense", format_currency(summary['total_expense']))
        with col3:
            st.metric("Net", format_currency(summary['net_cashflow']))
        
        if breakdown:
            st.markdown("---")
            
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
            
            labels = [b['category'][:15] for b in breakdown[:8]]
            sizes = [b['amount'] for b in breakdown[:8]]
            colors = plt.cm.Set3([i/8 for i in range(8)])
            
            ax1.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
            ax1.set_title('Expense Distribution')
            
            ax2.barh(labels[::-1], sizes[::-1], color='#2196F3')
            ax2.set_xlabel('Amount (TRY)')
            ax2.set_title('Expenses by Category')
            
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()
    
    with tab2:
        st.subheader("6-Month Trend Analysis")
        
        trend_df = analytics.trend_analysis(6)
        
        if not trend_df.empty:
            fig, ax = plt.subplots(figsize=(12, 6))
            
            months = trend_df['month'].tolist()
            income = trend_df['income'].tolist()
            expense = trend_df['expense'].tolist()
            net = trend_df['net'].tolist()
            
            ax.plot(months, income, marker='o', label='Income', linewidth=2, color='#4CAF50')
            ax.plot(months, expense, marker='o', label='Expense', linewidth=2, color='#f44336')
            ax.plot(months, net, marker='s', label='Net', linewidth=2, linestyle='--', color='#2196F3')
            
            ax.set_xlabel('Month')
            ax.set_ylabel('Amount (TRY)')
            ax.set_title('Monthly Income/Expense Trend')
            ax.legend()
            ax.grid(True, alpha=0.3)
            
            plt.xticks(rotation=45, ha='right')
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()
            
            st.markdown("---")
            trend_df['income'] = trend_df['income'].apply(lambda x: f"{x:,.0f}")
            trend_df['expense'] = trend_df['expense'].apply(lambda x: f"{x:,.0f}")
            trend_df['net'] = trend_df['net'].apply(lambda x: f"{x:,.0f}")
            
            st.dataframe(
                trend_df[['month', 'income', 'expense', 'net']].rename(columns={
                    'month': 'Month', 'income': 'Income', 'expense': 'Expense', 'net': 'Net'
                }),
                hide_index=True,
                use_container_width=True
            )
        else:
            st.info("No trend data available.")
    
    with tab3:
        st.subheader("Vendor Analysis")
        
        vendors = analytics.top_vendors(month, 15)
        
        if vendors:
            fig, ax = plt.subplots(figsize=(10, 6))
            
            vendor_names = [v['vendor'][:20] for v in vendors[:10]]
            amounts = [v['amount'] for v in vendors[:10]]
            
            ax.barh(vendor_names[::-1], amounts[::-1], color='#FF9800')
            ax.set_xlabel('Spend (TRY)')
            ax.set_title(f'{get_month_name(month)} - Top Vendors')
            
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()
            
            df = pd.DataFrame(vendors)
            df['amount'] = df['amount'].apply(lambda x: f"{x:,.0f}")
            st.dataframe(
                df[['vendor', 'amount', 'count']].rename(columns={
                    'vendor': 'Vendor', 'amount': 'Total Spend', 'count': 'Transactions'
                }),
                hide_index=True,
                use_container_width=True
            )
        else:
            st.info("No vendor data.")
    
    with tab4:
        st.subheader("Export Data")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Monthly Summary**")
            summary = analytics.monthly_summary(month)
            summary_df = pd.DataFrame([summary])
            csv = summary_df.to_csv(index=False).encode('utf-8')
            st.download_button("Download Summary (CSV)", csv, f"summary_{month}.csv", "text/csv")
        
        with col2:
            st.markdown("**All Transactions**")
            all_tx = db.get_all_transactions(limit=10000)
            if all_tx:
                tx_df = pd.DataFrame(all_tx)
                csv = tx_df.to_csv(index=False).encode('utf-8')
                st.download_button("Download Transactions (CSV)", csv, "transactions.csv", "text/csv")
        
        st.markdown("---")
        st.markdown("**Budget Report**")
        budget_data = analytics.budget_vs_actual(month)
        if budget_data:
            budget_df = pd.DataFrame(budget_data)
            csv = budget_df.to_csv(index=False).encode('utf-8')
            st.download_button("Download Budget Report (CSV)", csv, f"budget_{month}.csv", "text/csv")


def main():
    check_database()
    page, selected_month = render_sidebar()
    
    if page == "Overview":
        render_dashboard(selected_month)
    elif page == "Transactions":
        render_transactions(selected_month)
    elif page == "Budgets":
        render_budgets(selected_month)
    elif page == "Reports":
        render_reports(selected_month)


if __name__ == '__main__':
    main()
