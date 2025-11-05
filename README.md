# Stack Overflow Developer Survey - Dự án Phân tích Dữ liệu

Dự án phân tích và trực quan hóa dữ liệu từ Stack Overflow Developer Survey, bao gồm các dashboard tương tác và REST API để tìm kiếm việc làm.

## Giới thiệu

Dự án này phân tích xu hướng công nghệ trong cộng đồng lập trình viên thông qua dữ liệu khảo sát từ Stack Overflow. Kết quả bao gồm các biểu đồ và dashboard trực quan về:
- Công nghệ phổ biến (ngôn ngữ lập trình, database, platform, web framework)
- Xu hướng công nghệ tương lai
- Thông tin nhân khẩu học của lập trình viên
- API tìm kiếm việc làm

## Cấu trúc dự án

```
Project_StackOverFlow/
│
├── survey_data_updated.csv                 # Dữ liệu khảo sát chính
├── ne_110m_admin_0_countries/              # Shapefile cho bản đồ thế giới
│
├── main.py                                 # Script tạo biểu đồ top 10
├── dashboard.py                            # Dashboard công nghệ hiện tại
├── future_technology_dashboard.py          # Dashboard xu hướng tương lai
├── demographics_dashboard.py               # Dashboard nhân khẩu học
├── Jobs_API.ipynb                         # Flask REST API tìm kiếm việc làm
│
└── Kết quả (PNG files):
    ├── top_10_languages.png
    ├── top_10_desired_languages.png
    ├── top_10_databases.png
    ├── top_10_desired_databases.png
    ├── top_10_platforms.png
    ├── top_10_desired_platforms.png
    ├── technology_dashboard.png
    ├── future_technology_dashboard.png
    └── demographics_dashboard.png
```

## Các tính năng chính

### 1. Biểu đồ Top 10 (main.py)
Tạo 6 biểu đồ riêng lẻ về các công nghệ phổ biến nhất:
- Top 10 ngôn ngữ lập trình đang sử dụng và mong muốn
- Top 10 database đang sử dụng và mong muốn
- Top 10 platform đang sử dụng và mong muốn

**Chạy script:**
```bash
python main.py
```

### 2. Dashboard Công nghệ Hiện tại (dashboard.py)
Dashboard 2x2 panels hiển thị:
- **Panel 1**: Top 10 ngôn ngữ đang dùng (Stacked Bar Chart)
- **Panel 2**: Top 10 database đang dùng (Column Chart)
- **Panel 3**: Top 10 platform đang dùng (Word Cloud)
- **Panel 4**: Top 10 web framework đang dùng (Packed Bubble Chart)

**Chạy script:**
```bash
python dashboard.py
```

**Kết quả**: `technology_dashboard.png`

### 3. Dashboard Xu hướng Tương lai (future_technology_dashboard.py)
Dashboard 2x2 panels về công nghệ mong muốn:
- **Panel 1**: Top 10 ngôn ngữ mong muốn (Bar Chart)
- **Panel 2**: Top 10 database mong muốn (Column Chart)
- **Panel 3**: Top 10 platform mong muốn (Tree Map)
- **Panel 4**: Top 10 web framework mong muốn (Packed Bubble Chart)

**Chạy script:**
```bash
python future_technology_dashboard.py
```

**Kết quả**: `future_technology_dashboard.png`

### 4. Dashboard Nhân khẩu học (demographics_dashboard.py)
Dashboard 2x2 panels về thông tin nhân khẩu học:
- **Panel 1**: Phân bố độ tuổi (Pie Chart)
- **Panel 2**: Phân bố theo quốc gia (World Map)
- **Panel 3**: Phân bố theo trình độ học vấn (Bar Chart)
- **Panel 4**: Độ tuổi phân loại theo học vấn (Stacked Bar Chart)

**Chạy script:**
```bash
python demographics_dashboard.py
```

**Kết quả**: `demographics_dashboard.png`

### 5. Jobs Search REST API (Jobs_API.ipynb)
Flask REST API để tìm kiếm việc làm với các endpoint:

**Endpoints:**
- `GET /` - Trang chủ API
- `GET /data/all` - Lấy tất cả dữ liệu việc làm
- `GET /data?<params>` - Tìm kiếm việc làm theo tiêu chí

**Các tham số tìm kiếm:**
- `Job Title`: Tiêu đề công việc
- `Key Skills`: Kỹ năng chính (C, C++, Java, Python, JavaScript, v.v.)
- `Location`: Địa điểm (Los Angeles, New York, San Francisco, v.v.)
- `Role Category`: Danh mục vai trò
- `Job Experience Required`: Kinh nghiệm yêu cầu
- `Functional Area`: Lĩnh vực chức năng
- `Industry`: Ngành công nghiệp
- `Role`: Vai trò

