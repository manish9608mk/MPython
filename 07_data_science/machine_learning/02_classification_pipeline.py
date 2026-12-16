"""Mixed-type classification with preprocessing inside cross-validation.

Synthetic data only. The held-out test is used after model selection.
All imputation, scaling and encoding fit within the training folds.
No network, dataset downloads, model artifacts or production claims.
"""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, balanced_accuracy_score, confusion_matrix, roc_auc_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def main():
    rng = np.random.default_rng(41)
    n = 360
    usage = rng.normal(size=n)
    support = rng.integers(0,5,size=n).astype(float)
    plan = rng.choice(["basic","plus","pro"],size=n)
    score = usage + .4*support + .8*(plan=="basic") + rng.normal(scale=.5,size=n)
    y = (score > np.quantile(score,.7)).astype(int)
    x = pd.DataFrame({"usage":usage,"support":support,"plan":plan})
    x.loc[::13,"usage"] = np.nan
    x.loc[::19,"plan"] = np.nan
    train,test,yt,yv = train_test_split(x,y,test_size=.25,stratify=y,random_state=42)
    numeric = Pipeline([("impute",SimpleImputer(strategy="median")),("scale",StandardScaler())])
    categorical = Pipeline([("impute",SimpleImputer(strategy="most_frequent")),
                            ("encode",OneHotEncoder(handle_unknown="ignore"))])
    pre = ColumnTransformer([("numeric",numeric,["usage","support"]),
                             ("category",categorical,["plan"])])
    pipeline = Pipeline([("pre",pre),("model",LogisticRegression(max_iter=1000))])
    search = GridSearchCV(pipeline,[
        {"model":[LogisticRegression(max_iter=1000)],"model__C":[.1,1.,10.]},
        {"model":[RandomForestClassifier(n_estimators=40,random_state=42,n_jobs=1)],
         "model__max_depth":[3,6]}],
        scoring="average_precision",cv=StratifiedKFold(3,shuffle=True,random_state=42),
        n_jobs=1,error_score="raise")
    search.fit(train,yt)
    probabilities = search.predict_proba(test)[:,1]
    prediction = search.predict(test)
    baseline = DummyClassifier(strategy="prior").fit(train,yt)
    baseline_ap = average_precision_score(yv,baseline.predict_proba(test)[:,1])
    ap = average_precision_score(yv,probabilities)
    assert probabilities.shape == yv.shape and np.isfinite(probabilities).all()
    assert ((probabilities>=0)&(probabilities<=1)).all()
    assert confusion_matrix(yv,prediction).sum() == len(yv)
    # Synthetic unseen category: encoder must not fail.
    unknown = pd.DataFrame({"usage":[0.],"support":[1.],"plan":["new_plan"]})
    assert search.predict_proba(unknown).shape == (1,2)
    print("Selected:",type(search.best_estimator_.named_steps["model"]).__name__)
    print("Test AP / baseline AP:",round(ap,3),round(baseline_ap,3))
    print("ROC-AUC:",round(roc_auc_score(yv,probabilities),3),
          "Balanced accuracy:",round(balanced_accuracy_score(yv,prediction),3))
    print("Classification pipeline checks passed")

if __name__ == "__main__":
    main()
