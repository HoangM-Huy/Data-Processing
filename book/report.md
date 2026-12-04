# Báo cáo đồ án Tiền xử lý dữ liệu

**Phần (a): dữ liệu bảng (*Rain in Australia*) · Phần (b): dữ liệu văn bản (*Women's E-Commerce Clothing Reviews*)**

---

## Chương 0. Tổng quan

### 0.1. Mục tiêu và phạm vi

Đồ án đòi hỏi áp dụng các kỹ thuật tiền xử lý một cách **có kiểm soát**: mỗi kỹ thuật được cài đặt, so sánh với các phương án thay thế bằng độ đo định lượng và kiểm định thống kê, rồi lựa chọn có lý giải. Báo cáo này tổng hợp kết quả của ba notebook trong thư mục `book/`:

| Notebook | Nội dung | Dạng dữ liệu |
|---|---|---|
| `01_EDA_tabular.ipynb` | EDA chuyên sâu: phân phối, tương quan, giá trị thiếu | Bảng |
| `02_preprocessing_tabular.ipynb` | Điền khuyết, ngoại lai, chuẩn hóa, mã hóa, chọn đặc trưng, pipeline hoàn chỉnh, mất cân bằng lớp | Bảng |
| `06_text_preprocessing.ipynb` | Text EDA, chuẩn hóa văn bản, tokenization, stop words, stemming/lemmatization, vector hóa, Sentence Transformer | Văn bản |

Mỗi chương của báo cáo ứng với một nhóm kỹ thuật, trình bày theo thứ tự: **câu hỏi cần trả lời → kết quả định lượng → so sánh các phương án → thảo luận → quyết định và lý do**. Các con số lấy trực tiếp từ output của notebook (được in ra và lưu trong biến Python); khi cần tra cứu, mỗi chương ghi rõ mục tương ứng trong notebook.

### 0.2. Hai tập dữ liệu

| | Phần (a) | Phần (b) |
|---|---|---|
| Tập dữ liệu | `weatherAUS` (*Rain in Australia*) | *Women's E-Commerce Clothing Reviews* |
| Nguồn | Bản sao công khai trên Hugging Face `AiiN-aini/weatherAUS` | Bản sao công khai trên Hugging Face, tải tự động trong notebook |
| Quy mô sau làm sạch | $142{,}193$ dòng, $22$ đặc trưng ($16$ số, $6$ phân loại) | $22{,}636$ đánh giá |
| Bài toán | Dự báo `RainTomorrow` (mai có mưa $\ge 1$ mm hay không) | Dự đoán khách hàng có **khuyến nghị** sản phẩm hay không |
| Hệ số mất cân bằng (IR) | $3.46$ (lớp thiểu số `Yes` chiếm $22.42\%$) | $\approx 4.5 : 1$ (lớp thiểu số "không khuyến nghị" chiếm khoảng $18\%$) |
| Điều kiện của đề | $\ge 10$ thuộc tính, $\ge 10{,}000$ dòng, có số và phân loại, có cột thiếu $\ge 5\%$ ✓ | $\ge 10{,}000$ mẫu, $\ge 2$ nhãn ✓ |

Cả hai notebook tự tải dữ liệu từ Hugging Face nếu chưa có trong `data/raw/`; dữ liệu thô không được đưa lên repository, đúng yêu cầu nộp bài.

### 0.3. Nguyên tắc xuyên suốt

1. **Không rò rỉ dữ liệu (*no leakage*).** Mọi bộ biến đổi có học tham số (bộ điền khuyết, scaler, encoder, TF-IDF, bộ chọn đặc trưng, bộ lấy mẫu lại) chỉ được `fit` trên tập Train, sau đó `transform` tập Test. Chia Train/Test được thực hiện **trước** các bước này.
2. **Độ đo phù hợp với dữ liệu mất cân bằng.** Accuracy bị lớp đa số chi phối (một mô hình luôn đoán lớp đa số đã đạt $77.6\%$ ở phần (a) và $81.9\%$ ở phần (b)). Báo cáo dùng F1-macro, F1 và Recall của lớp thiểu số, ROC-AUC.
3. **Phân biệt ý nghĩa thống kê và ý nghĩa thực tiễn.** Với $n > 10^5$, $p$-value hầu như luôn nhỏ; vì vậy các kết luận kèm theo **độ lớn hiệu ứng** (độ lệch, Cramér's $V$, rank-biserial, Cohen's $d$, Jaccard...) và sai số lấy mẫu (độ lệch chuẩn qua các fold, nhiều lần chạy).
4. **Mọi quyết định có đối chứng.** Mỗi lựa chọn (scaler, bộ điền khuyết, encoder, số đặc trưng...) đi kèm bảng so sánh và, khi cần, thử nghiệm loại trừ (*ablation*).

### 0.4. Bản đồ chương và notebook

| Chương | Nội dung | Notebook, mục |
|---|---|---|
| 1 | EDA dữ liệu bảng | `01_EDA_tabular` |
| 2 | Điền khuyết | `02_preprocessing_tabular`, Phần 1 |
| 3 | Ngoại lai | `02_preprocessing_tabular`, Phần 2 |
| 4 | Chuẩn hóa | `02_preprocessing_tabular`, Phần 3 |
| 5 | Mã hóa | `02_preprocessing_tabular`, Phần 4 |
| 6 | Chọn đặc trưng và giảm chiều | `02_preprocessing_tabular`, Phần 5 |
| 7 | Pipeline hoàn chỉnh | `02_preprocessing_tabular`, Phần 6 |
| 8 | Mất cân bằng lớp (nâng cao) | `02_preprocessing_tabular`, Phần 7 |
| 9 | Tổng kết Phần A | – |
| 10 | Text EDA | `06_text_preprocessing`, Phần 0–1 |
| 11 | Chuẩn hóa văn bản | `06_text_preprocessing`, mục 2.1–2.2 |
| 12 | Tokenization | `06_text_preprocessing`, mục 2.3 |
| 13 | Stop words | `06_text_preprocessing`, mục 2.4 |
| 14 | Stemming, lemmatization, pipeline cuối | `06_text_preprocessing`, mục 2.5–2.6 |
| 15 | Vector hóa và không gian đặc trưng | `06_text_preprocessing`, mục 3.0 |
| 16 | Hợp nhất, giảm chiều, ablation | `06_text_preprocessing`, mục 3.2–3.3, 4.1 |
| 17 | Sentence Transformer (nâng cao) | `06_text_preprocessing`, mục 3.1 |
| 18 | Xuất dữ liệu | `06_text_preprocessing`, mục 4.2 |
| 19–20 | Tổng kết Phần B và tổng kết chung | – |

---

# Phần A. Dữ liệu bảng

## Chương 1. Phân tích khám phá dữ liệu (EDA)

> Notebook `01_EDA_tabular.ipynb`.

### 1.1. Làm sạch sơ bộ và đặc điểm tập dữ liệu

Tập thô có $145{,}460$ dòng và $23$ cột. Ba quyết định cấu trúc được thực hiện trước mọi kiểm định:

- **Loại $3{,}267$ dòng thiếu nhãn `RainTomorrow`** (còn $142{,}193$ dòng): một quan trắc không có nhãn không thể dùng để huấn luyện hay đánh giá, và điền khuyết nhãn sẽ tạo nhiễu nhãn.
- **Trích xuất `Month` từ `Date`**, bỏ `Date` gốc; **giữ `Year` làm siêu dữ liệu** (phục vụ phân tích quy luật thiếu theo thời gian), không đưa vào mô hình.
- **Phân tách $16$ biến số liên tục và $6$ biến phân loại** để áp dụng đúng kiểm định tương ứng.

Có $9$ thuộc tính thiếu từ $5\%$ trở lên:

| Thuộc tính | `Sunshine` | `Evaporation` | `Cloud3pm` | `Cloud9am` | `Pressure9am` | `Pressure3pm` | `WindDir9am` | `WindGustDir` | `WindGustSpeed` |
|---|---|---|---|---|---|---|---|---|---|
| Thiếu (%) | 47.69 | 42.79 | 40.15 | 37.74 | 9.86 | 9.83 | 7.04 | 6.56 | 6.52 |

**Phân phối nhãn.** `No` có $110{,}316$ dòng ($77.58\%$), `Yes` có $31{,}877$ dòng ($22.42\%$), nên $\text{IR} = 3.46$ (**mất cân bằng mức vừa**). Hệ quả: (i) chia Train/Test **phân tầng**; (ii) dùng F1 của lớp `Yes`, F1-macro và AUC-ROC thay cho Accuracy; (iii) việc tái cân bằng lớp không mặc định là cần thiết và được kiểm chứng riêng ở Chương 8.

### 1.2. Kiểm định phân phối chuẩn

**Phương pháp.** Theo đề, dùng Shapiro-Wilk khi $n \le 5000$ và D'Agostino-Pearson ($K^2 = Z_1(g_1)^2 + Z_2(g_2)^2 \sim \chi^2_2$) khi $n > 5000$. Số quan sát hợp lệ nhỏ nhất là $74{,}377$ (`Sunshine`) nên **toàn bộ $16$ biến dùng D'Agostino-Pearson**.

**Kết quả.** Cả $16/16$ biến bác bỏ $H_0$ ($p < 0.05$; nhiều giá trị nhỏ hơn cực tiểu biểu diễn được nên hiển thị `< 1e-300`). Kết luận "$16/16$ không chuẩn" **không có sức phân biệt** vì cỡ mẫu rất lớn bắt được cả những lệch chuẩn nhỏ. Do đó quyết định chuẩn hóa dựa vào độ lệch $g_1$, độ nhọn dư $g_2$ và biểu đồ Q-Q:

| Nhóm hình dạng | Biến | Độ lệch $g_1$ | Phương pháp chuẩn hóa đề xuất |
|---|---|---|---|
| Lệch phải cực mạnh ($\lvert g_1\rvert > 1$) | `Rainfall` ($9.89$; kurtosis dư $180.0$), `Evaporation` ($3.75$; $45.1$) | rất lớn | `QuantileTransformer` / `PowerTransformer` |
| Lệch vừa, đuôi nặng | `WindGustSpeed` ($0.87$), `WindSpeed9am` ($0.78$), `WindSpeed3pm` ($0.63$), `Sunshine` ($-0.50$) | vừa | `RobustScaler` |
| Xấp xỉ đối xứng, đuôi nhẹ ($\lvert g_1\rvert \le 0.5$, $\lvert g_2\rvert \le 1$) | `MinTemp`, `MaxTemp`, `Temp9am`, `Temp3pm`, `Humidity9am`, `Humidity3pm`, `Pressure9am`, `Pressure3pm` | nhỏ | `StandardScaler` |
| Biến rời rạc (thang *oktas* $0$–$9$) | `Cloud9am`, `Cloud3pm` ($g_1 \approx -0.22$; kurtosis dư $\approx -1.5$) | nhỏ nhưng phân phối rất phẳng | Min-Max / giữ thang thứ tự |

**Thảo luận.** Hai điều đáng chú ý. Thứ nhất, `Rainfall` ($g_1 \approx 9.9$) là một trường hợp điển hình mà `Min-Max` và `Z-score` đều làm hỏng vì phần lớn dữ liệu bị nén sát $0$ bởi đuôi bão; cần phép biến đổi phi tuyến. Thứ hai, với biến rời rạc có kurtosis dư $\approx -1.5$ (phân phối phẳng, nhiều khả năng hai đỉnh: trời quang và trời kín mây), kiểm định chuẩn gần như vô nghĩa và `RobustScaler` không phù hợp vì biến bị chặn trong $[0, 9]$.

### 1.3. Tương quan đa biến và đa cộng tuyến

Heatmap Pearson và Spearman cho $16$ biến số phát hiện **ba cặp $|r| > 0.9$**:

| Cặp | Pearson $r$ | Spearman $\rho$ | Giải thích vật lý |
|---|---|---|---|
| `MaxTemp` – `Temp3pm` | $0.9846$ | $0.9846$ | Nhiệt độ lúc 15:00 gần với nhiệt độ cao nhất ngày |
| `Pressure9am` – `Pressure3pm` | $0.9613$ | $0.9596$ | Áp suất tại một trạm biến thiên chậm trong ngày |
| `MinTemp` – `Temp9am` | $0.9018$ | $0.8989$ | Nhiệt độ lúc 9:00 bám sát nhiệt độ thấp nhất ngày |

Hai cặp sát ngưỡng là `MaxTemp`–`Temp9am` ($0.887$) và `Temp9am`–`Temp3pm` ($0.861$). Bốn biến nhiệt độ vì thế tạo thành **một cụm đa cộng tuyến** mà việc lọc từng cặp bỏ sót. Pearson và Spearman khác nhau rõ ở các biến lệch mạnh: tương quan của `Rainfall` với `Humidity3pm` tăng từ $0.26$ (Pearson) lên $0.44$ (Spearman), và với `Cloud3pm` từ $0.17$ lên $0.32$, cho thấy quan hệ đồng biến phi tuyến mà hệ số tuyến tính bị đuôi dài của `Rainfall` làm suy yếu.

**Định lượng bằng VIF** (tính trên $58{,}090$ dòng đầy đủ các biến) cho ba phương án:

| Phương án | Mô tả | VIF lớn nhất | Kết luận ($\text{VIF} < 5$) |
|---|---|---|---|
| S0 | Giữ nguyên $16$ biến | $56.35$ (`Temp3pm`) | Chưa đạt |
| S1 | Bỏ `Temp9am`, `Temp3pm`, `Pressure3pm` | $6.83$ (`MaxTemp`) | Chưa đạt |
| **S2** | Thay cụm nhiệt độ/áp suất bằng `TempRange = MaxTemp − MinTemp` và `PressureChange = Pressure3pm − Pressure9am` | **$3.77$** (`Humidity3pm`) | **Đạt** |

S2 vừa đạt ngưỡng VIF, vừa giữ **ý nghĩa khí tượng** (biên độ nhiệt, độ biến thiên áp suất) thay vì chỉ loại bỏ thông tin. Hiệu quả dự báo của S1 và S2 được kiểm chứng bằng CV F1 ở Chương 6.

### 1.4. Giá trị thiếu và kiểm định Little's MCAR

**Trực quan hóa.** Khi sắp mẫu theo `Location → Year → Month`, ma trận `missingno` cho thấy các **khối thiếu liền mạch theo trạm** chứ không phải ô rải rác, dấu hiệu trực quan đầu tiên chống lại giả thuyết MCAR. Số trạm thiếu **hoàn toàn $100\%$** từng cảm biến: `Sunshine` $19$, `Evaporation` $16$, `Cloud3pm` $12$, `Cloud9am` $12$, `Pressure9am` $4$, `Pressure3pm` $4$, `WindGustDir`/`WindGustSpeed` $2$ (`Albany`, `Newcastle`). Ví dụ `BadgerysCreek` thiếu cả bốn cảm biến nắng, bốc hơi và mây.

**Little's MCAR (tự cài đặt bằng thuật toán EM).** Vì Little's test được tự cài đặt, độ tin cậy được kiểm chứng bằng mô phỏng ($20$ lần lặp, $n = 2000$, $p = 5$, $\alpha = 0.05$): dưới MAR bác bỏ $20/20$ lần (sức mạnh $1.00$); dưới MCAR không bác bỏ lần nào ($0/20$; kỳ vọng $1/20$; cận trên khoảng tin cậy $95\%$ theo *rule of three* là khoảng $0.15$), nên cài đặt không bác bỏ sai quá mức dù $20$ lần lặp chưa đủ để ước lượng chính xác sai số loại I. Trên dữ liệu thật:

| Biến thể | Số mẫu hình | $\chi^2$ | $df$ | $p$-value |
|---|---|---|---|---|
| Tất cả mẫu hình ($142{,}188$ dòng) | $564$ | $56{,}523.73$ | $5{,}679$ | $< 10^{-300}$ |
| Chỉ mẫu hình có $\ge 5$ dòng ($141{,}584$ dòng) | $185$ | $49{,}886.32$ | $1{,}994$ | $< 10^{-300}$ |

EM hội tụ sau $22$ vòng (sai số cuối $9.65 \times 10^{-6}$). Kết luận **bác bỏ MCAR** không phụ thuộc vào các mẫu hình hiếm. Little's test chỉ là bằng chứng bổ trợ vì (i) giả định chuẩn đa biến trong khi nhiều biến lệch mạnh hoặc rời rạc và (ii) $n$ quá lớn.

**Phân loại cơ chế thiếu.** Bằng chứng chính là mức phụ thuộc của chỉ báo thiếu vào các biến quan sát, đo bằng Cramér's $V$ hiệu chỉnh:

| Nhóm biến | Biến (thiếu %) | $\tilde V$ với `Location` | $\tilde V$ với `Year` | $\tilde V$ với `Month` |
|---|---|---|---|---|
| Thiếu nặng, phụ thuộc **mạnh** vào trạm | `Sunshine` (47.69), `Evaporation` (42.79) | $0.861$ | $0.247$ / $0.199$ | $0.020$ / $0.019$ |
| | `Cloud9am` (37.74), `Cloud3pm` (40.15) | $0.821$ / $0.782$ | $0.101$ / $0.136$ | $0.021$ / $0.032$ |
| | `Pressure9am`, `Pressure3pm` (≈9.8) | $0.928$ / $0.929$ | $0.042$ | $0.006$ / $0.003$ |
| | `WindGustSpeed`, `WindGustDir` (≈6.5) | $0.818$ / $0.815$ | $0.089$ / $0.088$ | $0.006$ / $0.007$ |
| Phụ thuộc vừa (riêng `Temp3pm` ở ngưỡng mạnh, $0.512$) | `WindSpeed3pm`, `Humidity3pm`, `Temp3pm`, `WindDir3pm`, `WindDir9am` | $0.33$–$0.51$ | $\le 0.16$ | $\le 0.13$ |
| Thiếu ít (< 1%), phụ thuộc yếu | `MinTemp`, `MaxTemp`, `Rainfall`, `RainToday`, `WindSpeed9am`, `Temp9am` | $0.13$–$0.24$ | $\le 0.07$ | $\le 0.03$ |

Giá trị thiếu chủ yếu do **trạm nào có thiết bị đo**, ít phụ thuộc vào mùa. Đây là cơ chế **MAR có cấu trúc theo trạm**. Đối với **MNAR**, không thể kiểm định vì giá trị thiếu không được biết; chỉ kiểm tra được nhánh MAR: với `WindGustSpeed`, ngày thiếu số đo gió giật có độ ẩm 3pm cao hơn (trung vị $60$ so với $51$, $r_{rb} = 0.22$) và gió 9am yếu hơn (trung vị $9$ so với $13$ km/h, $r_{rb} = -0.245$), còn các khác biệt khác nhỏ ($|r_{rb}| \le 0.15$). Giả thuyết cảm biến gió hỏng vào ngày gió cực mạnh (MNAR) hợp lý về vật lý nhưng **không được dữ liệu chứng minh hay bác bỏ**.

**Hệ quả.** Vì thiếu theo khối trạm, các bộ điền khuyết đa biến (MICE, $k$-NN) được kỳ vọng tốt hơn Mean/Median/Mode, và cần một thử nghiệm bổ sung che toàn bộ cảm biến của một trạm bên cạnh kịch bản che ngẫu nhiên $10\%$ của đề (Chương 2).

### 1.5. Tổng hợp quyết định chuyển sang tiền xử lý

| Nội dung | Kết quả chính | Quyết định |
|---|---|---|
| Phân phối | $16/16$ không chuẩn; độ lệch khác nhau nhiều | Chuẩn hóa theo nhóm (biến đổi phi tuyến, `RobustScaler`, `StandardScaler`, Min-Max) |
| Tương quan | $3$ cặp $\lvert r\rvert > 0.9$; VIF tối đa $56.35$ | Phương án S2: VIF tối đa $3.77$; kiểm chứng bằng CV F1 |
| Giá trị thiếu | Bác bỏ MCAR; cơ chế MAR theo trạm ($V$ tới $0.93$) | MICE/$k$-NN, cờ báo khuyết, thử nghiệm che cả trạm |
| Nhãn | $\text{IR} = 3.46$ | Chia phân tầng; F1/AUC; resampling là mục nâng cao |

Các quyết định này được lưu trong `data/processed/eda_decisions.json` để notebook tiền xử lý dùng lại.

## Chương 2. Xử lý giá trị thiếu có kiểm soát

> Notebook `02_preprocessing_tabular.ipynb`, Phần 1.

### 2.1. Thiết lập thí nghiệm

Dữ liệu được chia **Train $80\%$ ($113{,}754$ dòng) / Test $20\%$ ($28{,}439$ dòng), phân tầng theo nhãn** (cả hai tập giữ tỉ lệ `Yes` $= 22.42\%$) trước khi thực hiện bất kỳ phép biến đổi thống kê nào. Thí nghiệm điền khuyết chạy trên một **tập đánh giá phân tầng $20{,}000$ dòng** lấy từ Train.

**Giao thức đánh giá (theo đề).** Trên $16$ biến số, chọn ngẫu nhiên $10\%$ số ô *đang có giá trị* để che theo cơ chế MCAR ($27{,}682$ ô, tức $9.91\%$ của $279{,}207$ ô quan sát), điền lại, rồi tính RMSE trên đúng các ô bị che. Vì các biến có thang đo rất khác nhau (`Pressure9am` $\approx 1015$ hPa so với `Rainfall` $0$–$371$ mm), các bộ điền khuyết dựa trên khoảng cách hoặc hồi quy chạy trong không gian `StandardScaler` tạm thời rồi biến đổi ngược. RMSE được báo cáo ở hai thang: **chuẩn hóa** (mọi biến có phương sai $1$, công bằng giữa các biến) và **đơn vị gốc**.

**Bảy cấu hình thuộc năm chiến lược:** Mean, Median, Mode, $k$-NN ($k \in \{3, 5, 10\}$) và MICE (`IterativeImputer`, `max_iter = 10`).

### 2.2. Kết quả so sánh

| Hạng | Chiến lược | RMSE chuẩn hóa | RMSE đơn vị gốc | Thời gian (s) |
|---|---|---|---|---|
| 1 | **MICE** | **$0.5575$** | **$5.578$** | $2.53$ |
| 2 | $k$-NN ($k=10$) | $0.8122$ | $7.893$ | $50.15$ |
| 3 | $k$-NN ($k=5$) | $0.8550$ | $8.314$ | $47.81$ |
| 4 | $k$-NN ($k=3$) | $0.9044$ | $8.785$ | $46.21$ |
| 5 | Mean | $0.9956$ | $10.213$ | $0.01$ |
| 6 | Median | $1.0021$ | $10.240$ | $0.03$ |
| 7 | Mode | $1.1537$ | $10.833$ | $0.02$ |

**RMSE theo từng biến tiêu biểu (chuẩn hóa):**

| Chiến lược | `Sunshine` | `Evaporation` | `Pressure3pm` | `Temp3pm` |
|---|---|---|---|---|
| MICE | $0.606$ | $0.777$ | $0.365$ | $0.169$ |
| $k$-NN ($k=10$) | $0.698$ | $0.904$ | $0.587$ | $0.421$ |
| Mean | $1.030$ | $1.030$ | $1.017$ | $0.993$ |
| Mode | $2.252$ | $1.091$ | $1.022$ | $1.029$ |

### 2.3. Phân tích và so sánh

**Ba nhóm phương pháp tách bạch rõ.**

1. **Nhóm đơn biến (Mean, Median, Mode)** có RMSE xấp xỉ hoặc vượt $1.0$, tức bằng độ lệch chuẩn của dữ liệu đã chuẩn hóa: thay mọi ô thiếu bằng một hằng số và bỏ qua trạng thái thời tiết của ngày đó thì không thu được thông tin nào hơn "đoán trung bình". **Mode tệ nhất** (đặc biệt `Sunshine`, RMSE $2.25$) vì giá trị phổ biến nhất của một biến gần liên tục là một điểm ở biên, không đại diện cho phân phối; nó còn tạo đỉnh nhọn giả tạo.
2. **$k$-NN** cải thiện vừa phải. Tăng $k$ từ $3$ lên $5$ rồi $10$ làm RMSE giảm đều ($0.904 \to 0.855 \to 0.812$), tức tốt hơn Mean khoảng $9\%$ đến $18\%$. Việc $k$ lớn hơn tốt hơn gợi ý rằng dữ liệu nhiễu và việc lấy trung bình nhiều láng giềng làm mượt tốt hơn. Cái giá là thời gian: $k$-NN cần tính khoảng cách giữa mọi cặp dòng ($O(N^2 d)$), mất $46$–$50$ giây, chậm hơn MICE gần $20$ lần.
3. **MICE** giảm RMSE khoảng $44\%$ so với Mean và thấp hơn rõ rệt so với $k$-NN tốt nhất. MICE thắng mạnh nhất ở các biến có quan hệ vật lý chặt với biến khác: `Temp3pm` ($0.17$ so với $0.42$) và `Pressure3pm` ($0.37$ so với $0.59$) gần như là hàm tuyến tính của `MaxTemp`/`Temp9am` và `Pressure9am` (tương quan $0.98$ và $0.96$ ở Chương 1), đúng loại cấu trúc mà hồi quy tuyến tính theo chuỗi khai thác được. Ở các biến khó hơn (`Sunshine`, `Evaporation`), lợi thế còn nhưng nhỏ hơn.

**Độ tin cậy thống kê.** Lặp lại với $5$ mask khác nhau trên mẫu con $5{,}000$ dòng:

| Chiến lược | RMSE chuẩn hóa (TB $\pm$ SD) | Khoảng (min–max) |
|---|---|---|
| MICE | $0.559 \pm 0.023$ | $0.539$–$0.590$ |
| $k$-NN ($k=10$) | $0.710 \pm 0.032$ | $0.661$–$0.745$ |
| $k$-NN ($k=5$) | $0.755 \pm 0.030$ | $0.709$–$0.786$ |
| $k$-NN ($k=3$) | $0.807 \pm 0.028$ | $0.766$–$0.843$ |
| Mean | $0.992 \pm 0.016$ | $0.977$–$1.009$ |
| Median | $0.999 \pm 0.016$ | $0.984$–$1.016$ |
| Mode | $1.156 \pm 0.019$ | $1.132$–$1.177$ |

Thứ hạng giữ nguyên ở cả $5$ mask; MICE thắng $k$-NN ($k=10$) ở $5/5$ lần, chênh lệch trung bình $0.152$ (độ lệch chuẩn $0.021$); kiểm định $t$ cặp cho $t = 16.25$, $p = 8.4 \times 10^{-5}$. Khoảng cách giữa ba nhóm (đơn biến, $k$-NN, MICE) lớn hơn nhiều lần độ dao động do chọn mask, nên kết luận không phải do may rủi.

**Hội tụ của MICE.** Với `max_iter = 10`, MICE dừng ở vòng giới hạn mà chưa đạt tiêu chí dừng sớm (`tol`) ở cả $5/5$ lần lặp và ở lần áp dụng cuối ($10/10$ vòng). Dù vậy MICE vẫn có RMSE thấp nhất; tăng `max_iter` là hướng cải thiện có chi phí cao hơn.

### 2.4. Giới hạn của giao thức MCAR: thử nghiệm thiếu cả trạm

Chương 1 chỉ ra dữ liệu thật thiếu theo khối trạm (MAR), trong khi giao thức của đề chỉ che ô lẻ. Do đó bổ sung thử nghiệm che **toàn bộ $4$ cảm biến** (`Sunshine`, `Evaporation`, `Cloud9am`, `Cloud3pm`) của $5$ trạm (Portland, Mildura, Perth, Brisbane, Woomera) rồi điền lại:

| Phương pháp | RMSE khi che cả trạm (TB $\pm$ SD giữa các trạm) | RMSE khi che ô lẻ (cùng $4$ cột) | Tỉ số |
|---|---|---|---|
| MICE | $0.774 \pm 0.156$ | $0.684$ | $1.13$ |
| $k$-NN ($k=10$) | $0.788 \pm 0.159$ | $0.756$ | $1.04$ |
| Mean | $1.069 \pm 0.197$ | $1.012$ | $1.06$ |
| Median | $1.097 \pm 0.228$ | $1.027$ | $1.07$ |

**Thảo luận.**

- Mọi phương pháp đều kém đi khi thiếu cả trạm (tỉ số $1.04$–$1.13$). RMSE ở mục 2.2 vì vậy là **cận dưới lạc quan** cho các ô thiếu theo trạm của dữ liệu thật.
- MICE vẫn đứng đầu, nhưng **lợi thế so với $k$-NN co lại từ $0.071$ (ô lẻ) xuống $0.014$ (cả trạm)**, nhỏ hơn nhiều độ lệch chuẩn giữa các trạm ($\approx 0.16$): khi thiếu theo khối, hai phương pháp này **không phân biệt được**. MICE mất nhiều lợi thế nhất (tỉ số $1.13$), nhiều khả năng vì nó dựa vào tương quan với các cột khác trong cùng nhóm cảm biến (ví dụ `Cloud3pm` với `Cloud9am`), mà các cột đó cũng bị che. Đây là giả thuyết hợp lý chưa được kiểm chứng riêng.
- Hệ quả thực tiễn: giá trị `Sunshine`, `Evaporation`, `Cloud*` được điền cho những trạm không có cảm biến cần được xem là **ước lượng có độ bất định cao**, lý do giữ thêm **cờ báo khuyết** (mục 2.5).

### 2.5. Quyết định áp dụng

- **Biến số:** MICE trong không gian `StandardScaler` tạm thời, biến đổi ngược về đơn vị gốc rồi **chặn miền vật lý** (không âm với mưa, bốc hơi, nắng, gió, độ ẩm, mây; cận trên $100$ cho độ ẩm và $9$ cho mây). MICE vừa có RMSE thấp nhất, vừa nhanh hơn $k$-NN gần $20$ lần; điền toàn bộ Train và Test mất $13.9$ giây.
- **Cờ báo khuyết** cho $7$ biến số thiếu $\ge 5\%$ (`Evaporation`, `Sunshine`, `WindGustSpeed`, `Pressure9am`, `Pressure3pm`, `Cloud9am`, `Cloud3pm`) được tạo và **lưu tách riêng** ($113{,}754 \times 7$ cho Train, $28{,}439 \times 7$ cho Test). Việc có nên giữ chúng trong mô hình được kiểm chứng bằng CV F1 ở Chương 6.
- **Biến phân loại:** điền bằng hằng số `"Missing"` thay vì Mode, để không làm phình tần suất của hướng gió phổ biến nhất và giữ thông tin "trạm không có số liệu".
- Toàn bộ quá trình `fit` chỉ trên Train; sau điền khuyết còn $0$ giá trị thiếu ở cả hai tập (`X_train_clean` $113{,}754 \times 22$, `X_test_clean` $28{,}439 \times 22$).

## Chương 3. Phát hiện và xử lý ngoại lai

> Notebook `02_preprocessing_tabular.ipynb`, Phần 2.

### 3.1. Thiết kế so sánh

Dữ liệu khí tượng chứa các giá trị cực đoan tự nhiên (mưa lớn, gió giật trong bão) lẫn nhiễu đo đạc, nên không có sẵn "tập ngoại lai đúng". Thay vào đó, **chín cấu hình thuộc bốn họ phương pháp** được so sánh trên cùng tập phân tầng $20{,}000$ dòng của Train (sau điền khuyết MICE, chuẩn hóa tạm bằng `StandardScaler` cho các thuật toán dựa trên khoảng cách/mật độ):

| Họ | Cấu hình | Nguyên lý |
|---|---|---|
| Ngưỡng đơn biến | IQR ($1.5\times$), Z-score ($\lvert Z\rvert > 3$) | Một dòng bị gắn cờ nếu **có ít nhất một** biến vượt ngưỡng |
| Isolation Forest | `contamination` $\in \{0.01, 0.05, 0.10\}$ | Điểm dị thường bị cô lập sớm (đường đi ngắn) |
| LOF | `n_neighbors` $\in \{10, 20, 50\}$ | Độ lệch mật độ **cục bộ** so với láng giềng |
| DBSCAN | `eps = 2.83` (phân vị $95\%$ của khoảng cách $k$-láng giềng) | Điểm không thuộc cụm lõi nào |

Hai lưu ý phương pháp được ghi nhận để diễn giải đúng kết quả: (i) ngoại lai được phát hiện **sau** điền khuyết MICE, nên với `Sunshine`, `Evaporation`, `Cloud*` một phần giá trị là giá trị đã điền (được hồi quy làm mượt), khiến các biến này trông ít cực đoan hơn thực tế; (ii) tập sau khi lọc là **tập con** của tập trước, nên hai mẫu trong kiểm định KS không độc lập và $p$-value của `ks_2samp` chỉ mang tính tham khảo, vì vậy ta đọc chủ yếu **thống kê $D$**.

### 3.2. Tỉ lệ phát hiện và mối liên hệ với nhãn

| Phương pháp | Số dòng bị gắn cờ | Tỉ lệ (%) | `Yes` trong ngoại lai (%) | `Yes` trong phần còn lại (%) | Odds ratio |
|---|---|---|---|---|---|
| IQR ($1.5\times$) | $5{,}051$ | $25.26$ | $42.19$ | $15.74$ | $3.91$ |
| Z-score ($\lvert Z\rvert > 3$) | $1{,}098$ | $5.49$ | $43.90$ | $21.17$ | $2.91$ |
| IsoForest ($0.01$) | $200$ | $1.00$ | $52.50$ | $22.12$ | $3.89$ |
| IsoForest ($0.05$) | $1{,}000$ | $5.00$ | $45.20$ | $21.22$ | $3.06$ |
| IsoForest ($0.10$) | $2{,}000$ | $10.00$ | $42.25$ | $20.22$ | $2.89$ |
| LOF ($k=10$) | $1{,}000$ | $5.00$ | $25.30$ | $22.27$ | $1.18$ |
| LOF ($k=20$) | $1{,}000$ | $5.00$ | $27.60$ | $22.15$ | $1.34$ |
| LOF ($k=50$) | $1{,}000$ | $5.00$ | $30.50$ | $21.99$ | $1.56$ |
| DBSCAN ($\varepsilon=2.83$) | $264$ | $1.32$ | $50.00$ | $22.05$ | $3.53$ |

(Mọi $p$-value $\chi^2$ độc lập đều $< 0.05$; LOF $k=10$ có $p = 0.025$.)

**Nhận xét về tỉ lệ phát hiện.**

- Isolation Forest và LOF gắn cờ **đúng bằng tham số `contamination`** vì ngưỡng của chúng được đặt theo phân vị của điểm bất thường: tỉ lệ là do người dùng chọn, chỉ *tập điểm* bị gắn cờ mới đáng so sánh.
- IQR gắn cờ $25.26\%$, cao hơn hẳn Z-score ($5.49\%$) và DBSCAN ($1.32\%$), vì phép thử chạy theo từng biến và một dòng chỉ cần một biến vượt biên.

**Kiểm toán IQR theo từng biến** (toàn bộ Train đã điền khuyết):

| Thuộc tính | Biên dưới – trên | Số ngoại lai | Tỉ lệ (%) | Phía | Skewness |
|---|---|---|---|---|---|
| `Rainfall` | $-1.2$ – $2.0$ | $20{,}881$ | $18.36$ | phải | $10.12$ |
| `Evaporation` | $-3.7$ – $13.1$ | $2{,}691$ | $2.37$ | phải | $3.47$ |
| `WindGustSpeed` | $4.66$ – $74.01$ | $2{,}019$ | $1.77$ | phải | $0.88$ |
| `WindSpeed3pm` | $-3.5$ – $40.5$ | $1{,}958$ | $1.72$ | phải | $0.63$ |
| `Pressure9am` | $1000.75$ – $1034.75$ | $1{,}915$ | $1.68$ | trái | $-0.13$ |
| `Pressure3pm` | $998.1$ – $1032.5$ | $1{,}559$ | $1.37$ | trái | $-0.08$ |
| `WindSpeed9am` | $-11.0$ – $37.0$ | $1{,}352$ | $1.19$ | phải | $0.77$ |
| `Humidity9am` | $18.0$ – $122.0$ | $1{,}152$ | $1.01$ | trái | $-0.49$ |
| `Temp3pm`, `MaxTemp`, `Temp9am`, `MinTemp` | – | $561$ / $384$ / $228$ / $50$ | $0.49$ / $0.34$ / $0.20$ / $0.04$ | trái | $\approx 0$ |
| `Sunshine` | – | $2$ | $0.002$ | phải | $-0.29$ |
| `Humidity3pm`, `Cloud9am`, `Cloud3pm` | – | $0$ | $0$ | – | – |

**Trường hợp `Rainfall`.** $63.6\%$ số ngày có `Rainfall` $= 0$, nhưng $Q_3 = 0.8$ mm nên $\text{IQR} = 0.8$ mm và biên trên chỉ là $2.0$ mm. Mọi ngày mưa trên $2$ mm đều bị coi là "ngoại lai" ($18.36\%$ dòng). Đây là giá trị thật của ngày mưa (phân phối nhiều số $0$ và lệch phải), không phải lỗi đo: quy tắc IQR **không phù hợp** cho biến zero-inflated này. Các biến bị chặn miền (`Humidity3pm`, `Cloud*`) không có ngoại lai IQR.

### 3.3. Mức đồng thuận giữa các phương pháp (Jaccard)

Các cặp đồng thuận cao nhất:

| Cặp | Jaccard |
|---|---|
| LOF ($k=10$) – LOF ($k=20$) | $0.616$ |
| LOF ($k=20$) – LOF ($k=50$) | $0.601$ |
| IsoForest ($0.05$) – IsoForest ($0.10$) | $0.500$ |
| LOF ($k=10$) – LOF ($k=50$) | $0.414$ |
| Z-score – IsoForest ($0.05$) | $0.340$ |

**Nhận xét.** Giữa các họ khác nhau mức đồng thuận **thấp**: $J \le 0.34$ giữa Z-score, IsoForest và DBSCAN; $J \le 0.18$ giữa LOF và mọi họ còn lại; IQR với các phương pháp khác chỉ từ $0.04$ đến $0.26$. Trong cùng một họ thì cao hơn (LOF $0.41$–$0.62$; $J = 0.50$ giữa hai cấu hình IsoForest nghĩa là tập $5\%$ gần như nằm trọn trong tập $10\%$, vì $\lvert A\rvert = 1000$ và $\lvert B\rvert = 2000$). Sự khác biệt phản ánh bản chất phương pháp: Z-score, IsoForest và DBSCAN bắt các điểm xa tâm **toàn cục**, còn LOF bắt các điểm bất thường **cục bộ** so với láng giềng. Do đó không tồn tại một "tập ngoại lai đúng" duy nhất.

### 3.4. Tác động đến phân phối (kiểm định KS)

| Phương pháp | Số biến biến dạng ($p < 0.05$) | $D$ trung bình | $D$ lớn nhất |
|---|---|---|---|
| IQR ($1.5\times$) | $15/16$ | $0.0570$ | $0.1885$ (`Rainfall`) |
| Z-score | $6/16$ | $0.0127$ | $0.0248$ |
| IsoForest ($0.05$) | $9/16$ | $0.0150$ | $0.0218$ |
| LOF ($k=20$) | $0/16$ | $0.0046$ | $0.0116$ |
| DBSCAN | $0/16$ | $0.0039$ | $0.0068$ |

Loại bỏ theo **IQR làm biến dạng phân phối nhiều nhất**, đặc biệt `Rainfall` ($D = 0.189$), `Sunshine` ($0.068$), `Humidity3pm` ($0.067$) và `WindGustSpeed` ($0.064$). Z-score và IsoForest ở mức vừa; chỉ LOF và DBSCAN gần như giữ nguyên phân phối. Điều này nhất quán với mục 3.2: IQR gắn cờ rất nhiều ngày mưa thật nên việc xóa chúng cắt mất đuôi phải của phân phối.

### 3.5. Thảo luận và quyết định

1. **Ngoại lai toàn cục là tín hiệu, không phải nhiễu.** Trong nhóm ngoại lai của IQR, Z-score, IsoForest và DBSCAN, tỉ lệ ngày mai có mưa là $42$–$53\%$, gần gấp đôi mức nền $22\%$ (odds ratio $2.9$–$3.9$). Ngoại lai của LOF chỉ có $25$–$31\%$ (odds ratio $1.18$–$1.56$): các điểm bất thường cục bộ mang ít thông tin về nhãn.
2. **Xóa ngoại lai gây hại cho lớp thiểu số.** Các điểm cực trị (mưa lớn, gió giật mạnh, áp suất giảm sâu) chính là tín hiệu vật lý của lớp `Yes`.
3. **Quyết định: không xóa dòng nào.** Mọi quan sát hợp lệ được giữ lại và ngoại lai được xử lý ở **tầng biến đổi/chuẩn hóa** bằng cơ chế kháng ngoại lai: `RobustScaler` cho nhóm tốc độ gió và `Sunshine`, biến đổi phi tuyến cho `Rainfall` và `Evaporation` (Chương 4).

## Chương 4. Chuẩn hóa dữ liệu có kiểm định

> Notebook `02_preprocessing_tabular.ipynb`, Phần 3.

### 4.1. Năm phương pháp và hai thước đo đánh giá

Năm kỹ thuật được áp dụng trên $16$ biến số của Train đã điền khuyết: **Min-Max** ($x' = \frac{x - x_{\min}}{x_{\max} - x_{\min}}$), **Z-score**, **Robust** ($x' = \frac{x - \text{med}(x)}{\text{IQR}(x)}$), **Quantile Transform đầu ra uniform** và **Quantile Transform đầu ra normal** (qua ECDF và $\Phi^{-1}$).

Kiểm định **Levene** (tâm trung vị, dạng Brown-Forsythe) được dùng theo hai cách:

1. **Giữa hai lớp** của nhãn: $H_0: \sigma^2_{\text{No}} = \sigma^2_{\text{Yes}}$ cho từng biến, kèm **tỉ số phương sai** $\max(\sigma^2_{\text{Yes}}, \sigma^2_{\text{No}}) / \min(\cdot)$.
2. **Giữa $16$ đặc trưng** sau chuẩn hóa: phương sai các cột có đồng đều không (quan trọng với mô hình nhạy với thang đo).

Một điểm phương pháp quan trọng: Levene giữa hai lớp là thống kê **bất biến** với phép biến đổi tuyến tính $x \mapsto ax + b$. Vì Min-Max, Z-score, Robust đều tuyến tính nên **bắt buộc cho kết quả giống hệt nhau** ở cách 1; chỉ Quantile (phi tuyến) mới làm khác đi. Để phân biệt các phương pháp tuyến tính phải dùng cách 2.

### 4.2. Kết quả kiểm định

**Giữa hai lớp** (Train, $N \approx 113{,}754$):

| Scaler | Số biến đạt Levene ($p \ge 0.05$) | Tỉ số phương sai TB | Tỉ số lớn nhất | Thống kê Levene TB |
|---|---|---|---|---|
| Min-Max | $1/16$ | $1.610$ | $7.015$ | $1197.4$ |
| Z-score | $1/16$ | $1.610$ | $7.015$ | $1197.4$ |
| Robust | $1/16$ | $1.610$ | $7.015$ | $1197.4$ |
| Quantile (Uniform) | $2/16$ | $1.142$ | $1.408$ | $749.4$ |
| Quantile (Normal) | $2/16$ | $1.332$ | $2.704$ | $367.6$ |

Tỉ số phương sai theo từng biến tiêu biểu:

| Biến | Min-Max / Z-score / Robust | Quantile (Uniform) | Quantile (Normal) |
|---|---|---|---|
| `Rainfall` | $7.015$ | $1.328$ | $1.270$ |
| `WindGustSpeed` | $1.598$ | $1.100$ | $1.232$ |
| `Evaporation` | $1.481$ | $1.098$ | $1.159$ |
| `Pressure3pm` | $1.228$ | $1.035$ | $1.175$ |
| `Humidity3pm` | $1.047$ | $1.151$ | $1.274$ |
| `Sunshine` | $1.043$ | $1.408$ | $1.689$ |

**Giữa $16$ đặc trưng:**

| Scaler | Phương sai nhỏ nhất | Phương sai lớn nhất | Tỉ số $\max/\min$ | Thống kê Levene |
|---|---|---|---|---|
| Min-Max | $0.0005$ | $0.0802$ | $152.5$ | $63{,}307.9$ |
| Z-score | $1.0000$ | $1.0000$ | $1.0$ | $5{,}246.6$ |
| Robust | $0.2598$ | $113.056$ | $435.2$ | $5{,}643.9$ |
| Quantile (Uniform) | $0.0817$ | $0.1590$ | $1.95$ | $548.8$ |
| Quantile (Normal) | $0.9613$ | $9.0791$ | $9.44$ | $12{,}824.4$ |

### 4.3. Phân tích và so sánh

1. **Levene giữa hai lớp rất nhạy ở cỡ mẫu lớn.** Chỉ $1$–$2$ biến trên $16$ đạt $p \ge 0.05$, nghĩa là đa số biến thật sự có độ biến thiên khác nhau giữa ngày mưa và ngày không mưa. Do đó tỉ số phương sai có ý nghĩa hơn $p$-value. Ba phương pháp tuyến tính đưa tỉ số trung bình về $1.61$ nhưng lớn nhất là $7.0$ ở `Rainfall` (ngày mưa nhiều biến thiên hơn hẳn); Quantile (Uniform) đưa mọi biến về $\le 1.41$, còn Quantile (Normal) $\le 2.70$, **không** nằm gọn trong $[1.0, 1.5]$ (đặc biệt `Sunshine` $1.69$).
2. **Phương sai giữa các đặc trưng phân biệt rõ các phương pháp tuyến tính.** Z-score cân bằng hoàn hảo theo cấu trúc (tỉ số $1$). Min-Max và Robust để phương sai các cột chênh nhau hàng trăm lần ($152$ và $435$ lần), nghĩa là chúng **không cân bằng đóng góp** của các đặc trưng trong mô hình nhạy với thang đo (hồi quy có điều chuẩn, $k$-NN, SVM). Robust có phương sai lớn nhất $113$, nhiều khả năng do IQR của `Rainfall` rất nhỏ ($0.8$ mm) trong khi đuôi dài.
3. **Violin plot (lưới $6 \times 5$).** Min-Max, Z-score, Robust có **hình dạng giống hệt nhau, chỉ khác thang trục**; trên `Rainfall` và `Evaporation` toàn bộ mật độ bị nén sát đáy bởi đuôi dài, nên ba phương pháp này không giải quyết được độ lệch.
4. **Quantile (Normal) tạo ra cực trị giả.** Trên `Rainfall` violin cho một khối lớn ở khoảng $-5.2$. Lý do kỹ thuật: `QuantileTransformer` ánh xạ giá trị nhỏ nhất của tập huấn luyện về phân vị $0$, và hàm phân vị chuẩn ngược bị cắt ở $\pm 5.2$; vì hơn một nửa số ngày có `Rainfall` $= 0$ (đồng thời là giá trị nhỏ nhất), toàn bộ khối này bị đẩy vào một cực trị giả. Hiện tượng tương tự nhẹ hơn ở `Evaporation`, `Sunshine` (đáy) và `Humidity3pm` (đỉnh $100\%$).

**Hệ quả:** nhóm biến lệch cực mạnh và có nhiều giá trị trùng ở đáy (zero-inflated) **không nên dùng Quantile (Normal)**.

### 4.4. Xử lý riêng các biến lệch cực mạnh (`Rainfall`, `Evaporation`)

Ba ứng viên được so sánh trên Train đã điền khuyết: `quantile_normal`, `log1p_standard` ($x' = \frac{\log(1+x) - \mu}{\sigma}$) và `yeo_johnson` (`PowerTransformer`). **Quy tắc chọn định lượng**, áp dụng riêng từng biến: loại ứng viên có hơn $1\%$ quan sát nằm sát biên cắt $\pm 5.2$ (dấu hiệu cực trị giả); trong các ứng viên còn lại chọn ứng viên có $\lvert\text{skewness}\rvert$ nhỏ nhất.

| Biến | Biến đổi | Skewness | Kurtosis dư | Min | Max | Tại biên cắt $\pm 5.2$ (%) | Trùng giá trị nhỏ nhất (%) |
|---|---|---|---|---|---|---|---|
| `Rainfall` | quantile_normal | $0.608$ | $-1.575$ | $-5.199$ | $5.199$ | **$63.72$** | $63.72$ |
| | log1p_standard | $2.016$ | $3.427$ | $-0.543$ | $5.984$ | $0.016$ | $63.72$ |
| | **yeo_johnson** | **$0.988$** | $-0.797$ | $-0.682$ | $1.909$ | $0.000$ | $63.72$ |
| `Evaporation` | quantile_normal | $-1.459$ | $5.314$ | $-5.199$ | $5.199$ | $2.354$ | $2.351$ |
| | log1p_standard | $-0.545$ | $0.392$ | $-2.694$ | $5.482$ | $0.001$ | $2.351$ |
| | **yeo_johnson** | **$0.023$** | $0.707$ | $-2.300$ | $9.136$ | $0.037$ | $2.351$ |

**Thảo luận.**

- `quantile_normal` bị loại ở cả hai biến vì quá $1\%$ quan sát nằm tại biên cắt ($63.7\%$ ở `Rainfall`, $2.35\%$ ở `Evaporation`); đây chính xác là tỉ lệ ngày có giá trị nhỏ nhất (zero-inflated).
- Giữa hai ứng viên còn lại, **Yeo-Johnson** có $\lvert\text{skewness}\rvert$ nhỏ hơn ở cả hai biến ($0.99$ so với $2.02$; $0.02$ so với $0.55$), và đưa `Rainfall` về miền hẹp $[-0.68, 1.91]$. Một lưu ý: `Evaporation` sau Yeo-Johnson có giá trị lớn nhất $9.14$, nghĩa là đuôi phải vẫn còn nhưng đối xứng tổng thể rất tốt (skewness $0.02$).
- Khối giá trị trùng ở đáy ($63.7\%$ `Rainfall` $= 0$) **không thể** được trải ra bởi bất kỳ phép biến đổi đơn điệu nào; Yeo-Johnson chỉ không làm nó thành cực trị giả.

### 4.5. Chiến lược chuẩn hóa hỗn hợp (hybrid)

Kết hợp phân nhóm hình dạng của Chương 1 và các kiểm tra trên, dùng một `ColumnTransformer`:

| Nhóm biến | Biến | Phương pháp | Lý do |
|---|---|---|---|
| Lệch cực mạnh, zero-inflated | `Rainfall`, `Evaporation` | Yeo-Johnson | Quy tắc định lượng mục 4.4 |
| Lệch vừa, đuôi nặng | `Sunshine`, `WindGustSpeed`, `WindSpeed9am`, `WindSpeed3pm` | `RobustScaler` | Trung vị và IQR không bị kéo bởi đuôi |
| Xấp xỉ đối xứng | `MinTemp`, `MaxTemp`, `Temp9am`, `Temp3pm`, `Humidity9am`, `Humidity3pm`, `Pressure9am`, `Pressure3pm` | `StandardScaler` | Độ lệch $\lvert g_1\rvert \le 0.5$ |
| Rời rạc, bị chặn $[0, 9]$ | `Cloud9am`, `Cloud3pm` | `MinMaxScaler` | Giữ thang thứ tự |

Sau khi `fit` trên Train ($113{,}754 \times 16$) và `transform` Test ($28{,}439 \times 16$), `Rainfall` nằm trong $[-0.68, 1.91]$ và `Evaporation` trong $[-2.30, 9.14]$, **không còn cực trị giả $\pm 5.2$**.

---

## Chương 5. Mã hóa biến phân loại nâng cao

> Notebook `02_preprocessing_tabular.ipynb`, Phần 4. Mã nguồn các bộ mã hóa tự cài đặt nằm trong `preprocessing_utils.py` và được in lại trong notebook.

### 5.1. Đối tượng và phương pháp

Có $6$ biến phân loại. Số mức trên Train (gồm mức `Missing`): `Location` $49$, ba biến hướng gió $17$ mỗi biến, `Month` $12$, `RainToday` $3$. **`Location` là biến duy nhất vượt $20$ mức** (đối tượng của Binary Encoding theo đề).

| Phương pháp | Số cột cho biến $K$ mức | Rủi ro chính |
|---|---|---|
| One-Hot | $K - 1$ | Phình chiều với biến nhiều mức |
| Ordinal | $1$ | Áp đặt thứ tự và khoảng cách giả cho biến định danh |
| Target (CV) | $1$ | Rò rỉ nhãn nếu không dùng cross-validation |
| Binary | $\lceil \log_2(K+1) \rceil$ | Các mức không liên quan chia sẻ bit |
| Frequency | $1$ | Hai mức cùng tần suất bị đồng nhất |

**Target Encoding có làm mượt và cross-validation:** $\text{enc}(c) = \frac{S_c + m\,\bar y}{n_c + m}$ với $m = 20$. Trên Train, mỗi dòng được mã hóa bằng bảng thống kê tính trên các fold **khác** (*out-of-fold*, $K = 5$) nên nhãn của chính nó không tham gia; trên Test dùng bảng của toàn Train, mức chưa từng thấy nhận $\bar y$.

**Ba loại đánh giá cho mỗi phương pháp** (CV chạy trên mẫu phân tầng $15{,}000$ dòng của Train): (i) **phương sai giải thích** bằng PCA trên khối cột đã chuẩn hóa ($\text{EVR}_1$ và $n_{90}$); (ii) **VIF** của ma trận $[\text{16 numeric variables} \mid \text{encoded columns}]$ để phát hiện đa cộng tuyến *mới phát sinh*; (iii) **CV F1 5-fold** của lớp `Yes` với `HistGradientBoostingClassifier` cố định, mã hóa được `fit` lại *trong từng fold*. Ngoài $5$ phương pháp đơn (M1–M5) có thêm $3$ cấu hình **kết hợp** H1–H3: One-Hot cho các biến ít mức và đổi riêng cách mã hóa `Location`.

### 5.2. Kết quả

Mốc so sánh chỉ dùng $16$ biến số: CV F1 $= 0.5969 \pm 0.0171$; VIF lớn nhất của khối số $= 56.39$ (cụm nhiệt độ/áp suất, đã có sẵn trước mã hóa).

| Cấu hình | Số cột | VIF lớn nhất (cột mã hóa) | Số cột VIF $> 10$ | $\text{EVR}_1$ | $n_{90}$ | CV F1 (TB $\pm$ SD) | CV AUC |
|---|---|---|---|---|---|---|---|
| M1 One-Hot | $109$ | $21.98$ | $2$ | $0.023$ | $86$ | $0.6112 \pm 0.0173$ | $0.8734$ |
| M2 Ordinal | $6$ | $4.62$ | $0$ | $0.300$ | $5$ | $0.6080 \pm 0.0160$ | $0.8713$ |
| M3 Target-CV | $6$ | $6.28$ | $0$ | $0.345$ | $5$ | $0.6017 \pm 0.0241$ | $0.8681$ |
| M4 Binary | $27$ | $6.53$ | $0$ | $0.081$ | $21$ | $0.6061 \pm 0.0122$ | $0.8691$ |
| M5 Frequency | $6$ | $5.79$ | $0$ | $0.208$ | $6$ | $0.5994 \pm 0.0130$ | $0.8694$ |
| H1 One-Hot + Binary(`Location`) | $67$ | $21.64$ | $2$ | $0.036$ | $51$ | $0.6030 \pm 0.0159$ | $0.8693$ |
| H2 One-Hot + Target-CV(`Location`) | $62$ | $21.60$ | $2$ | $0.039$ | $48$ | $0.6016 \pm 0.0220$ | $0.8685$ |
| H3 One-Hot + Frequency(`Location`) | $62$ | $21.63$ | $2$ | $0.039$ | $48$ | $0.6040 \pm 0.0214$ | $0.8688$ |

### 5.3. Phân tích và so sánh

1. **Số chiều.** One-Hot trên cả $6$ biến cho $109$ cột (`Location` $48$, ba biến hướng gió $3 \times 16$, `RainToday` $2$, `Month` $11$). Binary chỉ cần $27$ cột (`Location` $6$, mỗi hướng gió $5$, `RainToday` $2$, `Month` $4$): giảm $75\%$ so với One-Hot, và riêng `Location` giảm từ $48$ xuống $6$ cột. Ordinal, Target, Frequency chỉ cần $6$ cột.
2. **Phương sai giải thích.** Khối One-Hot rất "loãng": thành phần đầu chỉ giải thích $2.3\%$ và cần $86/109$ thành phần để giữ $90\%$ (các cột gần như không tương quan, khó nén). Ngược lại Target ($\text{EVR}_1 = 0.345$) và Ordinal ($0.300$) có thành phần đầu mạnh; có thể các mã Target của ba biến hướng gió cùng phản ánh "hướng gió nào hay đi kèm mưa" nên tương quan với nhau (giả thuyết, chưa kiểm chứng riêng). Frequency cần đủ $6/6$ thành phần: các cột gần như độc lập.
3. **Đa cộng tuyến mới phát sinh (VIF).** Ordinal không tạo đa cộng tuyến mới (VIF lớn nhất $4.62 < 5$); Target, Binary, Frequency có đúng $1$ cột vượt $5$ (VIF $5.8$–$6.5$, mức vừa); **mọi cấu hình có One-Hot** (M1, H1–H3) có $2$ cột VIF $> 10$ ($\approx 21.6$–$22.0$). Hai cột này nhiều khả năng là `RainToday_No` và `RainToday_Yes`: sau khi bỏ mức `Missing`, chúng gần như bù nhau (chỉ khoảng $1\%$ dòng là `Missing`) và tương quan mạnh với `Rainfall`. Đây là đa cộng tuyến thật nhưng không ảnh hưởng tới mô hình cây dùng ở đây.
4. **Hiệu quả dự báo.** Thêm biến phân loại nâng F1 từ $0.5969$ lên $0.599$–$0.611$. Khoảng chênh lớn nhất giữa các phương pháp là $0.012$ (M1 so với M5), **nhỏ hơn độ lệch chuẩn giữa các fold** ($0.012$–$0.024$): với mô hình cây vốn tự chia ngưỡng trên mọi kiểu mã hóa, **không có phương pháp nào tốt hơn rõ rệt**. Lựa chọn vì vậy dựa vào tiêu chí phụ: số chiều, rủi ro rò rỉ, khả năng diễn giải.
5. **Ordinal cho biến định danh.** Xếp `Location` theo bảng chữ cái tạo quan hệ thứ tự không có thật; mô hình cây vẫn dùng được nhờ chia ngưỡng, nhưng với mô hình tuyến tính thì sai về ngữ nghĩa. Với hướng gió, thứ tự la bàn có nghĩa cục bộ nhưng **không tuần hoàn** (`NNW` và `N` nằm hai đầu thang dù sát nhau).

### 5.4. Minh họa rò rỉ nhãn của Target Encoding

Thí nghiệm có chủ đích: một biến phân loại giả với khoảng $4$ dòng mỗi mức và **hoàn toàn không liên quan tới nhãn**; một mã hóa đúng phải cho AUC $\approx 0.5$.

| Cách mã hóa | AUC trên Train | AUC trên tập kiểm tra | Chênh lệch |
|---|---|---|---|
| Target Encoding **không** CV (rò rỉ) | $0.9072$ | $0.5053$ | **$0.4019$** |
| Target Encoding out-of-fold (CV $5$) | $0.5504$ | $0.4901$ | $0.0603$ |

Không dùng CV, mô hình "học thuộc" nhãn qua chính giá trị mã hóa (AUC Train $0.907$ trên một biến vô nghĩa, nhưng chỉ $0.505$ khi kiểm tra). Mã hóa out-of-fold đưa cả hai về gần $0.5$, đúng với bản chất của biến. Vì vậy `OOFTargetEncoder.fit_transform` là **bắt buộc** cho Train.

### 5.5. Quyết định

H1, H2, H3 (chỉ khác cách mã hóa `Location`) có F1 từ $0.6016$ đến $0.6040$, đều nằm trong một sai số chuẩn ($\text{SE} = 0.0096$) của cấu hình tốt nhất ($0.6040$). Theo **quy tắc 1-SE** chọn cấu hình ít cột nhất; H2 và H3 cùng có $62$ cột và được chọn **H2: One-Hot cho các biến ít mức + Target-CV cho `Location`** ($62$ cột; ma trận mã hóa $78$ cột gồm $16$ biến số và $62$ cột mã hóa). M1 (One-Hot toàn bộ) có F1 cao nhất ($0.6112$) nhưng hơn H2 chỉ $0.0096$ (đúng một SE) với thêm $47$ cột nên không được ưu tiên. `Month` có tính chu kỳ; mã hóa $\sin/\cos$ là hướng mở rộng chưa thử.

## Chương 6. Lựa chọn và giảm chiều đặc trưng

> Notebook `02_preprocessing_tabular.ipynb`, Phần 5.

### 6.1. Thiết kế đánh giá chống *selection bias*

Ma trận sau mã hóa có $78$ cột ($16$ biến số và $62$ cột mã hóa). Ba tầng kỹ thuật được áp dụng:

| Tầng | Kỹ thuật |
|---|---|
| Lọc thống kê | ANOVA F-test (biến số), Chi-square kèm Cramér's $V$ (biến phân loại), Mutual Information |
| Dựa trên mô hình | Độ quan trọng của Random Forest và Gradient Boosting; RFE với cross-validation (RFECV, hồi quy logistic) |
| Giảm chiều | PCA, t-SNE (trực quan hóa); UMAP (mục 6.7) |

Nếu chọn đặc trưng bằng nhãn trên toàn bộ dữ liệu rồi chạy CV trên chính dữ liệu đó, F1 sẽ lạc quan giả tạo vì tập kiểm tra của mỗi fold đã "nhìn thấy" nhãn khi chọn. Vì vậy: (i) mọi bảng xếp hạng được tính trên **tập chọn** ($20{,}000$ dòng của Train); (ii) CV F1 $5$-fold của các tập con $k$ đặc trưng được đo trên **tập đánh giá** ($15{,}000$ dòng khác của Train, không giao nhau); (iii) tập Test không tham gia. Số đặc trưng cuối được chọn theo **quy tắc 1-SE**: $k$ nhỏ nhất có F1 trung bình không thấp hơn mức cao nhất quá một sai số chuẩn $\text{SE} = s/\sqrt 5$.

### 6.2. Kết quả của các phương pháp lọc thống kê

**ANOVA F-test** (biến số, toàn bộ Train): mọi $p \approx 0$ nên thứ tự đọc theo $F$.

| Hạng | Biến | $F$ | Hạng | Biến | $F$ |
|---|---|---|---|---|---|
| 1 | `Humidity3pm` | $27{,}965$ | 9 | `Pressure3pm` | $5{,}606$ |
| 2 | `Sunshine` | $26{,}594$ | 10 | `Temp3pm` | $4{,}419$ |
| 3 | `Cloud3pm` | $21{,}299$ | 11 | `MaxTemp` | $2{,}992$ |
| 4 | `Rainfall` | $14{,}993$ | 12 | `Evaporation` | $2{,}426$ |
| 5 | `Cloud9am` | $14{,}893$ | 13 | `WindSpeed9am` | $982$ |
| 6 | `Humidity9am` | $8{,}015$ | 14 | `WindSpeed3pm` | $879$ |
| 7 | `Pressure9am` | $6{,}961$ | 15 | `MinTemp` | $783$ |
| 8 | `WindGustSpeed` | $6{,}045$ | 16 | `Temp9am` | $92.5$ |

**Chi-square độc lập** với nhãn cho $6$ biến phân loại gốc (độ lớn hiệu ứng bằng Cramér's $V$, vì $p$-value mất ý nghĩa khi $n$ lớn):

| Biến | Số mức | $\chi^2$ | $df$ | Cramér's $V$ | Mức |
|---|---|---|---|---|---|
| `RainToday` | $3$ | $11{,}325.2$ | $2$ | $0.316$ | vừa |
| `Location` | $49$ | $2{,}743.1$ | $48$ | $0.155$ | yếu |
| `WindDir9am` | $17$ | $1{,}870.5$ | $16$ | $0.128$ | yếu |
| `WindGustDir` | $17$ | $1{,}276.6$ | $16$ | $0.106$ | yếu |
| `WindDir3pm` | $17$ | $1{,}072.7$ | $16$ | $0.097$ | không đáng kể |
| `Month` | $12$ | $367.8$ | $11$ | $0.057$ | không đáng kể |

**Mutual Information** (tổng MI gộp theo biến gốc, tập chọn): `Humidity3pm` $0.112$, `Sunshine` $0.105$, `RainToday` $0.095$, `Cloud3pm` $0.095$, `Cloud9am` $0.071$, `Rainfall` $0.061$, `Humidity9am` $0.037$, ... ; cuối bảng `MinTemp` $\approx 0$ và `Month` $0.002$.

**Nhận xét.** Ba phương pháp lọc đồng thuận về nhóm dẫn đầu: các biến khí tượng gắn trực tiếp với mưa (độ ẩm, mây, nắng, lượng mưa hôm nay). `RainToday` là biến phân loại có liên hệ mạnh nhất với nhãn ($V = 0.316$): hôm nay mưa thì ngày mai dễ mưa hơn. Ở cuối bảng, nhiệt độ buổi sáng (`Temp9am`, $F = 92.5$), `MinTemp` và `Month` gần như không phân biệt được hai lớp, nhất quán giữa ANOVA, MI và Cramér's $V$. Riêng `Month` có $p \approx 0$ nhưng $V = 0.057$: ví dụ rõ về việc ý nghĩa thống kê không đồng nghĩa với ý nghĩa thực tiễn.

### 6.3. Phương pháp dựa trên mô hình và mức đồng thuận

10 đặc trưng đứng đầu theo từng phương pháp (xếp hạng trên tập chọn, mức từng cột mã hóa):

| Hạng | ANOVA F | Mutual Information | Random Forest | Gradient Boosting | RFE (RFECV) |
|---|---|---|---|---|---|
| 1 | `Humidity3pm` | `Humidity3pm` | `Humidity3pm` | `Humidity3pm` | `Pressure3pm` |
| 2 | `Sunshine` | `Sunshine` | `Sunshine` | `Pressure3pm` | `RainToday_No` |
| 3 | `Cloud3pm` | `Cloud3pm` | `Cloud3pm` | `Sunshine` | `Cloud3pm` |
| 4 | `Rainfall` | `Cloud9am` | `Pressure3pm` | `Cloud3pm` | `RainToday_Yes` |
| 5 | `Cloud9am` | `Rainfall` | `Pressure9am` | `WindGustSpeed` | `Humidity3pm` |
| 6 | `RainToday_No` | `RainToday_No` | `Rainfall` | `Rainfall` | `Pressure9am` |
| 7 | `RainToday_Yes` | `RainToday_Yes` | `WindGustSpeed` | `RainToday_No` | `WindGustSpeed` |
| 8 | `Humidity9am` | `Humidity9am` | `Cloud9am` | `Evaporation` | `Sunshine` |
| 9 | `Pressure9am` | `Pressure9am` | `Humidity9am` | `Pressure9am` | `Month_7` |
| 10 | `Pressure3pm` | `Pressure3pm` | `Temp3pm` | `Location_te` | `WindDir3pm_NE` |

`Humidity3pm` đứng đầu ở $4/5$ phương pháp. Hai phương pháp lọc (ANOVA, MI) cho danh sách gần như trùng nhau; hai mô hình cây (RF, GB) ưu tiên thêm các biến áp suất và gió giật. **RFECV là ngoại lệ**: nó đặt `Pressure3pm` lên đầu và giữ cả các cột "giả" như `Month_7` và `WindDir3pm_NE`. Lý do: mô hình tuyến tính dựa vào hệ số hồi quy, mà hệ số bị ảnh hưởng bởi đa cộng tuyến (`Pressure9am`/`Pressure3pm`) và có thể khai thác hiệu ứng riêng của từng mức. RFECV (CV $3$-fold, thang đo F1) giữ $63/78$ đặc trưng.

### 6.4. Đường cong CV F1 theo số đặc trưng $k$

CV F1 $5$-fold của top-$k$ đặc trưng trên tập đánh giá:

| Phương pháp | $k$ cho F1 cao nhất | F1 cao nhất | $k$ theo 1-SE | F1 tại $k$ 1-SE |
|---|---|---|---|---|
| **Mutual Information** | $16$ | **$0.6215$** | $16$ | $0.6215$ |
| Random Forest | $12$ | $0.6182$ | $12$ | $0.6182$ |
| Gradient Boosting | $60$ | $0.6184$ | $12$ | $0.6124$ |
| RFE (RFECV) | $60$ | $0.6178$ | $30$ | $0.6127$ |
| ANOVA F-test | $78$ | $0.6178$ | $12$ | $0.6066$ |
| Chi-square (mục 6.5) | $60$ | $0.6199$ | – | – |
| *Dùng cả $78$ cột* | $78$ | $0.6178 \pm 0.0289$ | – | – |

**Phân tích.**

1. **Mọi phương pháp hội tụ về cùng một mức F1 $\approx 0.62$** khi $k$ đủ lớn. Khoảng chênh giữa phương pháp tốt nhất (MI, $0.6215$) và dùng cả $78$ cột ($0.6178$) chỉ là $0.0037$, **nhỏ hơn nhiều một sai số chuẩn** ($0.0289/\sqrt 5 \approx 0.013$). Lợi ích thật của chọn đặc trưng vì vậy là **gọn hơn $79\%$** ($16$ so với $78$ cột) và dễ diễn giải hơn, chứ không phải F1 cao hơn có ý nghĩa thống kê.
2. **Khác biệt giữa các phương pháp nằm ở hiệu quả khi $k$ nhỏ.** Theo quy tắc 1-SE, MI và RF chỉ cần $12$–$16$ đặc trưng, trong khi RFE cần $30$ và ANOVA $12$ nhưng F1 tại đó thấp hơn ($0.6066$): các biến mà ANOVA xếp cao có thể dư thừa thông tin lẫn nhau (ví dụ hai cột `RainToday`, hai cột độ ẩm), còn MI và cây bắt được cả quan hệ phi tuyến nên chọn bộ đa dạng hơn.
3. **Bộ đặc trưng được chọn:** $16$ cột theo **MI**: `Humidity3pm`, `Sunshine`, `Cloud3pm`, `Cloud9am`, `Rainfall`, `RainToday_No`, `RainToday_Yes`, `Humidity9am`, `Pressure9am`, `Pressure3pm`, `WindGustSpeed`, `Temp3pm`, `Evaporation`, `Location_te`, `Temp9am`, `WindSpeed3pm`. Gồm $13$ biến số cùng `RainToday` và `Location_te`; **không có cột hướng gió hay `Month`**, nhất quán với Cramér's $V$ và MI thấp của các biến này. Ba biến số bị loại là `MinTemp`, `MaxTemp`, `WindSpeed9am`.

### 6.5. Chi-square như một phương pháp lọc có đánh giá CV F1

Ở mục 6.2, Chi-square được dùng trên $6$ biến phân loại gốc, đúng yêu cầu của đề. Để mọi phương pháp lọc thống kê đều có đường CV F1, $78$ cột đã mã hóa được xếp hạng thêm bằng $\chi^2$ (đưa về $[0, 1]$ bằng `MinMaxScaler` vì $\chi^2$ cần giá trị không âm), theo cùng giao thức. Kết quả này **chỉ dùng để đối chiếu**: bộ đặc trưng cuối đã được chốt ở mục 6.4 trước khi xem, để tránh chọn lại sau khi nhìn kết quả.

| $k$ | $3$ | $5$ | $8$ | $12$ | $16$ | $20$ | $30$ | $40$ | $60$ | $78$ |
|---|---|---|---|---|---|---|---|---|---|---|
| F1 | $0.274$ | $0.457$ | $0.539$ | $0.584$ | $0.584$ | $0.618$ | $0.615$ | $0.617$ | $0.620$ | $0.618$ |
| $\pm$ SD | $0.022$ | $0.026$ | $0.025$ | $0.030$ | $0.026$ | $0.020$ | $0.030$ | $0.030$ | $0.026$ | $0.029$ |

$10$ cột đứng đầu theo $\chi^2$: `RainToday_Yes`, `Rainfall`, `RainToday_No`, `Cloud3pm`, `Cloud9am`, `Sunshine`, `Humidity3pm`, `Humidity9am`, `WindDir9am_N`, `Location_te`.

**Nhận xét.** F1 cao nhất của Chi-square là $0.6199$ tại $k = 60$, nằm trong một SE của phương pháp đã chọn (MI, $0.6215$) nên kết luận ở mục 6.4 **không đổi**. Nhưng Chi-square **kém hiệu quả ở $k$ nhỏ**: ở $k = 16$ chỉ đạt $0.584$ so với $0.6215$ của MI. Hai nguyên nhân hợp lý: $\chi^2$ chấm điểm từng cột độc lập nên ưu tiên các cột nhị phân phổ biến (`RainToday_*`, cả `WindDir9am_N`) trên các biến liên tục, và việc ép biến liên tục về $[0, 1]$ làm mất thông tin của đuôi.

### 6.6. Giảm chiều: PCA và t-SNE

**PCA** trên $78$ đặc trưng cần **$35 / 49 / 65$ thành phần** để giữ $90\% / 95\% / 99\%$ phương sai (phương sai phân tán rộng vì phần lớn cột là cột nhị phân One-Hot gần như độc lập). F1 của chuỗi `PCA(k) + HistGradientBoosting`:

| Số thành phần | $2$ | $5$ | $10$ | $15$ | $20$ | $30$ | $40$ |
|---|---|---|---|---|---|---|---|
| CV F1 | $0.4962$ | $0.5618$ | $0.6064$ | $0.5981$ | $0.6002$ | $0.6030$ | $0.6022$ |
| $\pm$ SD | $0.028$ | $0.025$ | $0.021$ | $0.019$ | $0.023$ | $0.027$ | $0.024$ |

PCA đạt đỉnh $0.6064$ ở $k = 10$ rồi đi ngang. **Mọi cấu hình PCA đều thấp hơn bộ $16$ cột chọn theo MI ($0.6215$) và thấp hơn cả dùng toàn bộ đặc trưng ($0.6178$)**. Lý do: PCA không dùng nhãn nên giữ các hướng có phương sai lớn chứ không giữ các hướng phân biệt hai lớp, và nó làm mất cấu trúc ngưỡng theo từng biến mà mô hình cây khai thác được. Với $k = 2$ (dùng cho trực quan hóa) F1 chỉ $0.496$.

**t-SNE** (chạy trên mẫu con $8{,}000$ dòng sau khi chiếu PCA xuống $30$ chiều, để xử lý được kích thước lớn) chỉ dùng cho **trực quan hóa**. Silhouette theo nhãn trên các phép nhúng $2$D rất thấp:

| Phép nhúng 2D | Silhouette theo nhãn |
|---|---|
| PCA ($2$ chiều) | $0.121$ |
| t-SNE | $0.097$ |

Silhouette gần $0$ nghĩa là hai lớp chồng lấn mạnh trong không gian đặc trưng, phù hợp với bài toán dự báo thời tiết: không có ranh giới đơn giản giữa ngày mưa và không mưa nên cần mô hình phi tuyến (F1 lớp `Yes` cũng chỉ khoảng $0.62$). Đáng chú ý t-SNE **không** cải thiện silhouette so với PCA: t-SNE giữ cấu trúc láng giềng cục bộ chứ không tối đa hóa độ tách lớp, và kết quả phụ thuộc perplexity, hạt giống ngẫu nhiên.

### 6.7. Ablation: cờ báo khuyết, xử lý đa cộng tuyến và bộ đặc trưng đã chọn

Kiểm chứng bằng CV F1 các quyết định từ Chương 1 và Chương 2 ($\text{SE}$ của mốc B0 $\approx 0.013$):

| Biến thể | Số đặc trưng | CV F1 | Chênh lệch so với B0 | CV AUC |
|---|---|---|---|---|
| B0 Tất cả đặc trưng đã mã hóa | $78$ | $0.6178$ | – | $0.8754$ |
| B1 B0 + cờ báo khuyết | $85$ | $0.6198$ | $+0.0020$ | $0.8750$ |
| B2 S1 (bỏ `Temp9am`, `Temp3pm`, `Pressure3pm`) | $75$ | $0.6082$ | $-0.0096$ | $0.8696$ |
| B3 S2 (`TempRange` + `PressureChange`) | $76$ | $0.6206$ | $+0.0028$ | $0.8765$ |
| **B4 Bộ chọn (MI, $k = 16$)** | $16$ | **$0.6215$** | $+0.0037$ | $0.8710$ |
| B5 B4 + cờ báo khuyết | $23$ | $0.6185$ | $+0.0007$ | $0.8722$ |

- **Cờ báo khuyết không giúp ích** ($+0.002$ ở B1; $-0.003$ khi thêm vào B4) và mọi chênh lệch nằm trong một SE, nên **không đưa cờ vào pipeline cuối**. Một cách giải thích: `Location_te` đã mang thông tin "trạm nào có cảm biến".
- **Xử lý đa cộng tuyến.** S1 (bỏ cột) làm F1 giảm nhiều nhất ($-0.0096$), S2 (thay bằng biến hiệu số) nhích nhẹ ($+0.0028$); cả hai vẫn trong một SE. Mô hình cây không bị đa cộng tuyến ảnh hưởng như hồi quy tuyến tính, nên bỏ biến chỉ để giảm VIF có thể làm mất thông tin hữu ích (`Temp3pm`, `Pressure3pm` mang tín hiệu riêng về trạng thái buổi chiều). Do đó đề xuất S2 ở Chương 1 chỉ thực sự cần cho các mô hình tuyến tính.
- **Bộ đặc trưng đã chọn** vẫn có VIF lớn nhất $20.63$ (trong $13$ biến số của nó; mốc $16$ biến là $56.39$) vì còn các cụm `Temp9am`/`Temp3pm` và `Pressure9am`/`Pressure3pm`. Chấp nhận được cho mô hình cây ở Chương 7; nếu dùng mô hình tuyến tính cần áp dụng thêm S2.

---

## Chương 7. Pipeline tiền xử lý hoàn chỉnh và đánh giá trên tập Test

> Notebook `02_preprocessing_tabular.ipynb`, Phần 6.

### 7.1. Thiết kế

Các bước ở Chương 2–6 được gom thành đối tượng `WeatherPreprocessor` (`preprocessing_utils.py`), tương thích `sklearn`:

**dữ liệu thô → MICE có chặn miền vật lý → chuẩn hóa hỗn hợp → mã hóa (Target Encoding out-of-fold cho Train) → chọn $16$ đặc trưng**

Đối tượng `fit` duy nhất trên Train, lưu bằng `pickle` và áp lên **dữ liệu thô** mới (còn giá trị thiếu, hướng gió dạng chuỗi). Fit và biến đổi mất $17.7$ giây; ma trận đầu ra: Train $113{,}754 \times 16$, Test $28{,}439 \times 16$.

### 7.2. Kiểm tra tái lập và chống rò rỉ

| Kiểm tra | Kết quả |
|---|---|
| Sai lệch tuyệt đối lớn nhất so với ma trận xây từng bước | $0$ (Train) và $0$ (Test) |
| Pipeline nạp lại từ `pickle` dự báo trùng khớp trên dữ liệu thô | Đúng |
| Mọi tham số học được (MICE, scaler, bảng Target Encoding, danh sách cột chọn) | Chỉ ước lượng trên Train |

Target Encoding của Train là out-of-fold; chọn đặc trưng dùng tập chọn tách biệt với tập đánh giá; Test chỉ được `transform` và chấm **đúng một lần**. (MICE vẫn phát cảnh báo chưa đạt tiêu chí dừng ở `max_iter = 10`, đã nêu ở Chương 2.)

### 7.3. Kết quả trên tập Test (ngưỡng $0.5$)

| Chỉ số | Precision (`Yes`) | Recall (`Yes`) | F1 (`Yes`) | F1-macro | AUC-ROC |
|---|---|---|---|---|---|
| Test | $0.7553$ | $0.5380$ | $0.6284$ | $0.7701$ | $0.8892$ |

Ma trận nhầm lẫn (hàng = thực tế, cột = dự báo):

| | Dự báo `No` | Dự báo `Yes` |
|---|---|---|
| **Thực tế `No`** ($22{,}064$) | $20{,}953$ | $1{,}111$ |
| **Thực tế `Yes`** ($6{,}375$) | $2{,}945$ | $3{,}430$ |

**Nhận xét.**

- F1 trên Test ($0.628$) khớp với CV F1 trên Train ($\approx 0.62$): **không có dấu hiệu quá khớp hay rò rỉ**.
- Recall $0.538$ nghĩa là mô hình **bỏ sót gần một nửa số ngày mưa** ($2{,}945/6{,}375$). Đây là hệ quả của ngưỡng $0.5$ trên dữ liệu có $22\%$ lớp `Yes`: mô hình ưu tiên Precision ($0.755$). Nếu bỏ sót ngày mưa tốn kém hơn báo nhầm, có thể hạ ngưỡng hoặc tái cân bằng lớp (Chương 8).
- AUC $0.889$ cho thấy tín hiệu xếp hạng tốt hơn nhiều so với điểm hoạt động tại ngưỡng $0.5$: việc cải thiện Recall chủ yếu là bài toán chọn ngưỡng, không phải bài toán tiền xử lý.

---

## Chương 8. `[Nâng cao]` Phát hiện và xử lý mất cân bằng lớp

> Notebook `02_preprocessing_tabular.ipynb`, Phần 7.

### 8.1. Phương pháp và nguyên tắc

Với $\text{IR} \approx 3.5$ (mức vừa), ba kỹ thuật được so sánh với mốc không resample:

| Kỹ thuật | Cơ chế |
|---|---|
| Random Under-sampling (RUS) | Bỏ ngẫu nhiên mẫu lớp đa số đến khi hai lớp bằng nhau; mất thông tin nhưng huấn luyện nhanh |
| SMOTE | Sinh mẫu thiểu số mới bằng nội suy tuyến tính: $x_{\text{new}} = x_i + \lambda (x_{nn} - x_i)$, $\lambda \sim U(0, 1)$ |
| ADASYN | Như SMOTE nhưng sinh *nhiều hơn* ở các mẫu thiểu số khó học (nhiều láng giềng thuộc lớp đa số) |

**Vì sao KHÔNG được resample trước khi chia Train/Test.** Tập Test phải mô phỏng dữ liệu thật chưa từng thấy với phân phối lớp thật. Nếu SMOTE/ADASYN chạy trên toàn bộ dữ liệu trước khi chia: (i) mẫu tổng hợp là **nội suy từ các mẫu thật** nên mẫu tổng hợp rơi vào Test có "bản gốc" hoặc láng giềng rất gần nằm trong Train, mô hình gần như đã thấy đáp án (rò rỉ thông tin); (ii) Test mất phân phối lớp thật (thành $50{:}50$), khiến Precision và F1 không còn phản ánh bài toán thực. Với RUS cũng vậy: bỏ mẫu trước khi chia làm Test không còn đại diện. Do đó chỉ resample **trên Train** và đo trên Test **nguyên bản chưa cân bằng** ($22.42\%$ `Yes`).

### 8.2. Kết quả

| Kỹ thuật | Dòng Train | `Yes` trong Train (%) | Precision | Recall | F1 (`Yes`) | F1-macro | AUC-ROC | Thời gian (s) |
|---|---|---|---|---|---|---|---|---|
| Không resample (mốc) | $113{,}754$ | $22.42$ | $0.7556$ | $0.5302$ | $0.6232$ | **$0.7672$** | **$0.8863$** | $2.1$ |
| Random Under-sampling | $51{,}004$ | $50.00$ | $0.5392$ | **$0.7986$** | **$0.6438$** | $0.7533$ | $0.8845$ | $1.3$ |
| SMOTE | $176{,}504$ | $50.00$ | $0.6081$ | $0.6516$ | $0.6291$ | $0.7585$ | $0.8687$ | $4.5$ |
| ADASYN | $175{,}490$ | $49.71$ | $0.5948$ | $0.6494$ | $0.6209$ | $0.7524$ | $0.8644$ | $8.4$ |

(Mốc dùng mô hình đánh giá `make_eval_model` nên hơi khác số của Chương 7.)

### 8.3. Phân tích

1. **Đánh đổi Precision – Recall.** Cả ba kỹ thuật làm Recall lớp `Yes` tăng ($+0.12$ với SMOTE/ADASYN, $+0.27$ với RUS) và Precision giảm ($-0.15$ đến $-0.22$): mô hình học trên dữ liệu $50{:}50$ nên dự báo `Yes` nhiều hơn.
2. **Lợi ích ròng nhỏ và không đồng nhất.** F1 (`Yes`) chỉ tăng rõ với RUS ($+0.021$); SMOTE tăng không đáng kể ($+0.006$), ADASYN giảm nhẹ ($-0.002$). **F1-macro giảm ở cả ba kỹ thuật**, vì F1 lớp `No` giảm nhiều hơn mức F1 của `Yes` tăng. Với $\text{IR} \approx 3.5$, tái cân bằng không phải cải thiện "miễn phí".
3. **AUC-ROC.** RUS giữ gần nguyên AUC ($-0.002$): nó chủ yếu **dịch điểm hoạt động** (tương đương hạ ngưỡng) chứ không thêm tín hiệu. SMOTE và ADASYN làm AUC giảm ($-0.018$ và $-0.022$): thứ hạng xác suất kém đi. Nguyên nhân hợp lý là nội suy tuyến tính tạo giá trị phân số vô nghĩa cho cột nhị phân (`RainToday_No`/`RainToday_Yes`) và tạo mẫu tổng hợp trong vùng chồng lấn giữa hai lớp.
4. **ADASYN không vượt SMOTE.** Dù tập trung sinh mẫu ở vùng khó, ADASYN có Recall ($0.649$) và F1 ($0.621$) không cao hơn SMOTE ($0.652$ và $0.629$), mà chậm hơn khoảng $1.9$ lần ($8.4$ giây so với $4.5$ giây). Ở dữ liệu chồng lấn mạnh, tập trung vào vùng biên chủ yếu khuếch đại nhiễu.
5. **Giới hạn của SMOTE ở đây.** Bộ đặc trưng cuối có cột nhị phân; biến thể `SMOTENC` xử lý được cột phân loại nhưng cần chỉ rõ các cột đó, nằm ngoài phạm vi yêu cầu.

### 8.4. Minh họa thực nghiệm: resample trước khi chia

Trên mẫu con $30{,}000$ dòng của Train:

| Cách làm | Precision | Recall | F1 (`Yes`) | F1-macro | AUC-ROC | `Yes` trong tập kiểm tra (%) |
|---|---|---|---|---|---|---|
| **SAI**: SMOTE rồi mới chia | $0.8850$ | $0.8747$ | $0.8798$ | $0.8805$ | $0.9518$ | $50.0$ |
| **ĐÚNG**: chia rồi mới SMOTE | $0.6156$ | $0.6368$ | $0.6260$ | $0.7581$ | $0.8688$ | $22.3$ |

Cách làm sai cho F1 $0.880$ và AUC $0.952$, so với $0.626$ và $0.869$ ở cách đúng: **lạc quan giả tạo $+0.25$ F1**. Hai nguồn: mẫu tổng hợp trong tập kiểm tra là nội suy từ các mẫu nằm trong tập huấn luyện, và tập kiểm tra bị đổi sang $50\%$ `Yes` thay vì $22.3\%$ thật.

### 8.5. Kết luận

- Nếu ưu tiên **phát hiện ngày mưa** (Recall/F1 lớp `Yes`): **Random Under-sampling** là lựa chọn tốt nhất (F1 `Yes` cao nhất, AUC gần như không đổi, huấn luyện nhanh nhất).
- Nếu ưu tiên **F1-macro hoặc chất lượng xếp hạng xác suất**: giữ dữ liệu gốc và **điều chỉnh ngưỡng quyết định** là phương án rẻ và hiệu quả hơn SMOTE/ADASYN.

---

## Chương 9. Tổng kết Phần A

| Mục tiêu | Kết quả chính | Mức độ chắc chắn |
|---|---|---|
| Điền khuyết | MICE: RMSE $0.558$ (so với $0.812$ của $k$-NN $k=10$ và $0.996$ của Mean); ổn định qua $5$ mask ($p = 8.4 \times 10^{-5}$); lợi thế co lại khi thiếu cả trạm | Cao với MCAR; thấp với thiếu theo khối |
| Ngoại lai | $9$ cấu hình, Jaccard thấp giữa các họ; **không xóa dòng** vì ngoại lai mang tín hiệu nhãn (odds ratio tới $3.9$) | Cao |
| Chuẩn hóa | Hỗn hợp theo nhóm; Yeo-Johnson cho `Rainfall`/`Evaporation`, tránh cực trị giả của Quantile (Normal) | Cao |
| Mã hóa | One-Hot + Target-CV cho `Location` (H2, quy tắc 1-SE); các phương pháp không khác nhau có ý nghĩa về F1 | Trung bình (chênh lệch trong một SE) |
| Chọn đặc trưng | MI, $16/78$ cột, CV F1 $0.6215$ (so với $0.6178$ khi dùng tất cả): gọn hơn $79\%$, không tăng F1 có ý nghĩa | Trung bình |
| Pipeline | `WeatherPreprocessor`; Test: F1 `Yes` $0.628$, F1-macro $0.770$, AUC $0.889$ | Cao (đối chiếu CV khớp) |
| Mất cân bằng lớp | RUS cho F1 `Yes` cao nhất ($0.644$); SMOTE/ADASYN làm giảm AUC; resample trước khi chia lạc quan giả tạo $+0.25$ | Cao |

**Bài học xuyên suốt.** (1) Với cỡ mẫu lớn, $p$-value gần như vô nghĩa; độ lớn hiệu ứng và sai số chuẩn là căn cứ đúng. (2) Nhiều lựa chọn tiền xử lý (mã hóa, cờ khuyết, xử lý đa cộng tuyến, chọn đặc trưng) **không thay đổi F1 vượt sai số lấy mẫu** với mô hình cây; lợi ích thật nằm ở chi phí (số chiều), độ ổn định và khả năng diễn giải. (3) Giao thức đánh giá (tách tập chọn và tập đánh giá, resample sau khi chia) ảnh hưởng đến kết quả nhiều hơn bản thân kỹ thuật được so sánh.

# Phần B. Dữ liệu văn bản

## Chương 10. Dữ liệu và khám phá văn bản (Text EDA)

> Notebook `06_text_preprocessing.ipynb`, Phần 0–1.

### 10.1. Tập dữ liệu và chẩn đoán rò rỉ nhãn

*Women's E-Commerce Clothing Reviews* gồm $23{,}486$ bản ghi, $11$ cột: văn bản (`Title`, `Review Text`), siêu dữ liệu (`Clothing ID`, `Age`, `Positive Feedback Count`, `Division/Department/Class Name`), nhãn `Recommended IND` ($1$ = khuyên dùng, $0$ = không) và `Rating` (điểm sao $1$–$5$). Bài toán: dự đoán `Recommended IND` từ nội dung đánh giá.

**`Rating` phải bị loại vì rò rỉ nhãn.** Tỉ lệ `Recommended IND` theo từng mức `Rating`:

| `Rating` | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| % khuyên dùng ($=1$) | $1.90$ | $6.01$ | $41.41$ | $96.69$ | $99.81$ |
| % không khuyên dùng ($=0$) | $98.10$ | $93.99$ | $58.59$ | $3.31$ | $0.19$ |

`Rating` gần như xác định nhãn: chỉ riêng mức $3$ sao là còn mơ hồ. Đưa `Rating` vào mô hình sẽ cho kết quả cao giả tạo và làm mất ý nghĩa của việc tiền xử lý văn bản, nên cột này (cùng chỉ số dòng dư `Unnamed: 0`) bị loại ngay khi nạp dữ liệu.

### 10.2. Dữ liệu khuyết

| Cột | Thiếu | Tỉ lệ |
|---|---|---|
| `Title` | $3{,}810$ | $16.22\%$ |
| `Review Text` | $845$ | $3.60\%$ |
| `Division/Department/Class Name` | $14$ mỗi cột | $0.06\%$ |

Bảng giao thoa cho thấy $844$ dòng thiếu **cả** `Title` lẫn `Review Text`, $2{,}966$ dòng chỉ thiếu `Title`, và chỉ $1$ dòng thiếu `Review Text` mà còn `Title`. Quyết định:

- **Loại $845$ dòng thiếu `Review Text`** (còn $22{,}641$): không có nội dung văn bản thì không còn là bài toán xử lý văn bản (đây là hành động ở cấp bản ghi, không phụ thuộc phân phối toàn cục nên làm trước khi chia tập là hợp lệ).
- **Giữ $2{,}966$ dòng chỉ thiếu `Title`** và tạo cờ nhị phân `is_missing_title`, vì việc không đặt tiêu đề có thể tự nó mang thông tin.
- **Điền `"Unknown"` cho $14$ dòng** thiếu nhóm sản phẩm.

### 10.3. Bản ghi trùng lặp

Có $5$ bản ghi trùng y hệt (`Title` + `Review Text` + nhãn), thuộc $9$ dòng nằm trong các nhóm văn bản lặp lại. Nếu không xử lý trước khi chia tập, cùng một văn bản có thể xuất hiện ở cả Train lẫn Test, làm sai lệch đánh giá. Sau khi loại trùng còn **$22{,}636$ bản ghi**.

### 10.4. Phân phối nhãn và thống kê bề mặt

| Nhãn | Số mẫu | Tỉ lệ |
|---|---|---|
| $0$ (không khuyên dùng) | $4{,}101$ | $18.12\%$ |
| $1$ (khuyên dùng) | $18{,}535$ | $81.88\%$ |

$\text{IR} = 4.52 : 1$. Một mô hình luôn đoán lớp $1$ đạt Accuracy $81.9\%$; do đó chỉ số chính là Macro F1, F1 và Recall của lớp $0$, ROC-AUC. Dữ liệu được chia **Train $80\%$ / Test $20\%$ phân tầng**:

| Tập | Số mẫu | Lớp $0$ | Lớp $1$ | Tỉ lệ lớp $1$ |
|---|---|---|---|---|
| Train | $18{,}108$ | $3{,}281$ | $14{,}827$ | $81.88\%$ |
| Test | $4{,}528$ | $820$ | $3{,}708$ | $81.89\%$ |

**Đặc trưng bề mặt theo nhãn** (văn bản `Review Text`):

| Đặc trưng | Lớp $0$ (TB / trung vị) | Lớp $1$ (TB / trung vị) |
|---|---|---|
| Số ký tự | $318.2$ / $316$ | $306.4$ / $298$ |
| Số từ | $62.0$ / $61$ | $59.8$ / $58$ |
| Số dấu `!` | $0.31$ / $0$ | $0.71$ / $0$ |
| Số dấu `?` | $0.05$ / $0$ | $0.03$ / $0$ |
| Số từ viết hoa toàn bộ | $0.0$ / $0$ | $0.0$ / $0$ |

Lớp $1$ dùng dấu chấm than gấp khoảng $2.3$ lần lớp $0$ (hào hứng); `uppercase_words` bằng $0$ ở cả hai lớp nên không mang phương sai phân tách và bị loại.

### 10.5. Độ dài văn bản theo nhãn (Mann-Whitney U)

Trên văn bản ghép `Title + Review Text`:

| Đặc trưng | $U$ | $p$-value | Trung vị lớp $0$ / lớp $1$ | $\hat P(X_0 > X_1)$ | Rank-biserial $r$ |
|---|---|---|---|---|---|
| Số từ | $39{,}904{,}269$ | $5.35 \times 10^{-7}$ | $64$ / $61$ | $0.525$ | $0.050$ |
| Số ký tự | $40{,}015{,}138$ | $1.12 \times 10^{-7}$ | $334$ / $316$ | $0.526$ | $0.053$ |

**Thảo luận.** Kiểm định bác bỏ giả thuyết "hai lớp cùng phân phối độ dài" ($p < 10^{-6}$), nhưng **độ lớn hiệu ứng rất nhỏ**: xác suất một đánh giá lớp $0$ dài hơn một đánh giá lớp $1$ chỉ $\approx 0.525$ (rank-biserial $\approx 0.05$). $p$ nhỏ chủ yếu do cỡ mẫu lớn. Một cách giải thích hợp lý là đánh giá không khuyên dùng thường phải mô tả vấn đề (kích cỡ, chất liệu, trả hàng) nên dài hơn đôi chút. Đặc trưng độ dài được giữ lại nhưng không kỳ vọng đóng góp nhiều.

### 10.6. Từ vựng: Type-Token Ratio, top từ, word cloud

| Nhóm | Số token $N$ | Số từ khác nhau $\lvert V\rvert$ | TTR |
|---|---|---|---|
| Lớp $0$ | $266{,}332$ | $6{,}990$ | $0.0262$ |
| Lớp $1$ | $1{,}154{,}677$ | $13{,}129$ | $0.0114$ |
| Toàn bộ | $1{,}421{,}009$ | $14{,}607$ | $0.0103$ |

TTR của lớp $0$ cao gấp $2.3$ lần, nhưng **không** có nghĩa lớp $0$ phong phú từ vựng hơn: TTR giảm khi số token tăng (định luật Heaps, $\lvert V\rvert \approx K N^{\beta}$ với $\beta < 1$), mà lớp $1$ có số token gấp $4.3$ lần. So sánh công bằng cần lấy mẫu cùng số token, hoặc dùng chỉ số ít phụ thuộc độ dài như MTLD.

**Top từ.** Top-$50$ thô ở cả hai lớp bị chi phối bởi từ chức năng (`the`, `i`, `it`, `and`, `a` chiếm năm hạng đầu). Khác biệt nằm ở từ nội dung:

| | Lớp $0$ (không khuyên dùng) | Lớp $1$ (khuyên dùng) |
|---|---|---|
| Từ đặc trưng trong top-$50$ | `but` (hạng $10$), `not` ($13$), `too` ($21$), `back` ($37$), `small` ($38$), `ordered` ($47$), `material` ($50$) | `love` ($17$), `great` ($23$), `perfect` ($41$), `cute` ($46$), `beautiful` ($49$) |
| Top-$5$ từ nội dung (đã bỏ stop words) | `dress` ($2{,}100$), `like` ($1{,}878$), `fit` ($1{,}534$), `fabric` ($1{,}369$), `just` ($1{,}309$) | `dress` ($10{,}109$), `love` ($9{,}744$), `size` ($7{,}745$), `great` ($7{,}250$), `fit` ($6{,}396$) |

Lớp $0$ gắn với phàn nàn về kích cỡ, chất liệu và trả hàng; lớp $1$ với từ khen. Đáng chú ý, **`not` có mặt ở cả hai lớp** (hạng $22$ ở lớp $1$), nên phủ định phải được xử lý theo ngữ cảnh chứ không thể chỉ dựa vào việc từ đó có xuất hiện. Token `'` đứng hạng $48$ ở lớp $1$ là sản phẩm của biểu thức chính quy `[a-zA-Z']+`, cho thấy cần chuẩn hóa dấu nháy. Ở mức bigram thô, `love this` chỉ đứng hạng $8$ ở lớp $1$, sau các cụm chức năng như `in the`, `it is`, `and the`: các từ chức năng và dấu câu che lấp từ khóa cảm xúc và thuộc tính sản phẩm.

### 10.7. Định luật Zipf

| Phạm vi hạng | Độ dốc | $R^2$ |
|---|---|---|
| Toàn bộ $14{,}607$ hạng | $-1.780$ | $0.9755$ |
| Hạng $10$–$1{,}000$ | $-1.219$ | $0.9844$ |

Số từ chỉ xuất hiện một lần (*hapax legomena*): $6{,}215$, tức $42.5\%$ từ vựng.

**Thảo luận.** $R^2$ cao cho thấy quan hệ lũy thừa nhìn chung đúng, nhưng độ dốc toàn cục $-1.78$ **dốc hơn nhiều** giá trị $-1$ của Zipf lý tưởng. Nguyên nhân: (i) ở $\approx 100$ hạng đầu, các từ chức năng không tăng tần suất nhanh như Zipf dự đoán (đường cong lõm, mô tả tốt hơn bằng dạng Zipf–Mandelbrot $f \propto (r+b)^{-s}$); (ii) ở đuôi (hạng trên $\approx 1{,}000$), tần suất dốc hơn và có dạng bậc thang ở các giá trị $1, 2, 3$. Hồi quy OLS đặt trọng số như nhau cho mọi hạng và khoảng $93\%$ số điểm nằm ở $\log_{10} r > 3$, nên độ dốc bị phần đuôi kéo xuống. Ở **đoạn giữa (hạng $10$–$1{,}000$) độ dốc $-1.22$ gần Zipf lý tưởng**. Kết luận: kho văn bản tuân theo Zipf xấp xỉ ở vùng giữa và lệch ở hai đầu, như thường gặp với kho văn bản hữu hạn, miền hẹp.

**Hệ quả cho tiền xử lý:** (a) một nhóm nhỏ từ chức năng chiếm phần lớn token, nên cần xử lý stop words hoặc trọng số IDF; (b) đuôi dài từ hiếm làm từ vựng phình to, nên ngưỡng `min_df` sẽ cắt mạnh từ vựng (Chương 15: còn $4{,}234$ chiều với `min_df=5`) và tokenization dạng subword (BPE) giúp tránh OOV.

### 10.8. Khảo sát nhiễu đặc thù

| Loại nhiễu | Số văn bản | Tỉ lệ |
|---|---|---|
| Thẻ HTML | $0$ | $0.00\%$ |
| URL | $1$ | $0.00\%$ |
| Chứa chữ số | $8{,}834$ | $39.03\%$ |
| Từ viết tắt phủ định (`n't`) | $6{,}489$ | $28.67\%$ |
| Từ viết tắt khác (`'s`, `'re`, `'ve`, `'m`, `'ll`, `'d`) | $9{,}737$ | $43.02\%$ |
| Dấu chấm than `!` | $10{,}028$ | $44.30\%$ |
| Dấu hỏi `?` | $653$ | $2.88\%$ |
| Ký tự không thuộc ASCII | $30$ | $0.13\%$ |

**Kết luận từ EDA cho thiết kế pipeline:** (1) HTML và URL gần như không có nên các bước này ít tác dụng ở tập này (vẫn giữ để tổng quát); (2) **gần $29\%$ đánh giá chứa từ phủ định viết tắt** và dữ liệu gốc dùng `?` thay cho dấu nháy (`don?t`), nên phải khôi phục dấu nháy và bung từ viết tắt **trước** khi xóa dấu câu; (3) các tín hiệu cảm xúc như `!` bị xóa ở bước làm sạch nên phải trích xuất thành đặc trưng riêng trước; (4) phải giữ lại nhóm từ phủ định/đối lập khi lọc stop words.

---

## Chương 11. Chuẩn hóa văn bản theo từng bước

> Notebook `06_text_preprocessing.ipynb`, Phần 2.1–2.2.

### 11.1. Đặc trưng bề mặt và xử lý khuyết dữ liệu bảng

Các đặc trưng đếm dấu câu và độ dài **phải tính trước** khi làm sạch để không mất thông tin. Ma trận đặc trưng bề mặt gồm: `is_missing_title`, `char_len`, `word_count`, `exclamation_count`, `question_count` (`uppercase_words` bị loại vì bằng $0$). Kích thước: Train $18{,}108 \times 14$, Test $4{,}528 \times 14$ (kèm các cột metadata).

### 11.2. Pipeline sáu bước (áp dụng cộng dồn)

| Bước | Phép biến đổi | Biểu thức chính quy |
|---|---|---|
| 1 | Chữ thường | `s.lower()` |
| 2 | Giải mã thực thể HTML rồi xóa thẻ HTML | `<[^>]+>` |
| 3 | Xóa URL | `http\S+`, `www\.\S+` |
| 4 | Xóa mention và hashtag | `[@#]\w+` |
| 5 | Ký tự đặc biệt và số, **có điều kiện**: sửa lỗi `don?t` → `don't`, rồi thay mọi ký tự không phải `a–z` hoặc khoảng trắng bằng khoảng trắng | `(?<=[a-z])\?(?=t\b)`, rồi `[^a-z\s]` |
| 6 | Chuẩn hóa khoảng trắng | `\s+` → `" "` |

**Thước đo.** Với $\lvert V_k\rvert$ là số từ khác nhau trên Train sau bước $k$ (tách theo khoảng trắng): $\Delta_k = \frac{\lvert V_k\rvert - \lvert V_{k-1}\rvert}{\lvert V_{k-1}\rvert}$ và tỉ lệ so với văn bản gốc; tác động đến độ dài đo bằng số ký tự và số từ trung bình mỗi văn bản.

### 11.3. Kết quả

| Bước | $\lvert V\rvert$ (Train) | % so với bước trước | % so với gốc | Ký tự TB | Số từ TB |
|---|---|---|---|---|---|
| 0. Văn bản gốc | $36{,}232$ | $0.00$ | $0.00$ | $325.70$ | $63.06$ |
| 1. Chữ thường | $34{,}466$ | $-4.87$ | $-4.87$ | $325.70$ | $63.06$ |
| 2. Loại thẻ HTML | $34{,}449$ | $-0.05$ | $-4.92$ | $325.68$ | $63.06$ |
| 3. Loại URL | $34{,}449$ | $0.00$ | $-4.92$ | $325.68$ | $63.06$ |
| 4. Loại mention và hashtag | $34{,}426$ | $-0.07$ | $-4.98$ | $325.67$ | $63.06$ |
| 5. Ký tự đặc biệt và số (có điều kiện) | $12{,}861$ | $-62.64$ | $-64.50$ | $325.67$ | $63.65$ |
| 6. Chuẩn hóa khoảng trắng | $12{,}861$ | $0.00$ | $-64.50$ | $313.73$ | $63.65$ |

### 11.4. Phân tích

1. **Bước 5 chi phối gần như toàn bộ mức giảm từ vựng.** Từ vựng giảm từ $36{,}232$ xuống $12{,}861$ ($-64.50\%$, bớt $23{,}371$ từ); riêng bước 5 bớt $21{,}565$ từ, **khoảng $92\%$** tổng mức giảm. Nguyên nhân: các biến thể dính dấu câu (`dress,`, `dress.`, `dress!`) trước đó được tính là các từ khác nhau.
2. **Chữ thường** gộp biến thể hoa/thường, giảm $1{,}766$ từ ($-4.87\%$).
3. **HTML, URL, mention/hashtag gần như không có tác dụng** ở tập này ($-0.05\%$, $0.00\%$, $-0.07\%$; tổng bớt $40$ từ), phù hợp kết quả khảo sát nhiễu ở Chương 10. Vẫn giữ để pipeline tổng quát.
4. **Tác động lên độ dài.** Số ký tự trung bình gần như không đổi qua bước $1$–$5$ ($325.70 \to 325.67$); số từ tăng nhẹ ở bước 5 ($63.06 \to 63.65$) vì ký tự đặc biệt được thay bằng khoảng trắng nên các token dính nhau (`a/b`) bị tách. Bước 6 gộp khoảng trắng nên ký tự trung bình giảm $3.67\%$ ($325.67 \to 313.73$) mà từ vựng và số từ không đổi.
5. **Đánh đổi và hạn chế của bước 5 liên quan đến phủ định.** Bước 5 xóa cả dấu câu lẫn chữ số nên mất tín hiệu như `!!!` (vì vậy `exclamation_count` được tính riêng ở mục 11.1). Quan trọng hơn, bước 5 thay dấu nháy bằng khoảng trắng, nên `don't` bị tách thành hai token `don` và `t`: **nếu chỉ dùng pipeline sáu bước này thì dấu hiệu phủ định bị mất**. Vì lý do đó, pipeline cuối ở Chương 14 **bung từ viết tắt trước** (`n't` → `not`) rồi mới bỏ ký tự đặc biệt. Các thí nghiệm so sánh tokenization, stop words và stemming (Chương 12–14) chạy trên văn bản của pipeline sáu bước; kết quả liên quan đến phủ định ở các chương đó cần đọc với lưu ý này.

---

## Chương 12. So sánh các chiến lược tokenization

> Notebook `06_text_preprocessing.ipynb`, mục 2.3.

### 12.1. Thiết lập

Bốn chiến lược, từ vựng chỉ xây trên Train, OOV đo trên Test:

1. **Word-level:** `nltk.word_tokenize` trên văn bản chuẩn hóa.
2. **Sentence-level:** `nltk.sent_tokenize` trên văn bản gốc viết thường (giữ dấu câu để tách câu); mỗi câu là một token.
3. **Character-level:** mỗi ký tự là một token.
4. **Subword BPE:** thư viện `tokenizers` của Hugging Face, `vocab_size = 8000`, chỉ huấn luyện trên Train; token không biểu diễn được thành `[UNK]` và tính là OOV.

**Tỉ lệ OOV trên Test** $= \frac{\#\{\text{token Test} \notin V_{\text{Train}}\}}{\#\{\text{token Test}\}}$. **BPE** bắt đầu từ bảng ký tự, lặp lại việc gộp cặp token liền kề xuất hiện nhiều nhất $\arg\max_{(a,b)} \text{count}(a, b)$ thành token mới cho đến đủ $8{,}000$ token.

### 12.2. Kết quả

| Chiến lược | Kích thước từ vựng | OOV Test (%) | Độ dài chuỗi TB (Test) |
|---|---|---|---|
| Word-level (NLTK) | $12{,}859$ | $0.4851$ | $63.88$ |
| Sentence-level (NLTK) | $85{,}641$ | $92.7417$ | $5.01$ |
| Character-level | $27$ | $0.0000$ | $315.17$ |
| Subword BPE ($8$k) | $8{,}000$ | $0.0000$ | $64.73$ |

### 12.3. Phân tích

- **Đánh đổi cốt lõi giữa cỡ từ vựng và độ dài chuỗi.** Character-level có từ vựng nhỏ nhất ($27$) nhưng chuỗi dài nhất ($315.17$, gấp $4.9$ lần word-level). Word-level ngược lại: chuỗi ngắn ($63.88$) nhưng từ vựng lớn ($12{,}859$). **BPE nằm giữa và nghiêng về phía tốt:** từ vựng nhỏ hơn word-level $37.8\%$ ($8{,}000$ so với $12{,}859$) mà chuỗi chỉ dài hơn $1.3\%$ ($64.73$ so với $63.88$).
- **OOV.** Word-level chỉ có $0.49\%$ OOV nhờ miền văn bản đồng nhất. OOV bằng $0\%$ ở character-level và BPE **không phải do chất lượng vượt trội mà do cơ chế**: mọi ký tự của văn bản chuẩn hóa đều nằm trong bảng ký tự gốc nên từ lạ luôn tách được thành các mảnh có sẵn.
- **Sentence-level không phù hợp làm đơn vị từ vựng:** từ vựng $85{,}641$ (gấp $6.7$ lần word-level), OOV $92.74\%$ vì hầu như mỗi câu chỉ xuất hiện một lần. Câu là đơn vị phân đoạn, không phải đơn vị mã hóa; nó hữu ích khi kết hợp với mô hình nhúng câu (Chương 16).
- **Lựa chọn.** Với BoW/TF-IDF (Chương 15), **word-level** phù hợp vì OOV rất thấp và token có nghĩa trực tiếp. BPE đáng cân nhắc khi cần giảm cỡ từ vựng hoặc xử lý lỗi chính tả, từ mới.

---

## Chương 13. Ảnh hưởng của việc loại bỏ stop words

> Notebook `06_text_preprocessing.ipynb`, mục 2.4.

### 13.1. Thiết lập

`CountVectorizer(min_df=3)` trên văn bản chuẩn hóa ở Chương 11. So sánh **không loại** stop words với **loại** theo danh sách tiếng Anh chuẩn của scikit-learn ($318$ từ, gồm cả `not`, `no`, `never`, `very`, `too`). Thước đo: **Mutual Information trung bình** $I(X_t; Y) = \sum_{x,y} p(x,y)\log\frac{p(x,y)}{p(x)p(y)}$ trên Train, và **Naive Bayes đa thức** (huấn luyện Train, đánh giá Test).

### 13.2. Kết quả

| Cấu hình | $\lvert V\rvert$ | MI TB ($\times 10^{-4}$) | Accuracy | Macro F1 | F1 lớp $0$ | ROC-AUC |
|---|---|---|---|---|---|---|
| Giữ stop words | $5{,}716$ | $2.2889$ | $0.8843$ | $0.8241$ | $0.7213$ | $0.9336$ |
| Loại stop words (English) | $5{,}447$ | $2.0009$ | $0.8843$ | $0.8176$ | $0.7073$ | $0.9301$ |

Chênh lệch khi chuyển từ Giữ stop words sang Loại stop words (English): $\Delta \lvert V\rvert = -269$ ($-4.71\%$), $\Delta \text{MI TB} = -0.2880 \times 10^{-4}$ ($-12.58\%$), $\Delta \text{Accuracy} = 0.0000$, $\Delta \text{Macro F1} = -0.0065$, $\Delta \text{F1 class } 0 = -0.0140$, $\Delta \text{ROC-AUC} = -0.0035$.

### 13.3. Phân tích

- **Giảm chiều không đáng kể**. Loại stop words chỉ bớt $269$ từ ($-4.71\%$), nhỏ hơn nhiều mức giảm từ chuẩn hóa ở Chương 11.
- **Phần bị loại giàu thông tin hơn mức trung bình**. MI trung bình của từ vựng giảm $12.58\%$ (làm tròn $-12.6\%$, từ $2.2889 \to 2.0009 \times 10^{-4}$) dù chỉ bớt $4.71\%$ số từ. Tính ngược từ hai con số, các từ bị loại có MI trung bình khoảng $8.1 \times 10^{-4}$, gấp khoảng $3.5$ lần MI trung bình toàn từ vựng. (Đây là ước tính suy ra từ bảng, chưa kiểm tra trực tiếp từng từ.) Điều này hợp lý vì danh sách chuẩn chứa cả các từ mang sắc thái đánh giá như not, no, never, very, too.
- **Hiệu năng không cải thiện mà giảm nhẹ.** Accuracy không đổi ($0.8843$) nhưng Macro F1 giảm $0.0065$, F1 lớp $0$ giảm $0.0140$, ROC-AUC giảm $0.0035$. Accuracy bị lớp đa số chi phối nên không phản ánh; F1 lớp $0$ mới thấy tác động lên lớp thiểu số. Mức giảm nhỏ, từ một lần chia Train/Test, nhưng cả ba thước đo nhạy với lớp thiểu số đi cùng hướng.
- **Kết luận.** Với bài toán dự đoán khuyến nghị, không nên loại stop words theo danh sách chuẩn: lợi ích giảm chiều rất nhỏ trong khi hiệu năng giảm nhẹ; giả thuyết hợp lý là do mất các từ phủ định và nhấn mạnh (chưa tách đo riêng bằng thực nghiệm trung gian trong mục này). Dựa trên lập luận đó, pipeline cuối (Chương 14) dùng danh sách stop words của NLTK nhưng giữ lại phủ định, liên từ đối lập và phó từ mức độ (KEEP_STOPWORDS), đồng thời gắn thẻ `_NEG`.

---

## Chương 14. Stemming, lemmatization và pipeline làm sạch cuối cùng

> Notebook `06_text_preprocessing.ipynb`, mục 2.5–2.6.

### 14.1. Thiết lập

| Phương pháp | Cơ chế | Đặc điểm |
|---|---|---|
| Porter | Luật cắt hậu tố qua nhiều bước | Gốc từ có thể không có nghĩa (`beautiful` → `beauti`) |
| Snowball (Porter2) | Bản cải tiến của Porter | Luật chặt chẽ hơn, gom mạnh hơn một chút |
| WordNet Lemmatizer | Tra từ điển WordNet | Bảo thủ hơn; phụ thuộc nhãn từ loại (POS) |

**Collision rate** $= 1 - \frac{\lvert V_{\text{after}}\rvert}{\lvert V_{\text{before}}\rvert}$: tỉ lệ từ vựng bị gộp; cao nghĩa là giảm chiều mạnh nhưng có nguy cơ gộp nhầm. Văn bản đã chuẩn hóa được lọc stop words NLTK (giữ phủ định/đối lập) trước khi biến đổi; mô hình đánh giá là `TfidfVectorizer(ngram_range=(1,2), min_df=5)` + `LogisticRegression(class_weight="balanced")`, $5$-fold phân tầng chỉ trên Train.

### 14.2. Kết quả

| Phương pháp | $\lvert V\rvert$ | Collision (%) | Accuracy | Macro F1 | ROC-AUC |
|---|---|---|---|---|---|
| Baseline (không chuẩn hóa gốc từ) | $12{,}700$ | $0.00$ | $0.8956 \pm 0.0052$ | $0.8419 \pm 0.0082$ | $0.9545 \pm 0.0035$ |
| Porter | $8{,}848$ | $30.33$ | $0.8984 \pm 0.0039$ | $0.8457 \pm 0.0061$ | $0.9532 \pm 0.0036$ |
| Snowball | $8{,}731$ | $31.25$ | $0.8982 \pm 0.0047$ | $0.8457 \pm 0.0071$ | $0.9533 \pm 0.0037$ |
| WordNet Lemmatizer | $10{,}026$ | $21.06$ | $0.8977 \pm 0.0061$ | $0.8450 \pm 0.0091$ | $0.9524 \pm 0.0036$ |

### 14.3. Phân tích

- **Mức giảm từ vựng.** Hai stemmer bớt $30$–$31\%$ ($3{,}852$ từ với Porter, $3{,}969$ với Snowball); lemmatizer chỉ bớt $21.06\%$ ($2{,}674$ từ). Snowball gom nhiều hơn Porter $117$ từ ($+0.92$ điểm phần trăm), phù hợp bản chất chặt chẽ hơn. Lemmatizer giảm ít hơn vì chỉ gộp biến cách có trong từ điển, còn stemmer cắt hậu tố theo luật kể cả hậu tố phái sinh.
- **Hiệu năng không phân biệt được.** Cả ba cho Accuracy và Macro F1 cao hơn baseline một chút (Accuracy $+0.0021$ đến $+0.0028$; Macro F1 $+0.0031$ đến $+0.0038$), ROC-AUC thấp hơn một chút ($-0.0012$ đến $-0.0021$), nhưng **mọi chênh lệch đều nhỏ hơn độ lệch chuẩn giữa các fold** ($0.004$–$0.009$). Kết luận an toàn: chuẩn hóa gốc từ **không làm giảm** hiệu năng đáng kể và **không cải thiện** đáng kể.
- **Đánh đổi.** Vì hiệu năng gần như không đổi, lợi ích thật nằm ở không gian đặc trưng: giảm $21$–$31\%$ chiều và dồn tần suất các biến thể vào cùng một đặc trưng. Cái giá: stemming tạo gốc không đọc được và có nguy cơ gộp nhầm; lemmatization giữ từ có nghĩa nhưng giảm chiều ít hơn và tốn chi phí tra từ điển.
- **Lựa chọn.** Do ba phương pháp không phân biệt được về hiệu năng, chọn theo tiêu chí phụ: **WordNet Lemmatizer** cho pipeline chính vì giữ từ có nghĩa (thuận lợi cho phân tích top từ, Word2Vec, Sentence Transformer) mà vẫn giảm $21\%$ từ vựng. Nếu mục tiêu là giảm chiều tối đa thì Snowball là phương án thay thế hợp lý.

### 14.4. Pipeline làm sạch cuối cùng (`clean_and_mark_negation`)

Pipeline tổng hợp các lựa chọn của Chương 11–14, tạo cột `clean_text` là đầu vào cho mọi biểu diễn ở Chương 15–16:

1. Chữ thường và rút gọn ký tự kéo dài quá $2$ lần (`sooo` → `soo`).
2. Sửa `don?t` → `don't` và **bung từ viết tắt** (`n't` → `not`, `'ve` → `have`, ...) *trước* khi bỏ dấu câu.
3. Tách token kết hợp dấu ngắt mệnh đề (`. ! ? , ; :`) và liên từ đối lập (`but`, `however`, `though`, ...) để giới hạn phạm vi phủ định.
4. **Gắn hậu tố `_NEG`** cho các từ đứng sau từ phủ định (`not`, `no`, `never`, ...) cho đến khi gặp dấu ngắt mệnh đề hoặc liên từ đối lập.
5. Loại stop words (**giữ** phủ định, đối lập, phó từ mức độ) và lemmatize.

Hai ví dụ kiểm tra:

| Gốc | Sau làm sạch |
|---|---|
| `Super soft and don?t require any hemming.` | `super soft not require_NEG hem_NEG` |
| `I had high hopes for this dress, not flattering at all, but the fabric is nice.` | `high hop dress not flat_NEG but fabric nice` |

Ví dụ đầu cho thấy lỗi `don?t` được sửa và bung thành `not`, phạm vi phủ định kéo đến dấu chấm. Ví dụ hai cho thấy phạm vi phủ định **dừng đúng ở dấu phẩy và liên từ `but`**, nên `fabric nice` không bị gắn `_NEG`, đúng với ý nghĩa câu.

**Hạn chế đã phát hiện.** Lemmatize hai lượt (động từ rồi tính từ) mà không có nhãn từ loại gây gộp nhầm: `flattering` → `flatter` (lượt động từ) → `flat` (lượt tính từ, vì `flatter` bị hiểu là dạng so sánh hơn của *flat*); `hopes` → `hop` vì NLTK chọn lemma ngắn nhất khi có nhiều ứng viên. Hệ quả: đặc trưng `not flat_neg` trong top $\chi^2$ (Chương 15) thực chất mang nghĩa *not flattering*; mô hình vẫn dùng được đặc trưng này nhưng diễn giải có thể sai. Cách khắc phục là gán từ loại bằng `nltk.pos_tag` trước khi lemmatize.

## Chương 15. Vector hóa văn bản và phân tích không gian đặc trưng

> Notebook `06_text_preprocessing.ipynb`, mục 3.0.

### 15.1. Năm biểu diễn và các thước đo

Năm biểu diễn của cùng kho văn bản (`clean_text` của Chương 14) được xây trên Train rồi áp lên Test:

| Biểu diễn | Định nghĩa | Tham số |
|---|---|---|
| **BoW** | $x_{d,t} = \text{count}(t, d)$ | unigram, `min_df=5`, `max_df=0.90` |
| **TF-IDF** ($n = 1$, $1$–$2$, $1$–$3$) | $x_{d,t} = (1 + \ln \text{count}) \cdot \left(\ln\frac{1+N}{1+\text{df}(t)} + 1\right)$, chuẩn hóa $\ell_2$ theo văn bản | `ngram_range=(1, n)` (gồm mọi n-gram từ $1$ đến $n$), `sublinear_tf=True` |
| **Word2Vec** | Skip-gram với negative sampling, vector văn bản là **trung bình** (mean pooling) các vector từ | $100$ chiều, window $5$, `min_count=3`, $5$ mẫu âm, $5$ epoch; cài đặt bằng NumPy, huấn luyện trên chính tập Train |

Các thước đo:

- **Sparsity** $= 1 - \frac{\text{nnz}}{N \cdot d}$.
- **Cosine similarity** giữa các cặp **cùng lớp** ($0$–$0$, $1$–$1$) và **khác lớp** ($0$–$1$), đo độ lớn chênh lệch bằng **Cohen's $d$** và $\text{pairwise AUC} = U/(n_1 n_2)$ của Mann-Whitney (xác suất một cặp cùng lớp có cosine cao hơn một cặp khác lớp).
- **Silhouette theo nhãn thật**: coi hai nhãn là hai cụm, $s(i) = \frac{b(i) - a(i)}{\max\{a(i), b(i)\}}$, khoảng cách $1 - \cos$.
- **t-SNE 2D** (perplexity $30$) chỉ để trực quan hóa; với ma trận thưa, chiếu xuống $50$ chiều bằng `TruncatedSVD` rồi chuẩn hóa $\ell_2$.
- **Bộ dò tuyến tính**: Logistic Regression (`class_weight="balanced"`) đánh giá trên Test, để nối các thước đo hình học với khả năng phân loại thực tế.

**Thiết kế lấy mẫu.** Do mất cân bằng lớp, các phép đo cosine, silhouette và t-SNE dùng một **mẫu cân bằng** từ Train ($1{,}500$ văn bản mỗi lớp, $3{,}000$ văn bản; không có văn bản rỗng nào), giống nhau cho mọi biểu diễn để so sánh công bằng.

### 15.2. Số chiều và độ thưa

| Biểu diễn | Số chiều | Khác $0$ / văn bản | Sparsity (%) | Bộ nhớ (MB) | Thời gian dựng |
|---|---|---|---|---|---|
| BoW (unigram) | $4{,}234$ | $28.0$ | $99.339$ | $5.87$ | khoảng $1$ s |
| TF-IDF ($n=1$) | $4{,}234$ | $28.0$ | $99.339$ | $5.87$ | khoảng $1$ s |
| TF-IDF ($n=1$–$2$) | $22{,}381$ | $45.4$ | $99.797$ | $9.47$ | khoảng $2$ s |
| TF-IDF ($n=1$–$3$) | $27{,}888$ | $48.4$ | $99.827$ | $10.09$ | khoảng $3$ s |
| Word2Vec (mean, $100$d) | $100$ | $100.0$ | $0.000$ | $6.91$ | khoảng $3$ phút |

(Không biểu diễn nào tạo ra văn bản rỗng trên Train. Thời gian là một lần đo trên máy cá nhân, chỉ nên đọc theo bậc độ lớn.)

**Phân tích.**

- **BoW và TF-IDF ($n=1$) giống hệt nhau về cấu trúc:** cùng từ điển ($4{,}234$ từ), cùng vị trí ô khác $0$, chỉ khác giá trị trong ô (số đếm thô so với trọng số TF-IDF chuẩn hóa).
- **Thêm n-gram làm số chiều tăng nhanh nhưng độ thưa tăng chậm.** Từ unigram sang bigram số chiều tăng $5.3$ lần ($4{,}234 \to 22{,}381$) trong khi số ô khác $0$ mỗi văn bản chỉ tăng từ $28.0$ lên $45.4$ ($\times 1.6$). Từ bigram sang trigram thêm $5{,}507$ chiều ($+24.6\%$) nhưng chỉ thêm khoảng $3$ ô khác $0$ mỗi văn bản ($45.4 \to 48.4$): phần lớn trigram quá hiếm (chỉ vừa đủ qua ngưỡng `min_df=5`) và mỗi văn bản chứa rất ít trigram.
- **Bộ nhớ tăng chậm hơn số chiều:** ma trận thưa chỉ lưu các ô khác $0$ nên bộ nhớ tỉ lệ với số ô khác $0$ ($\approx 12$ byte mỗi ô: $8$ giá trị $+ 4$ chỉ số cột), không theo số chiều. Số chiều tăng $6.6$ lần từ unigram đến trigram nhưng bộ nhớ chỉ tăng từ $5.87$ lên $10.09$ MB ($\times 1.7$).
- **Word2Vec dày đặc hoàn toàn** (sparsity $0\%$) và nặng hơn BoW ($6.91$ so với $5.87$ MB) dù chỉ $100$ chiều: ma trận dày lưu mọi ô ($4$ byte `float32`), còn BoW chỉ lưu khoảng $28$ ô mỗi văn bản. Định dạng thưa chỉ rẻ hơn khi mật độ dưới khoảng $1/3$. Đổi lại, huấn luyện Word2Vec bằng NumPy mất khoảng $3$ phút, chậm hơn BoW hai bậc độ lớn.
- **Từ điển Word2Vec ($5{,}650$ từ) lớn hơn từ điển BoW ($4{,}234$ từ)** vì hai ngưỡng khác nhau: Word2Vec giữ từ xuất hiện $\ge 3$ lần trên toàn kho (`min_count=3`), BoW yêu cầu từ xuất hiện trong $\ge 5$ văn bản khác nhau (`min_df=5`). Hai biểu diễn không nhìn thấy cùng một tập từ, điều cần lưu ý khi so sánh chúng.

### 15.3. Cosine similarity giữa cặp cùng lớp và khác lớp

Từ mẫu cân bằng có $1{,}124{,}250$ cặp $0$–$0$, $1{,}124{,}250$ cặp $1$–$1$ ($2{,}248{,}500$ cặp cùng lớp) và $2{,}250{,}000$ cặp $0$–$1$. Cohen's $d$ tính trên toàn bộ cặp; AUC cặp tính trên mẫu ngẫu nhiên $200{,}000$ cặp mỗi nhóm.

| Biểu diễn | $0$–$0$ | $1$–$1$ | Cùng lớp (TB) | Khác lớp | Chênh lệch | Tỉ số cùng/khác | Cohen's $d$ | AUC cặp |
|---|---|---|---|---|---|---|---|---|
| BoW | $0.1360$ | $0.1235$ | $0.1298$ | $0.1147$ | $0.0151$ | $1.132$ | $0.184$ | $0.553$ |
| TF-IDF ($n=1$) | $0.0468$ | $0.0479$ | $0.0474$ | $0.0398$ | $0.0076$ | $1.191$ | $0.211$ | $0.557$ |
| TF-IDF ($n=1$–$2$) | $0.0222$ | $0.0199$ | $0.0210$ | $0.0172$ | $0.0038$ | $1.221$ | $0.220$ | $0.561$ |
| TF-IDF ($n=1$–$3$) | $0.0200$ | $0.0176$ | $0.0188$ | $0.0153$ | $0.0035$ | $1.229$ | $0.219$ | $0.562$ |
| Word2Vec | $0.8821$ | $0.8834$ | $0.8828$ | $0.8637$ | $0.0191$ | $1.022$ | $0.324$ | $0.593$ |

**Phân tích.**

- **Hướng đúng nhưng rất yếu.** Ở cả $5$ biểu diễn cặp cùng lớp giống nhau hơn cặp khác lớp, nhưng Cohen's $d$ chỉ từ $0.184$ đến $0.324$ (hai nhóm cặp cách nhau chưa tới một phần ba độ lệch chuẩn) và AUC cặp từ $0.553$ đến $0.593$, so với $0.5$ của ngẫu nhiên. Hai thước đo nhất quán: với phân phối gần chuẩn $\text{AUC} \approx \Phi(d/\sqrt 2)$ cho $0.552$ (với $d = 0.184$) và $0.591$ (với $d = 0.324$), sát giá trị đo được. Boxplot cho thấy ba nhóm cặp chồng lấn gần như hoàn toàn trong cả $5$ biểu diễn.
- **Không so sánh được chênh lệch tuyệt đối giữa các biểu diễn.** Cột "chênh lệch" giảm từ $0.0151$ (BoW) xuống $0.0035$ (TF-IDF $n=1$–$3$) chủ yếu vì thang cosine co lại (cosine khác lớp giảm từ $0.1147$ xuống $0.0153$). Phải dùng đại lượng không phụ thuộc thang đo: Cohen's $d$, AUC cặp, tỉ số cùng/khác.
- **Hiệu ứng của trọng số và n-gram.** Từ BoW sang TF-IDF ($n=1$) trên cùng từ điển, $d$ tăng từ $0.184$ lên $0.211$; một cách giải thích hợp lý là IDF giảm trọng số các từ phổ biến vốn có ở cả hai lớp (chưa được kiểm chứng riêng). Thêm bigram tăng $d$ thêm $0.009$; thêm trigram không cải thiện ($d = 0.219$). Chênh lệch giữa $n = 1$–$2$ và $n = 1$–$3$ ($0.001$) quá nhỏ để kết luận.
- **Word2Vec: cosine cao nhưng gần như không có thông tin tuyệt đối.** Cosine của mọi nhóm cặp đều quanh $0.86$–$0.88$ vì mean pooling kéo các vector văn bản về một hướng chung do từ phổ biến chi phối; vì vậy tỉ số cùng/khác thấp nhất ($1.022$). Dù vậy $d$ ($0.324$) và AUC ($0.593$) vẫn cao nhất. Hướng cải thiện chưa thử: trừ vector trung bình toàn kho (*mean-centering*) trước khi tính cosine.
- **Không kết luận được lớp nào đồng nhất về từ vựng hơn:** cosine $0$–$0$ cao hơn $1$–$1$ ở $3$ trong $5$ biểu diễn nhưng chênh lệch rất nhỏ ($\le 0.013$) và đảo chiều ở TF-IDF ($n=1$) và Word2Vec.
- **Về kiểm định.** $p$-value hiển thị $0.0$ là do tràn số dưới, hiểu là $p < 10^{-300}$; với $200{,}000$ cặp mỗi nhóm và các cặp không độc lập (một văn bản tham gia nhiều cặp), $p$-value bị thổi phồng, nên kết luận dựa vào độ lớn hiệu ứng ($d$, AUC).

### 15.4. Silhouette và t-SNE

| Biểu diễn | Silhouette (cosine, không gian gốc) | Ước lượng $\frac{\Delta}{1 - \overline{\cos}_{\text{different}}}$ | Silhouette (t-SNE 2D) |
|---|---|---|---|
| BoW | $0.0168$ | $0.0171$ | $0.0458$ |
| TF-IDF ($n=1$) | $0.0079$ | $0.0079$ | $0.1249$ |
| TF-IDF ($n=1$–$2$) | $0.0039$ | $0.0039$ | $0.1765$ |
| TF-IDF ($n=1$–$3$) | $0.0035$ | $0.0036$ | $0.1627$ |
| Word2Vec | $0.1249$ | $0.1401$ | $0.2126$ |

**Phân tích.**

- **Không biểu diễn nào có cấu trúc cụm theo nhãn.** Theo quy ước Kaufman & Rousseeuw, silhouette dưới $0.25$ nghĩa là không có cấu trúc cụm đáng kể. Giá trị cao nhất là $0.1249$ (không gian gốc) và $0.2126$ (t-SNE), đều dưới ngưỡng này; với biểu diễn thưa, silhouette gốc chỉ $0.0035$–$0.0168$, gần như không phân biệt được với $0$.
- **Silhouette gốc thực chất là chênh lệch cosine tương đối.** Với hai cụm, $a(i) \approx 1 - \overline{\cos}_{\text{same}}$ và $b(i) \approx 1 - \overline{\cos}_{\text{different}}$, nên $s \approx \frac{\overline{\cos}_{\text{same}} - \overline{\cos}_{\text{different}}}{1 - \overline{\cos}_{\text{different}}}$; cột "ước lượng" tính từ số liệu mục 15.3 khớp với giá trị đo (khớp gần hoàn hảo ở $4$ biểu diễn thưa, lệch $0.015$ ở Word2Vec). Hệ quả: silhouette giảm khi tăng $n$ ($0.0079 \to 0.0039 \to 0.0035$) là **hiệu ứng của thang cosine**, không phải bằng chứng n-gram làm hai lớp xa nhau hơn (Cohen's $d$ thậm chí tăng nhẹ). Tương tự, BoW có silhouette cao hơn TF-IDF ($n=1$) dù $d$ ngược lại, vì silhouette không chuẩn hóa theo độ phân tán còn $d$ thì có.
- **Không nên đọc "Word2Vec gấp $7$–$36$ lần" theo nghĩa đen.** Silhouette của Word2Vec cao gấp $7.4$ lần BoW và $36$ lần TF-IDF ($n=1$–$3$), nhưng $d$ chỉ gấp $1.5$–$1.8$ lần. Phần lớn chênh lệch đến từ việc khoảng cách của Word2Vec co về vùng rất nhỏ ($1 - \cos \approx 0.12$–$0.14$). Kết luận định tính (Word2Vec tách hai lớp tốt nhất về hình học) nhất quán giữa silhouette, $d$ và AUC cặp; độ lớn thì không.
- **Silhouette t-SNE cao hơn nhiều nhưng đo thứ khác.** t-SNE giữ quan hệ láng giềng gần và bóp méo khoảng cách xa nên đo mức "thuần nhãn cục bộ" chứ không phải độ tách toàn cục; kết quả phụ thuộc perplexity, seed và bước SVD. Hai cột silhouette không so sánh trực tiếp được, và thứ hạng giữa các biểu diễn thưa **đảo ngược** giữa hai cột (gốc: BoW cao nhất; t-SNE: TF-IDF $n=1$–$2$ cao nhất, BoW thấp nhất). Chỉ nên kết luận: Word2Vec cao nhất ở cả hai cột; thứ hạng các biểu diễn còn lại không ổn định.
- **Hình t-SNE.** Ở cả $5$ panel hai lớp trộn lẫn trên phần lớn mặt phẳng, không tạo hai vùng riêng. Word2Vec cho xu hướng rõ nhất (lớp $0$ dồn về một phía, lớp $1$ về phía còn lại, dải giữa vẫn trộn lẫn); ở TF-IDF ($n=1$–$2$, $n=1$–$3$) còn vài cụm nhỏ chặt gồm hầu hết điểm lớp $0$ ở mép. Có thể là các đánh giá có khuôn mẫu từ ngữ lặp lại mà n-gram bắt được; chưa được kiểm chứng bằng cách đọc văn bản trong cụm. Trục t-SNE không có ý nghĩa nên chỉ quan hệ lân cận đáng quan sát.

### 15.5. Bộ dò tuyến tính và tổng hợp

| Biểu diễn | Sparsity (%) | Cohen's $d$ | Silhouette gốc | Silhouette t-SNE | LR Macro F1 | LR F1 lớp $0$ | LR ROC-AUC |
|---|---|---|---|---|---|---|---|
| BoW | $99.34$ | $0.184$ | $0.0168$ | $0.0458$ | $0.8223$ | $0.7169$ | $0.9312$ |
| TF-IDF ($n=1$) | $99.34$ | $0.211$ | $0.0079$ | $0.1249$ | $0.8311$ | $0.7357$ | $0.9490$ |
| **TF-IDF ($n=1$–$2$)** | $99.80$ | $0.220$ | $0.0039$ | $0.1765$ | **$0.8442$** | **$0.7541$** | $0.9525$ |
| TF-IDF ($n=1$–$3$) | $99.83$ | $0.219$ | $0.0035$ | $0.1627$ | $0.8420$ | $0.7504$ | **$0.9527$** |
| Word2Vec | $0.00$ | **$0.324$** | **$0.1249$** | **$0.2126$** | $0.8140$ | $0.7120$ | $0.9426$ |

**Phân tích.**

- **Ảnh hưởng của trọng số:** trên cùng từ điển $4{,}234$ chiều, TF-IDF tăng Macro F1 thêm $0.0088$ và ROC-AUC thêm $0.0178$ so với đếm thô (nhờ sublinear tf, IDF và chuẩn hóa $\ell_2$).
- **Ảnh hưởng của n-gram:** thêm bigram tăng Macro F1 thêm $0.0131$ ($0.8311 \to 0.8442$). Thêm trigram không còn cải thiện (Macro F1 giảm $0.0022$, AUC chỉ tăng $0.0002$) dù thêm $5{,}507$ chiều: **dấu hiệu bão hòa**, các cụm ba từ quá hiếm để mô hình học được gì.
- **Hình học không dự đoán được hiệu năng phân loại.** Word2Vec tốt nhất trên cả ba thước đo hình học nhưng có Macro F1 thấp nhất; TF-IDF ($n=1$–$3$) có silhouette gốc thấp nhất nhưng F1 đứng thứ hai. Hệ số tương quan hạng Spearman giữa silhouette gốc và Macro F1 qua $5$ biểu diễn là $-0.9$ (với chỉ $5$ điểm, mang tính mô tả). Một cách giải thích hợp lý (chưa kiểm chứng): silhouette và cosine đo khoảng cách trên mọi chiều, nơi phần lớn biến thiên phản ánh chủ đề sản phẩm; còn Logistic Regression chọn ra một số ít từ có tính phân biệt cao mà mean pooling của Word2Vec làm loãng đi.
- **Độ tin cậy.** Kết quả từ một lần chia Train/Test, `C` chưa tinh chỉnh, BoW và Word2Vec không được chuẩn hóa thang đo (có thể bị thiệt so với TF-IDF vốn chuẩn hóa $\ell_2$). Chênh lệch cỡ $0.002$–$0.005$, như giữa $n=1$–$2$ và $n=1$–$3$, chưa đủ căn cứ kết luận.

**Kết luận chương: chọn TF-IDF ($n=1$–$2$).** Macro F1 cao nhất ($0.8442$), ROC-AUC ngang $n=1$–$3$ ($0.9525$ so với $0.9527$), nhưng ít hơn $5{,}507$ chiều ($22{,}381$ so với $27{,}888$, giảm $19.7\%$) và nhẹ hơn $0.6$ MB. So với $n=1$, đánh đổi: số chiều tăng $5.3$ lần lấy Macro F1 tăng $0.0131$, trong khi ma trận vẫn rất thưa ($99.80\%$) và chỉ nặng $9.5$ MB. Word2Vec trung bình kém hơn $0.0302$ Macro F1 và mất khoảng $3$ phút huấn luyện nên không được chọn làm biểu diễn chính.

---

## Chương 16. Hợp nhất đặc trưng, giảm chiều và ablation

> Notebook `06_text_preprocessing.ipynb`, mục 3.2–3.3 và Phần 4.1.

### 16.1. Hợp nhất đặc trưng văn bản và dữ liệu bảng

`ColumnTransformer` ghép khối TF-IDF ($n=1$–$2$, `min_df=5`, `max_df=0.90`, `sublinear_tf=True`) với các biến số chuẩn hóa (`StandardScaler`) và biến phân loại (`OneHotEncoder`, `handle_unknown="ignore"`):

| Khối | Số cột | Nguồn |
|---|---|---|
| TF-IDF (unigram + bigram) | $22{,}381$ | `clean_text` |
| Biến số | $7$ | `Age`, `Positive Feedback Count`, `char_len`, `word_count`, `exclamation_count`, `question_count`, `is_missing_title` |
| Biến phân loại (One-Hot) | $32$ | `Division Name`, `Department Name`, `Class Name` |
| **Tổng** | **$22{,}420$** | Train $18{,}108 \times 22{,}420$; Test $4{,}528 \times 22{,}420$ |

Khối văn bản chiếm $99.83\%$ số cột, nên đóng góp thực tế của $39$ cột bảng chỉ có thể đo bằng ablation (mục 16.4). Số chiều $22{,}381$ của khối TF-IDF **trùng khớp** với TF-IDF ($n=1$–$2$) ở Chương 15 (cùng cấu hình, cùng `clean_text` Train). `fit_transform` chỉ chạy trên Train; hai ma trận có cùng số cột. Cột `Rating` bị loại vì rò rỉ nhãn (Chương 10). *Số cột One-Hot ($32$) được suy ra từ hiệu số $22{,}420 - 22{,}381 - 7$.*

### 16.2. Giảm chiều khối TF-IDF: `TruncatedSVD` (LSA)

| Số thành phần $k$ | $50$ | $100$ | $200$ | $300$ |
|---|---|---|---|---|
| Phương sai giải thích tích lũy | $7.48\%$ | $11.86\%$ | $18.07\%$ | $22.50\%$ |
| Mức tăng mỗi thành phần so với mốc trước (điểm %) | $0.150$ | $0.088$ | $0.062$ | $0.044$ |

- **Phương sai phân tán rất rộng, không có điểm gập (elbow).** Với $k = 300$ (chỉ $1.34\%$ trong $22{,}381$ chiều gốc) SVD mới giữ được $22.50\%$ phương sai. Đây là hệ quả của dữ liệu văn bản: thông tin rải trên rất nhiều từ ít xuất hiện và n-gram hiếm, nên không nén được vào vài chục hướng chính như dữ liệu bảng.
- **Chọn $k = 200$ là quyết định thực dụng, không dựa vào ngưỡng phương sai:** nén khoảng $112$ lần ($0.89\%$ số chiều) nhưng bỏ đi $81.93\%$ phương sai; muốn giữ $80$–$90\%$ phải dùng số thành phần lớn hơn $300$ rất nhiều, lúc đó SVD không còn lợi về chiều.
- **Phương sai không đồng nghĩa với tính phân biệt:** SVD không dùng nhãn nên các hướng phương sai lớn thường phản ánh chủ đề chung (loại sản phẩm, từ phổ biến) chứ không nhất thiết là hướng phân biệt lớp "khuyên dùng" (giả thuyết hợp lý, bằng chứng gián tiếp ở mục 16.4). Mỗi thành phần là tổ hợp tuyến tính của hàng chục nghìn n-gram nên không đọc trực tiếp được.

### 16.3. Chọn đặc trưng bằng $\chi^2$

Top $15$ n-gram theo $\chi^2$ với nhãn (tập Train, `SelectKBest`):

| Hạng | N-gram | $\chi^2$ | Hạng | N-gram | $\chi^2$ |
|---|---|---|---|---|---|
| 1 | `disappoint` | $154.53$ | 9 | `go back` | $64.17$ |
| 2 | `return` | $119.75$ | 10 | `bad` | $63.74$ |
| 3 | `want love` | $99.63$ | 11 | `huge` | $62.30$ |
| 4 | `unflattering` | $97.30$ | 12 | `very disappoint` | $51.51$ |
| 5 | `cheap` | $84.47$ | 13 | `unfortunately` | $46.42$ |
| 6 | `not flat_neg` | $75.07$ | 14 | `poor quality` | $44.47$ |
| 7 | `poor` | $73.07$ | 15 | `way too` | $43.94$ |
| 8 | `flat_neg` | $72.52$ | | | |

**Phân tích.**

- **Các n-gram đứng đầu đều gắn với sự không hài lòng:** `disappoint`, `return`, các từ chê (`unflattering`, `cheap`, `poor`, `bad`), phàn nàn kích cỡ (`huge`, `way too`) và trả hàng (`return`, `go back`). Phù hợp với nhãn "có khuyên dùng hay không" và với đa số các từ này xuất hiện trong đánh giá không khuyên dùng (lưu ý $\chi^2$ chỉ đo mức **phụ thuộc**, không cho biết chiều; chiều chưa được kiểm chứng bằng tỉ lệ xuất hiện theo lớp).
- **Bigram và thẻ phủ định đóng góp thực sự.** Top $15$ có $6$ bigram (`want love`, `not flat_neg`, `go back`, `very disappoint`, `poor quality`, `way too`) và hai đặc trưng gắn `_NEG` (`not flat_neg` hạng $6$, `flat_neg` hạng $8$): n-gram $(1,2)$ và `_NEG` tạo ra đặc trưng có tính phân biệt cao. Bigram `want love` là sản phẩm của tiền xử lý: `wanted to love` → `want love` do từ chức năng bị loại. Lưu ý đặc trưng `flat_neg` thực chất mang nghĩa *not flattering* (xem hạn chế lemmatization, Chương 14).
- **Giữ ý nghĩa đặc trưng:** khác SVD, $\chi^2$ chọn lại nguyên vẹn n-gram gốc nên đọc và diễn giải được; cái giá là không gom được từ đồng nghĩa. Điểm $\chi^2$ tính trên trọng số TF-IDF không phải xác suất, không có ngưỡng "đủ lớn" cố định nên $k$ phải chọn bằng thực nghiệm; việc chọn chỉ dùng Train nên không rò rỉ nhãn Test.

### 16.4. Ablation: tác động của từng bước tiền xử lý

Tất cả cấu hình dùng Logistic Regression (`class_weight="balanced"`, `max_iter=1000`), vectorizer, scaler, bộ chọn đặc trưng chỉ `fit` trên Train; đánh giá trên cùng tập Test ($4{,}528$ văn bản, $820$ lớp $0$).

| Cấu hình | Số chiều | Accuracy | Macro F1 | F1 lớp $0$ | Recall lớp $0$ | ROC-AUC | PR-AUC |
|---|---|---|---|---|---|---|---|
| 1. Raw TF-IDF (baseline) | $31{,}141$ | $0.8955$ | $0.8430$ | $0.7522$ | $0.8756$ | $0.9506$ | $0.9872$ |
| 2. Cleaned + Negation | $22{,}381$ | $0.8964$ | $0.8442$ | $0.7541$ | $0.8768$ | $0.9525$ | $0.9883$ |
| **3. Full Pipeline** | $22{,}420$ | **$0.8969$** | **$0.8453$** | **$0.7559$** | $0.8817$ | **$0.9532$** | $0.9882$ |
| 4A. Full + $\chi^2$ ($k = 2000$) | $2{,}039$ | $0.8788$ | $0.8237$ | $0.7251$ | $0.8829$ | $0.9485$ | $0.9870$ |
| 4B. Full + SVD ($k = 200$) | $239$ | $0.8701$ | $0.8140$ | $0.7118$ | $0.8854$ | $0.9459$ | $0.9868$ |

**Ba mốc đầu: làm sạch giảm chiều mà không mất hiệu năng.**

- *Mốc 1 → 2:* số chiều giảm $8{,}760$ ($-28.1\%$) trong khi mọi chỉ số tăng nhẹ (Macro F1 $+0.0012$, F1 lớp $0$ $+0.0019$, ROC-AUC $+0.0019$).
- *Mốc 2 → 3 (thêm $7$ biến số và $32$ cột One-Hot):* Macro F1 $+0.0011$, F1 lớp $0$ $+0.0018$, Recall lớp $0$ $+0.0049$ ($0.8768 \to 0.8817$); chỉ thêm $39$ cột ($0.17\%$).
- *Cộng dồn mốc 1 → 3:* Macro F1 $+0.0023$, F1 lớp $0$ $+0.0037$, ROC-AUC $+0.0026$.
- **Thận trọng khi diễn giải.** Các chênh lệch $0.001$–$0.005$ từ một lần chia dữ liệu, một lần huấn luyện, với chỉ $820$ văn bản lớp $0$ (độ lệch chuẩn nhị thức thô của các chỉ số lớp $0$ vào cỡ $0.011$–$0.015$; do các cấu hình được chấm trên cùng tập Test nên chênh lệch cặp có phương sai nhỏ hơn, nhưng vẫn quá nhỏ để kết luận khi chưa kiểm định bootstrap hay McNemar). Kết luận hợp lý: **ba cấu hình này tương đương về hiệu năng**, lợi ích rõ ràng nhất của làm sạch là giảm $28\%$ số chiều. Mốc 2 gộp nhiều bước (chuẩn hóa, loại stop words, lemmatize, gắn `_NEG`) nên không tách được đóng góp riêng từng bước.

**Hai mốc giảm chiều: hiệu năng giảm rõ rệt.**

- So với mốc 3, $\chi^2$ ($k = 2000$) giảm số chiều $90.9\%$ và làm Macro F1 giảm $0.0216$, F1 lớp $0$ giảm $0.0308$, Accuracy giảm $0.0181$. SVD ($k = 200$) giảm $98.9\%$ chiều, Macro F1 giảm $0.0313$, F1 lớp $0$ giảm $0.0441$, Accuracy giảm $0.0268$.
- Các mức giảm này lớn gấp khoảng $10$–$30$ lần chênh lệch giữa ba mốc đầu nên nhiều khả năng là thật (chưa kiểm định). Hai cấu hình có số chiều chênh nhau gần $10$ lần nên không so sánh công bằng với nhau, nhưng cả hai cho thấy **giảm chiều ở bài toán này không miễn phí**, khớp với mục 16.2: SVD giữ phương sai chứ không giữ tính phân biệt.
- **Recall lớp $0$ tăng nhẹ nhưng precision giảm.** Recall lớp $0$ của $4$A và $4$B ($0.8829$, $0.8854$) cao hơn mốc 3 ($0.8817$) nhưng F1 lớp $0$ thấp hơn nhiều. Suy từ $P = \frac{F_1 R}{2R - F_1}$, precision lớp $0$ giảm từ $0.6615$ (mốc 3, khớp `classification_report`) xuống khoảng $0.615$ ($4$A) và $0.595$ ($4$B): mô hình sau khi nén gán nhãn "Not Rec." dễ dãi hơn.

**Báo cáo phân loại của mốc 3.**

| Lớp | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| $0$ (Not Rec.) | $0.6615$ | $0.8817$ | $0.7559$ | $820$ |
| $1$ (Rec.) | $0.9718$ | $0.9002$ | $0.9346$ | $3{,}708$ |
| Macro avg | $0.8166$ | $0.8910$ | $0.8453$ | $4{,}528$ |

- **Hành vi do `class_weight="balanced"`:** mô hình ưu tiên bắt lớp thiểu số (recall $0.8817$) với cái giá là precision lớp $0$ thấp ($0.6615$). Suy từ precision, recall và support: khoảng $723/820$ đánh giá không khuyên dùng được nhận ra (bỏ sót khoảng $97$), khoảng $370$ đánh giá khuyên dùng bị gán nhầm là không khuyên dùng. Nếu mục tiêu là phát hiện đánh giá tiêu cực thì đây là đánh đổi hợp lý; nếu muốn ít báo động giả hơn có thể nâng ngưỡng (chưa thử).
- **Accuracy dễ gây hiểu lầm:** $0.8969$ trông cao nhưng mô hình luôn đoán lớp $1$ cũng đạt $3{,}708/4{,}528 = 0.8189$.
- **Lưu ý về PR-AUC:** cột PR-AUC trong bảng tính với lớp $1$ làm lớp dương, tức lớp **đa số**, nên cao và gần như không phân biệt các mốc ($0.9868$–$0.9883$); để phản ánh lớp thiểu số cần lấy lớp $0$ làm lớp dương. Vì vậy chỉ số chính trong chương là Macro F1, F1 và Recall lớp $0$, ROC-AUC.

**Kết luận.** Chọn **mốc 3 (Full Pipeline, $22{,}420$ chiều)**: Macro F1, F1 lớp $0$, Accuracy và ROC-AUC cao nhất, ma trận thưa vẫn nhỏ gọn. $\chi^2$ là phương án thay thế nếu cần mô hình gọn hơn nhiều (giảm $90.9\%$ chiều, đổi lấy $0.0216$ Macro F1); SVD kém hơn ở cả hiệu năng lẫn khả năng diễn giải nên không được khuyến nghị.

---

## Chương 17. `[Nâng cao]` Sentence Transformer so với TF-IDF

> Notebook `06_text_preprocessing.ipynb`, mục 3.1.

### 17.1. Phương pháp

`all-MiniLM-L6-v2` là Transformer $6$ lớp, huấn luyện tương phản (*contrastive*) để các câu cùng nghĩa nằm gần nhau; vector văn bản là trung bình các vector token ở lớp cuối, chuẩn hóa $\ell_2$, cho ra **$384$ chiều dày đặc**. Khác TF-IDF (mỗi chiều là một n-gram), mỗi chiều ở đây không có nghĩa riêng. Đầu vào là **văn bản gốc** chỉ sửa lỗi `don?t` và khoảng trắng, *không* bỏ stop words hay lemmatize, vì Transformer cần ngữ cảnh tự nhiên (gồm cả `not`, `but`). Hai thí nghiệm trên tập Test:

1. **K-Means** ($k = 2$), chất lượng cụm đo bằng silhouette (khoảng cách $1-\cos$) trên mẫu con cố định `sub_idx` ($1{,}500$ văn bản: $400$ lớp $0$ và $1{,}100$ lớp $1$).
2. **Linear SVM** (`LinearSVC`, `class_weight="balanced"`, hiệu chỉnh xác suất bằng `CalibratedClassifierCV` $3$-fold để tính ROC-AUC), huấn luyện trên Train, đánh giá trên Test.

Đối thủ là TF-IDF ($n=1$–$3$) của Chương 15.

### 17.2. Kết quả

| Biểu diễn | Số chiều | K-Means silhouette | Accuracy | Macro F1 | F1 lớp $0$ | ROC-AUC |
|---|---|---|---|---|---|---|
| TF-IDF ($n=1$–$3$) | $27{,}888$ | $0.0051$ | **$0.9072$** | **$0.8357$** | **$0.7273$** | **$0.9521$** |
| Sentence Transformer (MiniLM) | $384$ | **$0.0431$** | $0.8807$ | $0.7847$ | $0.6410$ | $0.9255$ |

### 17.3. Phân tích

- **Về phân loại, TF-IDF thắng ở mọi chỉ số:** Macro F1 $+0.0510$, F1 lớp $0$ $+0.0863$, ROC-AUC $+0.0266$, Accuracy $+0.0265$. Chênh lệch lớn nhất ở lớp thiểu số. Sentence Transformer dùng ít chiều hơn khoảng $72.6$ lần nhưng với ma trận thưa và mô hình tuyến tính, số chiều lớn không phải bất lợi.
- **Giải thích về ngữ nghĩa.** MiniLM học đặt gần nhau các câu cùng chủ đề, cùng nghĩa tổng quát. Trong tập này mọi đánh giá đều nói về quần áo (váy, áo, size, chất liệu) nên hướng biến thiên lớn nhất của embedding là **chủ đề/loại sản phẩm**, không phải thái độ khuyên dùng. Quyết định "khuyên dùng hay không" lại phụ thuộc một số ít tín hiệu từ vựng cục bộ (`disappoint`, `return`, `unflattering`, `cheap`, cụm `not ... _NEG`, xem Chương 16). TF-IDF giữ mỗi tín hiệu thành một chiều riêng để SVM gán trọng số lớn; mean pooling của MiniLM trộn chúng với phần mô tả trung tính chiếm đa số văn bản, và đánh giá thường có cảm xúc trái chiều ("love the color but it runs small, returning it") nên lấy trung bình làm loãng phần quyết định. MiniLM cũng không được huấn luyện cho cảm xúc; tinh chỉnh trên nhãn của bài toán hoặc dùng mô hình sentiment có thể cho kết quả khác.
- **K-Means silhouette cao hơn nhưng không có nghĩa là tách theo nhãn.** Silhouette của MiniLM ($0.0431$) gấp khoảng $8.5$ lần TF-IDF ($0.0051$), nhưng cả hai dưới $0.05$: K-Means không tìm thấy cấu trúc hai cụm rõ ở cả hai không gian. Chỉ số này tính theo nhãn cụm do K-Means tự gán nên chỉ đo độ gọn của hai cụm đó. Mục 17.4 kiểm tra trực tiếp xem cụm có trùng nhãn không.

### 17.4. Cụm K-Means có trùng với nhãn thật không?

Dùng hai chỉ số không phụ thuộc cách đánh số cụm: **ARI** (tỉ lệ cặp văn bản được xếp nhất quán, hiệu chỉnh theo ngẫu nhiên; $0$ là ngẫu nhiên, $1$ là trùng khớp) và **NMI** (lượng thông tin về nhãn mà cụm cung cấp, về $[0,1]$), cùng silhouette theo nhãn thật (trên `sub_idx`).

| Biểu diễn | ARI | NMI | Silhouette theo nhãn thật | Kích thước $2$ cụm |
|---|---|---|---|---|
| TF-IDF ($n=1$–$3$) | $0.0798$ | $0.1524$ | $0.0027$ | $2{,}327$ / $2{,}201$ |
| Sentence Transformer | $-0.0123$ | $0.0011$ | $0.0357$ | $1{,}375$ / $3{,}153$ |

- **Cụm của MiniLM không liên quan đến nhãn:** ARI $= -0.0123$, NMI $= 0.0011$ đều $\approx 0$. Silhouette K-Means $0.0431$ ở mục 17.2 là độ gọn của một cách chia **không theo nhãn** (theo yếu tố khác chiếm ưu thế trong không gian $384$ chiều, nhiều khả năng chủ đề hoặc độ dài, chưa kiểm tra).
- **Cụm của TF-IDF có liên hệ yếu với nhãn** (ARI $0.0798$, NMI $0.1524$): trong không gian từ vựng nhãn để lại dấu vết, nhưng không đủ mạnh để K-Means tự phát hiện khi không có giám sát.
- **Hai silhouette đảo chiều.** Theo nhãn thật MiniLM ($0.0357$) cao gấp khoảng $13$ lần TF-IDF ($0.0027$): các văn bản cùng nhãn hơi gần nhau hơn trong không gian MiniLM, nhưng chênh lệch rất nhỏ và K-Means không tìm ra. Nhãn **có hiện diện yếu** trong không gian MiniLM nhưng bị các yếu tố khác lấn át khi phân cụm không giám sát.
- **Kích thước cụm:** lớp thiểu số chiếm khoảng $18\%$ trong khi K-Means cắt TF-IDF gần $50/50$ và MiniLM khoảng $30/70$; K-Means ưa cụm cân bằng nên không tái tạo được nhãn lệch $18/82$, vì vậy NMI và silhouette theo nhãn đáng tin hơn ARI ở đây.

### 17.5. Kết luận

Với bài toán dự đoán khuyến nghị trên dữ liệu này, **TF-IDF kết hợp thẻ `_NEG` tốt hơn Sentence Transformer** cả ở phân loại có giám sát (Macro F1 $0.8357$ so với $0.7847$) lẫn cấu trúc cụm không giám sát. Sentence Transformer hữu ích cho tìm kiếm ngữ nghĩa và phân cụm theo chủ đề, chịu được từ đồng nghĩa và lỗi chính tả, nhưng để làm đặc trưng phân loại cần tinh chỉnh hoặc ghép với đặc trưng từ vựng. (Số liệu TF-IDF ở chương này khác chương 15 vì dùng bộ phân loại khác: Linear SVM hiệu chỉnh xác suất thay cho Logistic Regression; chỉ so sánh hai biểu diễn trong cùng một bảng.)

---

## Chương 18. Xuất dữ liệu sạch và khả năng tái lập

> Notebook `06_text_preprocessing.ipynb`, mục 4.2.

| Tệp (`data/processed/`) | Nội dung | Kích thước |
|---|---|---|
| `reviews_train_clean.csv` | $18{,}108$ dòng: văn bản sạch (`clean_text`), đặc trưng bề mặt, metadata, nhãn | $4.46$ MB |
| `reviews_test_clean.csv` | $4{,}528$ dòng, cùng cấu trúc | $1.12$ MB |
| `X_train_tfidf_full.npz` | Ma trận đặc trưng hợp nhất $18{,}108 \times 22{,}420$ (thưa, nén) | $7.50$ MB |
| `X_test_tfidf_full.npz` | Ma trận $4{,}528 \times 22{,}420$ | $1.84$ MB |

- **Định dạng thưa tiết kiệm bộ nhớ rất nhiều:** lưu dạng dày đặc (`float64`) ma trận Train cần $\approx 18{,}108 \times 22{,}420 \times 8$ byte $\approx 3.0$ GB, so với $7.50$ MB ở dạng thưa nén, nhỏ hơn khoảng $400$ lần.
- **Kích thước tỉ lệ với số văn bản:** tệp Train lớn gấp khoảng $4.0$ lần tệp Test ở cả CSV ($4.46/1.12$) lẫn NPZ ($7.50/1.84$), đúng bằng tỉ lệ $18{,}108/4{,}528$.
- **Cách dùng:** dòng thứ $i$ của ma trận NPZ ứng với dòng thứ $i$ của CSV cùng tập; nhãn lấy từ cột `Recommended IND`. CSV đã bỏ `Title`, `Review Text`, `full_text_raw` để gọn; vẫn giữ `clean_text`.
- **Giới hạn:** NPZ không kèm tên cột hay bộ tiền xử lý đã `fit`, nên không thể biến đổi dữ liệu mới hay biết cột $j$ ứng với n-gram nào nếu không chạy lại notebook.

---

## Chương 19. Tổng kết Phần B

| Yêu cầu | Kết quả chính |
|---|---|
| Text EDA | Lớp $0$ dài hơn một chút (Mann-Whitney $p < 10^{-6}$ nhưng $r_{rb} \approx 0.05$: hiệu ứng rất nhỏ); TTR phụ thuộc số token nên không so sánh trực tiếp giữa hai lớp; Zipf: độ dốc $-1.78$ ($R^2 = 0.976$), $-1.22$ ở đoạn giữa; $42.5\%$ từ vựng là hapax |
| Pipeline chuẩn hóa | Từ vựng $36{,}232 \to 12{,}861$ ($-64.5\%$); bước bỏ ký tự đặc biệt và số đóng góp $92\%$ mức giảm; bước này tách `don't` thành `don`+`t` nên pipeline cuối bung viết tắt trước |
| Tokenization | Word-level OOV $0.49\%$; BPE và character OOV $0\%$ do cơ chế; sentence-level OOV $92.7\%$ nên không phù hợp làm đơn vị từ vựng |
| Stop words | Loại theo danh sách chuẩn làm Macro F1 của NB giảm ($0.8241 \to 0.8176$) và MI trung bình giảm $12.6\%$; pipeline cuối giữ lại phủ định, đối lập, phó từ mức độ |
| Stemming / Lemmatization | Collision $30.3\%$ / $31.3\%$ / $21.1\%$ (Porter / Snowball / WordNet); Macro F1 $5$-fold khác nhau ít hơn một độ lệch chuẩn; chọn WordNet (có gộp nhầm khi thiếu nhãn từ loại) |
| Vector hóa | TF-IDF ($n=1$–$2$) có Macro F1 cao nhất ($0.8442$); bão hòa ở trigram; Word2Vec tốt nhất về hình học nhưng phân loại kém nhất |
| Hợp nhất và giảm chiều | $22{,}420$ chiều ($22{,}381$ văn bản $+ 39$ bảng); SVD $k = 200$ chỉ giữ $18.07\%$ phương sai; $\chi^2$ chọn ra n-gram phàn nàn (`disappoint`, `return`) |
| Ablation | Làm sạch giảm $28\%$ chiều mà không mất hiệu năng; Full Pipeline Macro F1 $0.8453$; $\chi^2$ ($k = 2000$): $0.8237$; SVD ($k = 200$): $0.8140$ |
| `[Nâng cao]` Sentence Transformer | Linear SVM Macro F1 $0.7847$ so với $0.8357$ của TF-IDF; cụm K-Means không trùng nhãn (ARI $\approx 0$) |

**Bài học xuyên suốt Phần B.**

1. **Phủ định là thông tin sống còn** và dễ bị phá hủy bởi các bước "làm sạch" thông thường (xóa dấu nháy, loại stop words). Xử lý phủ định (bung viết tắt, giữ từ phủ định, gắn `_NEG` theo phạm vi mệnh đề) đáng giá hơn việc chọn giữa stemming và lemmatization.
2. **Các thước đo hình học (cosine, silhouette, t-SNE) không dự đoán được hiệu năng phân loại.** Mô hình tuyến tính khai thác một số ít chiều phân biệt cao; các thước đo toàn cục bị chi phối bởi chủ đề sản phẩm.
3. **Biểu diễn thưa theo từ vựng mạnh hơn biểu diễn ngữ nghĩa tổng quát** với nhãn mang tính từ vựng cục bộ như "khuyên dùng"; embedding đa dụng chưa tinh chỉnh không đủ.
4. **Nhiều lựa chọn tiền xử lý (stemming vs lemmatization, n-gram, ba mốc đầu của ablation) không khác nhau vượt sai số lấy mẫu**; lợi ích thật là giảm chiều và tăng khả năng diễn giải.

**Hạn chế.** Kết quả trên Test đến từ một lần chia dữ liệu; tham số `C` của các mô hình tuyến tính chưa tinh chỉnh; lemmatization không dùng nhãn từ loại; các thí nghiệm so sánh tokenization, stop words, stemming chạy trên văn bản của pipeline sáu bước (mất phủ định viết tắt); các chênh lệch dưới khoảng $0.005$ chưa được kiểm định (bootstrap, McNemar).

---

## Chương 20. Tổng kết chung và đối chiếu yêu cầu của đề

### 20.1. Điểm giống và khác giữa hai phần

| Khía cạnh | Phần A (bảng) | Phần B (văn bản) |
|---|---|---|
| Vấn đề dữ liệu nổi bật | Thiếu theo khối trạm (MAR), ngoại lai mang tín hiệu, đa cộng tuyến | Phủ định, từ vựng đuôi dài (Zipf), rò rỉ nhãn qua `Rating` |
| Kỹ thuật tạo khác biệt lớn nhất | Giao thức đánh giá (tách tập chọn và tập đánh giá; resample sau khi chia) | Xử lý phủ định (`_NEG`); n-gram bigram |
| Kỹ thuật **không** tạo khác biệt vượt sai số | Phương pháp mã hóa, cờ khuyết, chọn đặc trưng | Stemming vs lemmatization, trigram, ba mốc đầu ablation |
| Chuẩn mực giảm chiều | Chọn đặc trưng gọn $79\%$ mà F1 không đổi | Giảm chiều ($\chi^2$, SVD) làm F1 giảm |
| Mô hình cuối | Test: F1 `Yes` $0.628$, AUC $0.889$ | Test: Macro F1 $0.8453$, AUC $0.9532$ |

### 20.2. Ba nguyên tắc rút ra

1. **Chống rò rỉ phải được thiết kế từ đầu:** chia tập trước khi `fit` bất kỳ gì; Target Encoding out-of-fold; tách tập chọn đặc trưng khỏi tập đánh giá; resample chỉ trên Train; loại các cột tiết lộ nhãn (`Rating`). Các minh họa định lượng (AUC $0.907$ so với $0.505$ ở Target Encoding; F1 lạc quan $+0.25$ khi SMOTE trước khi chia) cho thấy bỏ qua các nguyên tắc này làm sai lệch kết quả nhiều hơn mọi lựa chọn kỹ thuật được so sánh.
2. **Ý nghĩa thống kê khác ý nghĩa thực tiễn:** với $n$ lớn, $p \approx 0$ ở hầu hết kiểm định (Shapiro/D'Agostino, Levene, Mann-Whitney, Cramér's $V$); kết luận cần dựa vào độ lớn hiệu ứng và sai số lấy mẫu.
3. **Chi phí và diễn giải cũng là tiêu chí chọn kỹ thuật** khi hiệu năng không phân biệt được: số chiều, thời gian (MICE nhanh hơn $k$-NN gần $20$ lần; Word2Vec NumPy chậm hơn BoW hai bậc), khả năng đọc đặc trưng ($\chi^2$ so với SVD), rủi ro rò rỉ.

### 20.3. Hạn chế chung và hướng mở rộng

- **Đánh giá một lần chia.** Phần lớn kết luận ở Test dựa trên một lần chia; nên bổ sung CV lặp, bootstrap hoặc McNemar cho các chênh lệch nhỏ.
- **Giao thức MCAR không phản ánh thiếu theo khối.** Đã bổ sung thử nghiệm che cả trạm; có thể nghiên cứu thêm điền khuyết theo từng trạm.
- **Mã hóa chu kỳ cho `Month`** ($\sin/\cos$) và mô hình hóa tính chuỗi thời gian của dữ liệu thời tiết chưa được thử; tính tự tương quan giữa các ngày liền kề cũng gợi ý chia theo thời gian thay vì ngẫu nhiên.
- **Lemmatization theo từ loại** (`nltk.pos_tag`), **mean-centering** cho Word2Vec, và **tinh chỉnh mô hình ngôn ngữ** trên nhãn của bài toán là các hướng cải thiện có kỳ vọng rõ nhất ở Phần B.
- **Tinh chỉnh ngưỡng quyết định** (Phần A: Recall `Yes` chỉ $0.538$ ở ngưỡng $0.5$; Phần B: precision lớp $0$ chỉ $0.66$) có thể quan trọng hơn mọi kỹ thuật tái cân bằng lớp.

### 20.4. Đối chiếu từng yêu cầu của đề với các chương

| Yêu cầu của đề | Nơi thực hiện |
|---|---|
| **(a) EDA:** kiểm định phân phối (Shapiro-Wilk, D'Agostino-Pearson), phân loại chuẩn/không chuẩn và dùng để chọn chuẩn hóa | Chương 1, mục 1.2; Chương 4 |
| **(a) EDA:** heatmap Pearson và Spearman, cặp $\lvert r\rvert > 0.9$, đề xuất xử lý | Chương 1, mục 1.3 (VIF, phương án S1/S2); kiểm chứng ở Chương 6, mục 6.8 |
| **(a) EDA:** `missingno`, Little's MCAR, phân loại MCAR/MAR/MNAR | Chương 1, mục 1.4 |
| **(a) Điền khuyết:** Mean, Median, Mode, $k$-NN ($k = 3, 5, 10$), MICE; che $10\%$ MCAR, RMSE | Chương 2 (kèm lặp nhiều mask và thử nghiệm thiếu cả trạm) |
| **(a) Ngoại lai:** IQR, Z-score, Isolation Forest ($0.01$, $0.05$, $0.10$), LOF ($10$, $20$, $50$), DBSCAN; tỉ lệ phát hiện, Jaccard, KS | Chương 3 |
| **(a) Chuẩn hóa:** Min-Max, Z-score, Robust, Quantile (uniform, normal); Levene; violin plot | Chương 4 |
| **(a) Mã hóa:** One-Hot, Ordinal, Target (CV), Binary (cho biến $> 20$ mức), Frequency; phương sai giải thích, VIF | Chương 5 |
| **(a) Chọn đặc trưng:** ANOVA, Chi-square, MI; độ quan trọng RF/GB; RFE với CV; PCA, t-SNE, UMAP; CV F1 $5$-fold và biểu đồ theo số đặc trưng | Chương 6 (UMAP ở mục 6.7) |
| **(a) Pipeline** hoàn chỉnh, đánh giá trên Test | Chương 7 |
| **(a) Nâng cao:** SMOTE, ADASYN, RUS; Precision, Recall, F1-macro, AUC-ROC trên Test chưa cân bằng | Chương 8 |
| **(b) Text EDA:** độ dài theo lớp (Mann-Whitney), word cloud và top-$50$ từ, TTR, Zipf | Chương 10 |
| **(b) Chuẩn hóa văn bản** từng bước, thay đổi từ vựng và độ dài | Chương 11 |
| **(b) Tokenization:** word (NLTK), sentence, character, BPE; kích thước từ vựng, OOV, độ dài chuỗi | Chương 12 |
| **(b) Stop words:** từ vựng, MI, hiệu năng, thảo luận | Chương 13 |
| **(b) Stemming, lemmatization:** Porter, Snowball, WordNet; collision rate; CV | Chương 14 |
| **(b) Vector hóa:** BoW, TF-IDF ($n = 1, 2, 3$), Word2Vec; số chiều, sparsity, cosine cùng/khác lớp, t-SNE, silhouette | Chương 15 |
| **(b) Nâng cao:** Sentence Transformer, K-Means silhouette, Linear SVM, giải thích khác biệt ngữ nghĩa | Chương 17 |
