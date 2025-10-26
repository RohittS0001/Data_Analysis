# Data_Analysis
# 🧠 Universal Data Analysis Toolkit (Pandas + NumPy + Seaborn)

A fully automated, beginner‑friendly **data analysis pipeline** built using **Pandas, NumPy, Matplotlib, and Seaborn**.  
This script intelligently loads, cleans, and visualizes **CSV** or **Excel** datasets — making it a perfect plug‑and‑play tool for quick insights and exploratory data analysis (EDA).

***

## 🚀 Features

- **Automatic File Detection:** Supports `.csv`, `.xls`, and `.xlsx` formats.
- **Data Cleaning Automation:**
  - Drops completely empty rows.
  - Detects and converts date columns automatically.
  - Fills missing numeric values with zeros.
  - Separates categorical and numerical columns.
- **Statistical Summary:**
  - Computes mean, median, and standard deviation for numeric columns.
- **Top Category Detection:**
  - Displays top occurring categorical values (with visualization).
- **Group‑wise Aggregation:**
  - Summarizes numeric data across categorical values.
- **Trend Analysis:**
  - Automatically detects and visualizes trends over time (if date columns exist).
- **NumPy Metrics:**
  - Reports Max, Min, and Standard Deviation using NumPy for precision.
- **Data Visualization:**
  - Creates informative visualizations with Seaborn and Matplotlib.
- **Error Handling:**
  - Graceful control flow on missing or invalid file paths.

***

## 🧩 Libraries Used

| Library | Description |
|----------|--------------|
| **pandas** | Data loading, cleaning, and analysis |
| **numpy** | Numerical calculations and statistics |
| **seaborn** | Data visualization (high‑level wrapper over Matplotlib) |
| **matplotlib.pyplot** | Plot customization and figure handling |
| **os** | File management and type extraction |

***

## ⚙️ Installation

To run this project, install the required Python libraries:

```bash
pip install pandas numpy matplotlib seaborn openpyxl xlrd
```

*(`openpyxl` is needed for `.xlsx` files and `xlrd` for legacy `.xls` formats.)*

***

## 🧾 Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/universal-data-analysis.git
   cd universal-data-analysis
   ```

2. Run the script in your IDE or terminal:
   ```bash
   python universal_data_analysis.py
   ```

3. When prompted:
   ```
   Enter your file path: Downloads/Financial Sample.xlsx
   ```

4. Enjoy a complete automated summary — including descriptive stats, visual charts, and time analyses!

***

## 🧼 How Data Cleaning Works

This project follows best practices of modern data cleaning workflows :[2][3][1]

| Step | Description |
|------|--------------|
| **1. Drop Empty Rows** | Uses `df.dropna(how='all')` to remove fully blank rows. |
| **2. Convert Date Columns** | Identifies columns containing “date” (case‑insensitive) and converts them to `datetime`. |
| **3. Handle NaNs** | Replaces missing numeric values with `0` and keeps other columns intact. |
| **4. Categorize Columns** | Separates numeric (`int`, `float`) and categorical (`object`) fields. |
| **5. Summarize & Visualize** | Automatically calculates descriptive stats and shows top frequencies with plots. |

This structured data‑cleaning pipeline ensures clean, consistent, and analysis‑ready data every time.

***

## 📊 Example Output

```
Dataset loaded successfully! (Downloads/Financial Sample.xlsx)

Data Cleaning Done!
Columns after cleaning: ['Segment', 'Country', 'Product', 'Units Sold', 'Date', 'Revenue']

Basic Statistics for numeric columns:
Revenue: Mean=5,318.40, Median=3,902.00, Std=2,180.55
Units Sold: Mean=217.75, Median=219.00, Std=66.24

Top 10 Categories by frequency in 'Segment':
Consumer       240
Corporate       180
Home Office      70
```

And the script automatically generates bar plots and trend charts if applicable.

***

## 📈 Visualizations

- **Bar Plot:** Frequency distribution of top 10 categories.  
- **Line Plot:** Trend of key numeric features over time.  
- **Heatmap (optional improvement):**
  ```python
  sns.heatmap(df[num_cols].corr(), annot=True, cmap='coolwarm')
  plt.show()
  ```

***

## 🛠️ Recommended Enhancements

- Add **duplicate removal** using `df.drop_duplicates(inplace=True)`.
- Introduce a **data summary report export** (`.csv` or `.html`).
- Implement **logging system** for tracking cleaning operations.
- Integrate a **correlation matrix or pairplot** for advanced users.
- Include exception handling for encoding issues in CSV files.

***

## 🧑‍💻 Author

**Rohit Sasane**  
BCA AIML Student | Python Developer | Data Analyst  
📍 Pune, India  
***
