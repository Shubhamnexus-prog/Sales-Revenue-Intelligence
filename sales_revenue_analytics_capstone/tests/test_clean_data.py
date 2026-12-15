import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from clean_data import clean_sales

def test_clean_sales_has_required_columns():
    df = clean_sales()
    required = {"order_id","order_date","customer_id","revenue","profit","profit_margin"}
    assert required.issubset(df.columns)

def test_clean_sales_no_duplicate_orders_or_nonpositive_quantity():
    df = clean_sales()
    assert df.order_id.is_unique
    assert (df.quantity > 0).all()
