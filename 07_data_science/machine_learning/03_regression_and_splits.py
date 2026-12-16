"""Regression model comparison, grouped and chronological validation.

A future prediction cannot use its future labels. Fit transformations
inside the estimator pipeline. Negative sklearn loss scorers are negated
when reporting actual MAE. A gap is a count of samples, not a universal
guarantee of leakage prevention for irregular time series.
"""
import numpy as np
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GroupKFold, TimeSeriesSplit, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

def main():
    rng = np.random.default_rng(19)
    t = np.arange(240)
    known_cycle = np.sin(t*2*np.pi/7)
    y = 20+.08*t+3*known_cycle+rng.normal(0,.4,len(t))
    x = np.column_stack([t,known_cycle])
    train_x,test_x,train_y,test_y = x[:200],x[200:],y[:200],y[200:]
    split = TimeSeriesSplit(n_splits=4,gap=2)
    for a,b in split.split(train_x):
        assert a[-1]+2 < b[0]
    candidates = {
        "mean":DummyRegressor(),
        "ridge":make_pipeline(StandardScaler(),Ridge(alpha=.5)),
        "boosting":HistGradientBoostingRegressor(max_iter=30,random_state=42),
    }
    losses = {name:-cross_val_score(model,train_x,train_y,cv=split,
                                    scoring="neg_mean_absolute_error",n_jobs=1).mean()
              for name,model in candidates.items()}
    name = min(losses,key=losses.get)
    winner = candidates[name].fit(train_x,train_y)
    prediction = winner.predict(test_x)
    mae = mean_absolute_error(test_y,prediction)
    rmse = np.sqrt(mean_squared_error(test_y,prediction))
    assert np.isfinite(prediction).all() and len(prediction)==len(test_y)
    assert rmse+1e-12>=mae>=0
    groups = np.repeat(np.arange(12),3)
    for a,b in GroupKFold(n_splits=3).split(np.zeros((len(groups),1)),groups=groups):
        assert not set(groups[a]) & set(groups[b])
    print("CV MAE:",{key:round(value,3) for key,value in losses.items()})
    print("Selected:",name,"test MAE/RMSE/R2:",round(mae,3),round(rmse,3),round(r2_score(test_y,prediction),3))
    print("Regression and split checks passed")

if __name__ == "__main__":
    main()
