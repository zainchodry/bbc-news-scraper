# BBC News Scraper (Selenium + BeautifulSoup + Python)

This project scrapes the latest **BBC World News** articles using **Selenium**, **BeautifulSoup**, and **Pandas**, and saves the results to CSV and Excel files.

---

## 📌 Features
- Scrapes BBC World News with **dynamic pagination**
- Extracts:
  - **Title**
  - **Description**
  - **Hours (Published time)**
  - **Country (if available)**
- Saves data to:
  - `bbc.csv`
  - `bbc.xlsx`
- Uses **headless Chrome** for fast execution

---

## 📂 Project Structure

```
bbc_news_scraper/
│
├── scraper.py        # Main script to run the scraper
├── requirements.txt  # Python dependencies
├── bbc.csv           # Output CSV file (after running)
├── bbc.xlsx          # Output Excel file (after running)
└── README.md         # Project documentation
```

---

## ⚙️ Requirements

Install the following dependencies:

```bash
pip install selenium beautifulsoup4 pandas openpyxl requests
```

Also, you need **Google Chrome** and **ChromeDriver** installed.

- **Check Chrome version**: `google-chrome --version`
- **Download ChromeDriver**: [https://chromedriver.chromium.org/downloads](https://chromedriver.chromium.org/downloads)

---

## 🚀 Usage

1. **Clone the repository** (or copy the script):
    ```bash
    git clone https://github.com/zainchodry/bbc-news-scraper.git
    cd bbc-news-scraper
    ```

2. **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3. **Run the scraper**:
    ```bash
    python scraper.py
    ```

4. **Check the outputs**:
    - `bbc.csv`
    - `bbc.xlsx`

---

## 🖼 Sample Output

| title                      | description                    | hourse    | country  |
|----------------------------|--------------------------------|----------|---------|
| Example BBC Headline       | Example short description      | 2h ago   | UK      |
| Another BBC Headline       | Another example description    | 5h ago   | US      |

---

## ⚠️ Notes
- BBC News website structure may change; you may need to **update CSS selectors** in `scraper.py`.
- To avoid getting blocked, the script uses a **random delay** between requests.

---

## 📜 License
This project is open-source and free to use.