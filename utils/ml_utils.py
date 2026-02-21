import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score


def load_df_fe(path="../data/df_fe.csv"):
    return pd.read_csv(path)


def load_raw_data(path="../data/king_ country_ houses_aa.csv"):
    return pd.read_csv(path)


def eval_single_model(model, X, y, name, cv=3):
    r2 = cross_val_score(model, X, y, cv=cv, scoring="r2")
    mae = -cross_val_score(model, X, y, cv=cv, scoring="neg_mean_absolute_error")
    print(
        f"{name:20s} | "
        f"R2: {r2.mean():.4f} ± {r2.std():.4f} | "
        f"MAE: {mae.mean():.2f} ± {mae.std():.2f}"
    )


def reg_eval(X_train, y_train, model):
    y_pred_train = model.predict(X_train)
    r2 = float(round(r2_score(y_train, y_pred_train), 3))
    rmse = float(round(np.sqrt(mean_squared_error(y_train, y_pred_train)), 3))
    mae = float(round(mean_absolute_error(y_train, y_pred_train), 3))
    reg_scores = pd.DataFrame([r2, rmse, mae], index=["r2_score", "RMSE", "MAE"])
    return reg_scores.T


def regression_metrics(y_true, y_pred):
    return {
        "r2": float(r2_score(y_true, y_pred)),
        "mae": float(mean_absolute_error(y_true, y_pred)),
        "rmse": float(np.sqrt(mean_squared_error(y_true, y_pred))),
        "mse": float(mean_squared_error(y_true, y_pred)),
    }


def metric_results(y_train, y_train_pred, y_test, y_test_pred, ndigits=2):
    train = regression_metrics(y_train, y_train_pred)
    test = regression_metrics(y_test, y_test_pred)
    table = pd.DataFrame(
        [
            [">0.7", "low", "low", "low"],
            [train["r2"], train["rmse"], train["mae"], train["mse"]],
            [test["r2"], test["rmse"], test["mae"], test["mse"]],
            [
                train["r2"] - test["r2"],
                train["rmse"] - test["rmse"],
                train["mae"] - test["mae"],
                train["mse"] - test["mse"],
            ],
        ],
        index=["optimal", "train", "test", "diff"],
        columns=["R²", "RMSE", "MAE", "MSE"],
    )
    table.loc[["train", "test", "diff"]] = (
        table.loc[["train", "test", "diff"]].astype(float).round(ndigits)
    )
    return table


def haversine_distance(lat1, lon1, lat2, lon2):
    earth_radius_km = 6371
    phi1, phi2 = np.radians(lat1), np.radians(lat2)
    dphi = np.radians(lat2 - lat1)
    dlambda = np.radians(lon2 - lon1)
    a = np.sin(dphi / 2) ** 2 + np.cos(phi1) * np.cos(phi2) * np.sin(dlambda / 2) ** 2
    return 2 * earth_radius_km * np.arctan2(np.sqrt(a), np.sqrt(1 - a))


def add_distance_to_seattle(df, lat_col="lat", lon_col="long", output_col="dist_seattle"):
    seattle_lat, seattle_lon = 47.6062, -122.3321
    df[output_col] = haversine_distance(df[lat_col], df[lon_col], seattle_lat, seattle_lon)
    return df
