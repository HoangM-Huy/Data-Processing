"""Thành phần tiền xử lý tái sử dụng được cho dự án Rain in Australia (dữ liệu bảng).

Đặt file này trong thư mục ``book/`` cạnh ``02_preprocessing_tabular.ipynb``. Notebook import các lớp ở đây
và in lại mã nguồn của chúng bằng ``inspect.getsource`` để người đọc thấy rõ cài đặt.

Nguyên tắc chống rò rỉ dữ liệu: mọi lớp đều theo giao thức ``fit`` (chỉ trên Train) / ``transform``.
Riêng Target Encoding có ``fit_transform`` trả về giá trị *out-of-fold* cho chính tập Train.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.experimental import enable_iterative_imputer  # noqa: F401  (bắt buộc trước khi import IterativeImputer)
from sklearn.impute import IterativeImputer
from sklearn.model_selection import KFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (
    FunctionTransformer,
    MinMaxScaler,
    OneHotEncoder,
    OrdinalEncoder,
    PowerTransformer,
    QuantileTransformer,
    RobustScaler,
    StandardScaler,
)

# --------------------------------------------------------------------------------------
# Hằng số miền giá trị vật lý (lower, upper); None nghĩa là không chặn phía đó
# --------------------------------------------------------------------------------------
PHYSICAL_BOUNDS = {
    "Rainfall": (0.0, None),
    "Evaporation": (0.0, None),
    "Sunshine": (0.0, None),
    "WindGustSpeed": (0.0, None),
    "WindSpeed9am": (0.0, None),
    "WindSpeed3pm": (0.0, None),
    "Humidity9am": (0.0, 100.0),
    "Humidity3pm": (0.0, 100.0),
    "Cloud9am": (0.0, 9.0),
    "Cloud3pm": (0.0, 9.0),
}

COMPASS_16 = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
              "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]


# --------------------------------------------------------------------------------------
# 1. Điền khuyết MICE có chặn miền giá trị
# --------------------------------------------------------------------------------------
class BoundedMICE(BaseEstimator, TransformerMixin):
    """StandardScaler -> IterativeImputer (MICE) -> inverse_transform -> chặn miền vật lý."""

    def __init__(self, bounds=None, max_iter=10, tol=1e-2, random_state=42):
        self.bounds = bounds
        self.max_iter = max_iter
        self.tol = tol
        self.random_state = random_state

    def _new_imputer(self):
        return IterativeImputer(max_iter=self.max_iter, tol=self.tol, random_state=self.random_state)

    def _finish(self, Z, index):
        out = pd.DataFrame(self.scaler_.inverse_transform(Z), columns=self.columns_, index=index)
        for col, (lo, hi) in (self.bounds or {}).items():
            if col in out.columns:
                out[col] = out[col].clip(lower=lo, upper=hi)
        return out

    def fit(self, X, y=None):
        X = pd.DataFrame(X)
        self.columns_ = list(X.columns)
        self.scaler_ = StandardScaler().fit(X)
        self.imputer_ = self._new_imputer().fit(self.scaler_.transform(X))
        return self

    def fit_transform(self, X, y=None):
        X = pd.DataFrame(X)
        self.columns_ = list(X.columns)
        self.scaler_ = StandardScaler().fit(X)
        self.imputer_ = self._new_imputer()
        Z = self.imputer_.fit_transform(self.scaler_.transform(X))
        return self._finish(Z, X.index)

    def transform(self, X):
        X = pd.DataFrame(X)[self.columns_]
        Z = self.imputer_.transform(self.scaler_.transform(X))
        return self._finish(Z, X.index)


# --------------------------------------------------------------------------------------
# 2. Chuẩn hóa kết hợp (Hybrid ColumnTransformer)
# --------------------------------------------------------------------------------------
def make_heavy_tail_transformer(name, random_state=42):
    """Các ứng viên biến đổi cho biến lệch phải cực mạnh, đều cho đầu ra xấp xỉ thang đơn vị."""
    if name == "quantile_normal":
        return QuantileTransformer(n_quantiles=1000, output_distribution="normal", random_state=random_state)
    if name == "log1p_standard":
        return Pipeline([("log1p", FunctionTransformer(np.log1p)), ("scale", StandardScaler())])
    if name == "yeo_johnson":
        return PowerTransformer(method="yeo-johnson", standardize=True)
    raise ValueError(f"Không hỗ trợ biến đổi: {name}")


def build_hybrid_scaler(heavy_tail_choice, robust_cols, standard_cols, discrete_cols, random_state=42):
    """Trả về (ColumnTransformer, danh sách cột theo thứ tự đầu ra)."""
    transformers, order = [], []
    for col, name in heavy_tail_choice.items():
        transformers.append((f"heavy_{col}", make_heavy_tail_transformer(name, random_state), [col]))
        order.append(col)
    transformers += [
        ("robust", RobustScaler(), list(robust_cols)),
        ("standard", StandardScaler(), list(standard_cols)),
        ("minmax_discrete", MinMaxScaler(), list(discrete_cols)),
    ]
    order += list(robust_cols) + list(standard_cols) + list(discrete_cols)
    ct = ColumnTransformer(transformers, remainder="drop", verbose_feature_names_out=False)
    return ct, order


# --------------------------------------------------------------------------------------
# 3. Các bộ mã hóa biến phân loại (đều nhận/trả DataFrame, có source_map_ cột mã hóa -> biến gốc)
# --------------------------------------------------------------------------------------
class OneHotFrame(BaseEstimator, TransformerMixin):
    """One-Hot (bỏ mức đầu tiên để tránh bẫy biến giả); giá trị lạ ở Test -> toàn 0."""

    def __init__(self, drop_first=True):
        self.drop_first = drop_first

    def fit(self, X, y=None):
        X = pd.DataFrame(X).astype(str)
        self.columns_ = list(X.columns)
        self.enc_ = OneHotEncoder(drop="first" if self.drop_first else None,
                                  handle_unknown="ignore", sparse_output=False).fit(X)
        self.feature_names_ = list(self.enc_.get_feature_names_out(self.columns_))
        self.source_map_, pos = {}, 0
        for col, cats in zip(self.columns_, self.enc_.categories_):
            n_out = len(cats) - (1 if self.drop_first else 0)
            for name in self.feature_names_[pos:pos + n_out]:
                self.source_map_[name] = col
            pos += n_out
        return self

    def transform(self, X):
        X = pd.DataFrame(X)[self.columns_].astype(str)
        return pd.DataFrame(self.enc_.transform(X), columns=self.feature_names_, index=X.index)


class OrdinalFrame(BaseEstimator, TransformerMixin):
    """Ordinal theo thứ tự do người dùng chỉ định (hoặc thứ tự bảng chữ cái nếu không chỉ định)."""

    def __init__(self, orders=None):
        self.orders = orders

    def fit(self, X, y=None):
        X = pd.DataFrame(X).astype(str)
        self.columns_ = list(X.columns)
        cats = []
        for col in self.columns_:
            seen = sorted(X[col].unique())
            given = list((self.orders or {}).get(col, []))
            cats.append(given + [c for c in seen if c not in given] if given else seen)
        self.enc_ = OrdinalEncoder(categories=cats, handle_unknown="use_encoded_value", unknown_value=-1).fit(X)
        self.feature_names_ = [f"{c}_ord" for c in self.columns_]
        self.source_map_ = dict(zip(self.feature_names_, self.columns_))
        return self

    def transform(self, X):
        X = pd.DataFrame(X)[self.columns_].astype(str)
        return pd.DataFrame(self.enc_.transform(X), columns=self.feature_names_, index=X.index)


class FrequencyEncoder(BaseEstimator, TransformerMixin):
    """Thay mỗi mức bằng tần suất tương đối của nó trên Train; mức lạ -> 0."""

    def fit(self, X, y=None):
        X = pd.DataFrame(X).astype(str)
        self.columns_ = list(X.columns)
        self.freq_ = {c: X[c].value_counts(normalize=True).to_dict() for c in self.columns_}
        self.feature_names_ = [f"{c}_freq" for c in self.columns_]
        self.source_map_ = dict(zip(self.feature_names_, self.columns_))
        return self

    def transform(self, X):
        X = pd.DataFrame(X)[self.columns_].astype(str)
        out = {f"{c}_freq": X[c].map(self.freq_[c]).fillna(0.0).astype(float) for c in self.columns_}
        return pd.DataFrame(out, index=X.index)[self.feature_names_]


class BinaryEncoder(BaseEstimator, TransformerMixin):
    """Binary Encoding: chỉ số nguyên của mức (bắt đầu từ 1; 0 dành cho mức lạ) được viết dưới dạng nhị phân,
    mỗi bit là một cột. K mức -> ceil(log2(K + 1)) cột (49 trạm -> 6 cột thay vì 48 cột One-Hot)."""

    def fit(self, X, y=None):
        X = pd.DataFrame(X).astype(str)
        self.columns_ = list(X.columns)
        self.maps_ = {c: {cat: i + 1 for i, cat in enumerate(sorted(X[c].unique()))} for c in self.columns_}
        self.n_bits_ = {c: int(np.ceil(np.log2(len(self.maps_[c]) + 1))) for c in self.columns_}
        self.feature_names_ = [f"{c}_bin{b}" for c in self.columns_ for b in range(self.n_bits_[c])]
        self.source_map_ = {f"{c}_bin{b}": c for c in self.columns_ for b in range(self.n_bits_[c])}
        return self

    def transform(self, X):
        X = pd.DataFrame(X)[self.columns_].astype(str)
        out = {}
        for c in self.columns_:
            idx = X[c].map(self.maps_[c]).fillna(0).astype(int).to_numpy()
            for b in range(self.n_bits_[c]):
                out[f"{c}_bin{b}"] = ((idx >> b) & 1).astype(float)
        return pd.DataFrame(out, index=X.index)[self.feature_names_]


class OOFTargetEncoder(BaseEstimator, TransformerMixin):
    """Target (mean) Encoding có làm mượt và cross-validation chống rò rỉ nhãn.

    enc(c) = (sum_y(c) + m * prior) / (n(c) + m)         (m = smoothing)

    * ``fit_transform`` (dùng cho Train): mỗi dòng được mã hóa bằng bảng thống kê tính trên các fold KHÁC
      (out-of-fold), nên nhãn của chính dòng đó không bao giờ tham gia vào giá trị mã hóa của nó.
    * ``transform`` (dùng cho Test): dùng bảng thống kê tính trên toàn bộ Train; mức lạ -> prior."""

    def __init__(self, smoothing=20.0, n_splits=5, random_state=42):
        self.smoothing = smoothing
        self.n_splits = n_splits
        self.random_state = random_state

    def _stats(self, x, y, prior):
        g = pd.DataFrame({"x": x, "y": y}).groupby("x")["y"].agg(["sum", "count"])
        return ((g["sum"] + self.smoothing * prior) / (g["count"] + self.smoothing)).to_dict()

    def fit(self, X, y):
        X = pd.DataFrame(X).astype(str)
        y = np.asarray(y, dtype=float)
        self.columns_ = list(X.columns)
        self.prior_ = float(y.mean())
        self.maps_ = {c: self._stats(X[c].to_numpy(), y, self.prior_) for c in self.columns_}
        self.feature_names_ = [f"{c}_te" for c in self.columns_]
        self.source_map_ = dict(zip(self.feature_names_, self.columns_))
        return self

    def transform(self, X):
        X = pd.DataFrame(X)[self.columns_].astype(str)
        out = {f"{c}_te": X[c].map(self.maps_[c]).fillna(self.prior_).astype(float) for c in self.columns_}
        return pd.DataFrame(out, index=X.index)[self.feature_names_]

    def fit_transform(self, X, y):
        X = pd.DataFrame(X).astype(str)
        y = np.asarray(y, dtype=float)
        self.fit(X, y)
        oof = np.zeros((len(X), len(self.columns_)))
        kf = KFold(n_splits=self.n_splits, shuffle=True, random_state=self.random_state)
        for tr, va in kf.split(X):
            prior = float(y[tr].mean())
            for j, c in enumerate(self.columns_):
                m = self._stats(X[c].to_numpy()[tr], y[tr], prior)
                oof[va, j] = X[c].iloc[va].map(m).fillna(prior).to_numpy(dtype=float)
        return pd.DataFrame(oof, columns=self.feature_names_, index=X.index)


def make_encoder(method, ordinal_orders=None, smoothing=20.0, n_splits=5, random_state=42):
    """Tạo bộ mã hóa theo tên: onehot | ordinal | target | binary | frequency."""
    if method == "onehot":
        return OneHotFrame()
    if method == "ordinal":
        return OrdinalFrame(orders=ordinal_orders)
    if method == "target":
        return OOFTargetEncoder(smoothing=smoothing, n_splits=n_splits, random_state=random_state)
    if method == "binary":
        return BinaryEncoder()
    if method == "frequency":
        return FrequencyEncoder()
    raise ValueError(f"Không hỗ trợ phương pháp mã hóa: {method}")


def _fit_encoder(enc, method, X, y):
    """Trả về đầu ra mã hóa của tập dùng để fit (out-of-fold nếu là Target Encoding)."""
    if method == "target":
        return enc.fit_transform(X, y)
    return enc.fit(X, y).transform(X)


def encode_blocks(blocks, cat_fit, y_fit, cat_apply_list, ordinal_orders=None, random_state=42):
    """Mã hóa nhiều khối cột: blocks = [(method, [cột...]), ...].
    Fit chỉ trên ``cat_fit``; trả về (đầu ra tập fit, [đầu ra các tập áp dụng], source_map)."""
    fit_parts, apply_parts, source_map = [], [[] for _ in cat_apply_list], {}
    for method, cols in blocks:
        enc = make_encoder(method, ordinal_orders=ordinal_orders, random_state=random_state)
        fit_parts.append(_fit_encoder(enc, method, cat_fit[cols], y_fit))
        for i, ca in enumerate(cat_apply_list):
            apply_parts[i].append(enc.transform(ca[cols]))
        source_map.update(enc.source_map_)
    return pd.concat(fit_parts, axis=1), [pd.concat(p, axis=1) for p in apply_parts], source_map


# --------------------------------------------------------------------------------------
# 4. VIF
# --------------------------------------------------------------------------------------
def compute_vif(frame):
    """VIF_j = phần tử chéo thứ j của nghịch đảo ma trận tương quan (cột hằng bị loại)."""
    frame = frame.loc[:, frame.std(ddof=0) > 0]
    corr = np.corrcoef(frame.to_numpy(dtype=float), rowvar=False)
    return pd.Series(np.diag(np.linalg.pinv(corr)), index=frame.columns)


# --------------------------------------------------------------------------------------
# 5. Bộ tiền xử lý hoàn chỉnh (Raw X -> ma trận đặc trưng cuối), tương thích sklearn Pipeline
# --------------------------------------------------------------------------------------
class WeatherPreprocessor(BaseEstimator, TransformerMixin):
    """Điền khuyết (MICE + nhãn 'Missing') -> chuẩn hóa kết hợp -> mã hóa -> (cờ khuyết) -> chọn đặc trưng."""

    def __init__(self, num_cols, cat_cols, robust_cols, standard_cols, discrete_cols, heavy_tail_choice,
                 encoding_blocks, flag_cols=None, selected_features=None, bounds=None,
                 ordinal_orders=None, random_state=42):
        self.num_cols = num_cols
        self.cat_cols = cat_cols
        self.robust_cols = robust_cols
        self.standard_cols = standard_cols
        self.discrete_cols = discrete_cols
        self.heavy_tail_choice = heavy_tail_choice
        self.encoding_blocks = encoding_blocks
        self.flag_cols = flag_cols
        self.selected_features = selected_features
        self.bounds = bounds
        self.ordinal_orders = ordinal_orders
        self.random_state = random_state

    # -- các bước dùng chung --------------------------------------------------------------
    def _cat_impute(self, X):
        return pd.DataFrame({c: X[c].fillna("Missing").astype(str) for c in self.cat_cols}, index=X.index)

    def _flags(self, X):
        cols = list(self.flag_cols or [])
        return X[cols].isna().astype(int).add_suffix("_is_missing") if cols else pd.DataFrame(index=X.index)

    def _finish(self, parts):
        out = pd.concat(parts, axis=1)
        if self.selected_features is not None:
            out = out[list(self.selected_features)]
        return out

    # -- API sklearn -----------------------------------------------------------------------
    def fit_transform(self, X, y):
        y_arr = np.asarray(y)
        self.mice_ = BoundedMICE(bounds=self.bounds, random_state=self.random_state)
        num_imp = self.mice_.fit_transform(X[self.num_cols])
        self.scaler_, self.scaled_order_ = build_hybrid_scaler(self.heavy_tail_choice, self.robust_cols,
                                                               self.standard_cols, self.discrete_cols,
                                                               self.random_state)
        num_scaled = pd.DataFrame(self.scaler_.fit_transform(num_imp), columns=self.scaled_order_,
                                  index=X.index)[self.num_cols]

        cat_imp = self._cat_impute(X)
        self.encoders_, parts = [], [num_scaled]
        for method, cols in self.encoding_blocks:
            enc = make_encoder(method, ordinal_orders=self.ordinal_orders, random_state=self.random_state)
            parts.append(_fit_encoder(enc, method, cat_imp[cols], y_arr))
            self.encoders_.append((method, cols, enc))
        parts.append(self._flags(X))
        out = self._finish(parts)
        self.feature_names_ = list(out.columns)
        return out

    def fit(self, X, y):
        self.fit_transform(X, y)
        return self

    def transform(self, X):
        num_imp = self.mice_.transform(X[self.num_cols])
        num_scaled = pd.DataFrame(self.scaler_.transform(num_imp), columns=self.scaled_order_,
                                  index=X.index)[self.num_cols]
        cat_imp = self._cat_impute(X)
        parts = [num_scaled] + [enc.transform(cat_imp[cols]) for _, cols, enc in self.encoders_]
        parts.append(self._flags(X))
        return self._finish(parts)

    def get_feature_names_out(self, input_features=None):
        return np.asarray(self.feature_names_, dtype=object)