**Ví dụ sử dụng:**
```python
# Tìm việc làm Python ở New York
GET /data?Key Skills=Python&Location=New York

# Tìm việc làm Java với kinh nghiệm cụ thể
GET /data?Key Skills=Java&Job Experience Required=5-10 years
```

## Yêu cầu hệ thống

### Python Version
- Python 3.7+

### Thư viện cần thiết
```bash
pip install pandas
pip install matplotlib
pip install seaborn
pip install wordcloud
pip install circlify
pip install squarify
pip install geopandas
pip install flask
pip install requests
```

## Hướng dẫn cài đặt

1. **Clone hoặc tải dự án về máy**

2. **Cài đặt các thư viện cần thiết:**
```bash
pip install pandas matplotlib seaborn wordcloud circlify squarify geopandas flask requests
```

3. **Đảm bảo có file dữ liệu:**
   - `survey_data_updated.csv` (58MB) - dữ liệu khảo sát chính
   - Shapefile sẽ tự động tải về khi chạy `demographics_dashboard.py`

4. **Chạy các script:**
```bash
# Tạo biểu đồ top 10
python main.py

# Tạo dashboard công nghệ hiện tại
python dashboard.py

# Tạo dashboard xu hướng tương lai
python future_technology_dashboard.py

# Tạo dashboard nhân khẩu học
python demographics_dashboard.py
```

5. **Chạy Jobs API:**
   - Mở `Jobs_API.ipynb` trong Jupyter Notebook
   - Chạy tất cả các cell
   - API sẽ khởi động tại `http://localhost:5000`

## Kết quả

Sau khi chạy các script, bạn sẽ có:

### Biểu đồ đơn lẻ:
- `top_10_languages.png` - Ngôn ngữ phổ biến
- `top_10_desired_languages.png` - Ngôn ngữ mong muốn
- `top_10_databases.png` - Database phổ biến
- `top_10_desired_databases.png` - Database mong muốn
- `top_10_platforms.png` - Platform phổ biến
- `top_10_desired_platforms.png` - Platform mong muốn

### Dashboard:
- `technology_dashboard.png` - Tổng quan công nghệ hiện tại
- `future_technology_dashboard.png` - Xu hướng công nghệ tương lai
- `demographics_dashboard.png` - Thông tin nhân khẩu học

## Nguồn dữ liệu

- **Survey Data**: Stack Overflow Developer Survey
- **Jobs Data**: [Kaggle - Jobs on Naukri.com](https://www.kaggle.com/promptcloud/jobs-on-naukricom) (Public Domain License)
- **World Map Shapefile**: Natural Earth (110m Admin 0 Countries)

## Công nghệ sử dụng

- **Python**: Ngôn ngữ lập trình chính
- **Pandas**: Xử lý và phân tích dữ liệu
- **Matplotlib & Seaborn**: Trực quan hóa dữ liệu
- **GeoPandas**: Xử lý dữ liệu địa lý và bản đồ
- **Flask**: REST API framework
- **WordCloud**: Tạo word cloud
- **Circlify**: Tạo packed bubble charts
- **Squarify**: Tạo tree maps

## Tác giả

**Lakshmi Holla** - IBM Skills Network

### Contributors:
- Malika Singla
- Ayushi Jain

## Changelog

| Date       | Version | Changed By     | Change Description      |
|------------|---------|----------------|-------------------------|
| 2022-01-03 | 0.1     | Lakshmi Holla  | Created Initial Version |

## License

Copyright © 2022 IBM Corporation. This project and its source code are released under the terms of the [MIT License](https://cognitiveclass.ai/mit-license).

## Lưu ý

- File `survey_data_updated.csv` có dung lượng lớn (58MB), đảm bảo đủ dung lượng ổ cứng
- Shapefile cho bản đồ thế giới sẽ tự động tải về khi chạy `demographics_dashboard.py` lần đầu
- API Flask chạy ở chế độ development, không nên sử dụng trong môi trường production
- Các biểu đồ sử dụng palette màu Viridis, Plasma, Cividis để đảm bảo dễ đọc

## Hỗ trợ

Nếu gặp vấn đề, vui lòng kiểm tra:
1. Đã cài đặt đầy đủ các thư viện chưa
2. File `survey_data_updated.csv` có tồn tại không
3. Phiên bản Python >= 3.7
4. Đủ RAM để xử lý file CSV 58MB
