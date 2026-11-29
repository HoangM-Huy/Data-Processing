# Báo cáo đồ án tiền xử lý dữ liệu

## Thông tin sinh viên

- Họ và tên: Hoàng Minh Huy
- MSSV: 24127278
- Email: hmhuy2428@clc.fitus.edu.vn

## Tổng quan

Báo cáo trình bày quy trình tiền xử lý dữ liệu dạng bảng cho tập dữ liệu
**Rain in Australia (`weatherAUS.csv`)**.

- Số dòng sau khi lọc nhãn: **[Điền số dòng]**
- Số thuộc tính số: **[Điền số lượng]**
- Số thuộc tính phân loại: **[Điền số lượng]**
- Tỉ lệ lớp thiểu số: **[Điền tỉ lệ]**

## Cấu trúc báo cáo

1. [EDA dữ liệu bảng](./01_EDA_tabular.ipynb)
2. [Tiền xử lý và kỹ thuật đặc trưng](./02_preprocessing_tabular.ipynb)

## Tóm tắt kết quả

### Phân tích khám phá dữ liệu

- Phân phối của các thuộc tính số và kết quả kiểm định phân phối: **[Điền]**
- Các cặp thuộc tính có tương quan hoặc đa cộng tuyến cao: **[Điền]**
- Tỉ lệ thiếu dữ liệu và cơ chế thiếu dữ liệu: **[Điền]**
- Kết quả Little's MCAR test: **[Điền]**
- Tỉ lệ mất cân bằng lớp: **[Điền]**

### Điền giá trị thiếu

So sánh Mean, Median, Mode, k-NN và MICE.

- Phương pháp tốt nhất: **[Điền]**
- RMSE chuẩn hóa: **[Điền]**
- RMSE theo đơn vị gốc: **[Điền]**
- Nhận xét về thiếu dữ liệu theo trạm: **[Điền]**

### Ngoại lai

So sánh IQR, Z-score, Isolation Forest, LOF và DBSCAN.

- Tỉ lệ ngoại lai của mỗi phương pháp: **[Điền]**
- Jaccard similarity đáng chú ý: **[Điền]**
- Kết quả kiểm định KS: **[Điền]**
- Quyết định xử lý ngoại lai: **[Điền]**

### Chuẩn hóa dữ liệu

So sánh Min-Max, Z-score, Robust Scaling và Quantile Transform.

- Phương pháp chuẩn hóa được chọn: **[Điền]**
- Kết quả kiểm định Levene: **[Điền]**
- Nhận xét từ violin plot: **[Điền]**
- Scaling kết hợp cho từng nhóm biến: **[Điền]**

### Mã hóa biến phân loại

So sánh One-Hot, Ordinal, Target Encoding, Binary Encoding và Frequency Encoding.

- Phương pháp mã hóa được chọn: **[Điền]**
- Lý do chọn: **[Điền]**
- Chỉ số VIF trước và sau mã hóa: **[Điền]**
- Biện pháp chống target leakage: **[Điền]**

### Lựa chọn và giảm chiều đặc trưng

- ANOVA F-test và Chi-square test: **[Điền]**
- Mutual Information: **[Điền]**
- Random Forest và Gradient Boosting feature importance: **[Điền]**
- RFECV: **[Điền]**
- PCA và t-SNE: **[Điền]**
- UMAP: **[Điền]**
- Số đặc trưng tốt nhất và CV F1 tương ứng: **[Điền]**

## Pipeline hoàn chỉnh

- Điền khuyết số: **[Điền]**
- Điền khuyết phân loại: **[Điền]**
- Chuẩn hóa: **[Điền]**
- Mã hóa: **[Điền]**
- Cờ khuyết: **[Điền]**
- Lựa chọn đặc trưng: **[Điền]**
- Mô hình cuối: **[Điền]**

## Kết quả trên tập Test

- F1: **[Điền]**
- Precision: **[Điền]**
- Recall: **[Điền]**
- AUC-ROC: **[Điền]**
- Ma trận nhầm lẫn: **[Điền]**

## Xử lý mất cân bằng lớp

Nếu triển khai `[Nâng cao]`, so sánh Baseline, SMOTE, ADASYN và Random Under-sampling
trên tập Test chưa tái cân bằng.

| Phương pháp | Precision | Recall | F1-macro | AUC-ROC |
|---|---:|---:|---:|---:|
| Baseline | [Điền] | [Điền] | [Điền] | [Điền] |
| SMOTE | [Điền] | [Điền] | [Điền] | [Điền] |
| ADASYN | [Điền] | [Điền] | [Điền] | [Điền] |
| Random Under-sampling | [Điền] | [Điền] | [Điền] | [Điền] |

Giải thích vì sao sampling không được thực hiện trước khi chia Train/Test: **[Điền]**

## Kết luận

- Giải pháp tiền xử lý cuối cùng: **[Điền]**
- Đặc trưng quan trọng nhất: **[Điền]**
- Hiệu năng pipeline trên Test: **[Điền]**
- Hạn chế của dữ liệu và phương pháp: **[Điền]**
- Hướng cải thiện tiếp theo: **[Điền]**