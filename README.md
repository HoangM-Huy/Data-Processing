# Đồ án tiền xử lý dữ liệu

## Thông tin sinh viên

- **Họ và tên:** Hoàng Minh Huy
- **MSSV:** 24127278
- **Đơn vị đào tạo:** Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM (VNU-HCMUS)
- **Kho / Repo:** https://github.com/HoangM-Huy/Data-Processing

---

## Mô tả tập dữ liệu

Đồ án gồm hai phần chính:

1. **Phần (a) — Dữ liệu dạng bảng:** **Rain in Australia (`weatherAUS.csv`)**
   - Dữ liệu quan trắc thời tiết tại nhiều trạm ở Úc, sử dụng cho các bài toán khám phá phân phối/tương quan, phân tích cơ chế thiếu dữ liệu (MCAR / MAR / MNAR), điền khuyết (Mean, Median, Mode, $k$-NN, MICE), phát hiện ngoại lai, chuẩn hóa, mã hóa biến phân loại, lựa chọn đặc trưng chống rò rỉ dữ liệu và xử lý mất cân bằng lớp.

2. **Phần (b) — Dữ liệu văn bản / NLP:** **Women's E-Commerce Clothing Reviews (`Womens Clothing E-Commerce Reviews.csv`)**
   - Tập đánh giá sản phẩm thời trang nữ kèm siêu dữ liệu và nhãn khuyến nghị (`Recommended IND`), sử dụng cho phân tích khám phá văn bản (độ dài theo lớp, TTR, luật Zipf, từ vựng đuôi dài), chuẩn hóa từng bước, tokenization, khảo sát stop words, so sánh stemming/lemmatization, xử lý phủ định (`_NEG`), vector hóa (BoW, TF-IDF, Word2Vec, Sentence Transformer), hợp nhất đặc trưng bảng–văn bản, giảm chiều/chọn đặc trưng (`TruncatedSVD`, $\chi^2$) và thí nghiệm ablation trên tập kiểm tra.

---

## Hướng dẫn cài đặt môi trường

Có hai trường hợp: chỉ build/xuất bản website thì cài MyST ở mục 3; muốn chạy code notebook thì cài môi trường Python và tải dữ liệu theo mục 1–2.

### 1. Môi trường Python (chạy các notebook `.ipynb`)

Khuyến nghị dùng môi trường ảo (`venv` hoặc `uv`) với Python $\ge 3.10$:

```bash
git clone https://github.com/HoangM-Huy/Data-Processing.git
cd Data-Processing
python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Linux / macOS / WSL2:
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Các package trong `requirements.txt` cần thiết khi chạy code trong notebook. Chỉ build website thì không cần cài các package này hay chạy lại notebook.

### 2. Chạy notebook và tải dữ liệu

Thư mục `data/` được Git bỏ qua, vì vậy bản clone mới không có sẵn dữ liệu thô hoặc dữ liệu đã xử lý. Khi chạy các cell khởi tạo dữ liệu:

- `01_EDA_tabular.ipynb` và `02_preprocessing_tabular.ipynb` tự tải dữ liệu thời tiết từ Hugging Face nếu `data/raw/weatherAUS.csv` chưa có.
- `06_text_preprocessing.ipynb` tìm và tải bản dữ liệu reviews từ các mirror trên Hugging Face nếu chưa có file cục bộ. Nếu không tìm được mirror phù hợp, notebook sẽ báo cần tải CSV từ Kaggle và đặt tại `data/raw/Womens Clothing E-Commerce Reviews.csv`.

Do đó, lần chạy đầu cần có kết nối Internet. Mở notebook bằng VS Code hoặc Jupyter, chọn kernel từ môi trường `.venv`, rồi chạy các cell từ trên xuống. Thư mục `data/` và các file kết quả sẽ được tạo ở máy local.

### 3. Build website HTML từ đầu

Cài MyST CLI trong môi trường Python đang dùng:

```bash
python -m pip install mystmd
myst --version
```

Từ thư mục gốc của repository, build website tĩnh:

```bash
myst build --html
```

Các trang HTML được tạo trong `_build/html/`. Lệnh này dựng trang từ nội dung notebook và output đã lưu trong file `.ipynb`; mặc định **không thực thi lại code cell**. Do đó, chỉ build website thì không cần có thư mục `data/`, tải dữ liệu hay cài các thư viện notebook từ `requirements.txt`.

Nếu muốn MyST thực thi lại notebook trong lúc build, cần cài `requirements.txt`, bảo đảm có Internet để tải dữ liệu, rồi chạy:

```bash
myst build --html --execute --execute-parallel 1
```

`--execute-parallel 1` chỉ đảm bảo mỗi lần có tối đa một notebook được thực thi; MyST đảm bảo thứ tự cell bên trong từng notebook nhưng không cam kết thứ tự thực thi giữa các notebook. Nếu cần chắc chắn chạy `01_EDA_tabular.ipynb` → `02_preprocessing_tabular.ipynb` → `06_text_preprocessing.ipynb`, hãy mở và chạy lần lượt từng notebook theo thứ tự đó trong VS Code/Jupyter, lưu lại, rồi build website bằng `myst build --html` (không thêm `--execute`). Việc thực thi có thể lâu vì một số cell chạy các thí nghiệm tính toán nặng.

Lệnh build chỉ cập nhật bản HTML trên máy trong `_build/html/`; `--execute` lưu cache thực thi trong `_build/execute/`. Lệnh này không tự đẩy thay đổi lên GitHub Pages.

### 4. Xem trước trên máy

Lệnh sau chạy máy chủ xem trước; giữ terminal mở trong khi truy cập đường dẫn được hiển thị:

```bash
myst start
```

Đây chỉ là xem trước trên máy, không phải xuất bản website công khai. Đường dẫn `localhost` và thông báo server trong quá trình build không phải URL website đã xuất bản.

### 5. Xuất bản lên GitHub Pages

Repository có GitHub Actions workflow tại `.github/workflows/deploy-book.yml`. Sau khi push thay đổi lên nhánh `main`, workflow sẽ build HTML và deploy lên GitHub Pages. Workflow chỉ build, không dùng `--execute`, nên trang online lấy code và output đã lưu trong các file `.ipynb` được commit. Nếu muốn xuất bản output mới, hãy chạy notebook, lưu các output vào `.ipynb`, rồi commit và push các file đó lên `main`. Không cần commit thư mục `_build/`.

Lần đầu thiết lập, vào **GitHub repository → Settings → Pages → Build and deployment**, chọn **GitHub Actions** làm nguồn deploy. Sau khi workflow hoàn tất, website sẽ có tại:

https://hoangm-huy.github.io/Data-Processing/

## Link tài nguyên ngoài
- Kho mã nguồn: https://github.com/HoangM-Huy/Data-Processing
