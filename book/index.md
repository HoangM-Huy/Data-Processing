# Đồ án tiền xử lý dữ liệu

## Thông tin sinh viên

- Họ và tên: Hoàng Minh Huy
- MSSV: 24127278
- Email: hmhuy2428@clc.fitus.edu.vn
- Github: https://github.com/HoangM-Huy/Data-Processing

## Tổng quan

Cuốn book trình bày đồ án Data Mining với hai phần:
- **Phần (a) — Dữ liệu dạng bảng:** **Rain in Australia (`weatherAUS.csv`)**, tập trung
  vào khám phá dữ liệu, cơ chế thiếu dữ liệu, điền khuyết, ngoại lai, chuẩn hóa,
  mã hóa biến phân loại, lựa chọn đặc trưng, pipeline chống rò rỉ dữ liệu và xử lý
  mất cân bằng lớp.
- **Phần (b) — Dữ liệu văn bản / NLP:** **Women's E-Commerce Clothing Reviews
  (`Womens Clothing E-Commerce Reviews.csv`)**, tập trung vào phân tích khám phá
  văn bản, chuẩn hóa, tokenization, stop words, stemming/lemmatization, xử lý
  phủ định (`_NEG`), vector hóa (BoW, TF-IDF, Word2Vec, Sentence Transformer),
  hợp nhất/giảm chiều và ablation trên tập kiểm tra.

## Nội dung

### Phần (a): Dữ liệu dạng bảng (`weatherAUS.csv`)

1. [EDA dữ liệu bảng](./01_EDA_tabular.ipynb): kiểm định phân phối, ma trận tương
   quan, giá trị thiếu và phân loại cơ chế thiếu dữ liệu (MCAR / MAR / MNAR).
2. [Tiền xử lý và kỹ thuật đặc trưng](./02_preprocessing_tabular.ipynb): điền khuyết,
   phát hiện ngoại lai, chuẩn hóa, mã hóa biến phân loại, lựa chọn đặc trưng,
   pipeline hoàn chỉnh và thử nghiệm mất cân bằng lớp.

### Phần (b): Dữ liệu văn bản / NLP (`Womens Clothing E-Commerce Reviews.csv`)

3. [EDA và chuẩn hóa văn bản](./06_text_preprocessing.ipynb): phân tích độ dài,
   tần suất từ, TTR, luật Zipf, chuẩn hóa từng bước, tokenization, stop words và
   stemming/lemmatization.
4. [Vector hóa, hợp nhất đặc trưng và ablation](./06_text_preprocessing.ipynb):
   so sánh BoW, TF-IDF, Word2Vec và Sentence Transformer, hợp nhất đặc trưng bảng
   và văn bản, `TruncatedSVD`, $\chi^2$, ablation và xuất dữ liệu sạch.

### Báo cáo tổng hợp

5. [Báo cáo tổng hợp](./report.md): so sánh hai phần, nguyên tắc chống rò rỉ dữ liệu,
   hạn chế, hướng mở rộng và bảng đối chiếu đầy đủ các yêu cầu của đề bài.