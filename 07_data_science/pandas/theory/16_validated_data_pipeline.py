"""Reusable validated data pipeline (synthetic records).

Existing notebooks cover cleaning, joining and memory tuning. Here we
make the input schema, rejected rows and reconciliation explicit.
A many-to-one join should not multiply facts. Unknown dimension keys
are rejected rather than silently counted in the wrong category.
Use integer minor currency units instead of binary floating-point money.
"""
import pandas as pd

def reconcile(orders, products):
    required = {"order_id","sku","quantity","unit_cents"}
    if not required.issubset(orders.columns):
        raise ValueError("Missing order columns")
    if not {"sku","category"}.issubset(products.columns):
        raise ValueError("Missing product columns")
    if products[["sku","category"]].isna().any().any() or products["sku"].duplicated().any():
        raise ValueError("Invalid product dimension")
    frame = orders.copy()
    frame["quantity"] = pd.to_numeric(frame["quantity"],errors="coerce")
    frame["unit_cents"] = pd.to_numeric(frame["unit_cents"],errors="coerce")
    valid = (frame["order_id"].notna() & frame["sku"].notna()
             & ~frame["order_id"].duplicated(keep=False)
             & frame["quantity"].between(1,10000)
             & frame["unit_cents"].between(0,10000000)
             & frame["quantity"].mod(1).eq(0)
             & frame["unit_cents"].mod(1).eq(0)).fillna(False)
    rejected = frame.loc[~valid].assign(reason="invalid_or_duplicate")
    clean = frame.loc[valid].copy()
    clean[["quantity","unit_cents"]] = clean[["quantity","unit_cents"]].astype("int64")
    joined = clean.merge(products[["sku","category"]],on="sku",how="left",
                         validate="many_to_one",indicator=True)
    unknown = joined.loc[joined["_merge"].eq("left_only"),frame.columns].assign(reason="unknown_sku")
    rejected = pd.concat([rejected,unknown],ignore_index=True)
    accepted = joined.loc[joined["_merge"].eq("both")].drop(columns="_merge").copy()
    accepted["revenue_cents"] = accepted["quantity"] * accepted["unit_cents"]
    assert len(accepted)+len(rejected) == len(orders)
    report = accepted.groupby("category")["revenue_cents"].sum().sort_index()
    assert int(report.sum()) == int(accepted["revenue_cents"].sum())
    return accepted,rejected,report

def main():
    orders = pd.DataFrame({
        "order_id":[1,2,3,4,4,5,6],"sku":["a","b","x","a","b","a","b"],
        "quantity":[2,1,1,1,2,"bad",1.5],"unit_cents":[500,200,100,500,200,500,200]})
    products = pd.DataFrame({"sku":["a","b"],"category":["books","food"]})
    before = orders.copy(deep=True)
    accepted,rejected,report = reconcile(orders,products)
    assert accepted["order_id"].tolist() == [1,2]
    assert len(rejected) == 5
    assert report.to_dict() == {"books":1000,"food":200}
    pd.testing.assert_frame_equal(orders,before)
    try:
        reconcile(orders,pd.concat([products,products]))
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate dimension keys accepted")
    print("Validated Pandas pipeline and reconciliation checks passed")

if __name__ == "__main__":
    main()
