import os
import re
import pypdf
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

def extract_data_from_pdf(pdf_path, csv_path):
    reader = pypdf.PdfReader(pdf_path)
    
    def parse_log_page(text):
        lines = text.strip().split('\n')
        records = []
        pattern = re.compile(r'^(192\.168\.1\.\d+)\s*(\d{4}-\d{2}-\d{2}\s+\d{1,2}:\d{2}:\d{2})\s*(GET|POST)\s+(\S+)\s+(\d{3})\s+(\d+)$')
        for line in lines:
            line = line.strip()
            m = pattern.match(line)
            if m:
                records.append(list(m.groups()))
        return records

    def parse_browser_page(text):
        lines = [l.strip() for l in text.strip().split('\n') if l.strip() and l.strip() != 'Browser']
        return lines

    p1_recs = parse_log_page(reader.pages[0].extract_text())
    p2_browsers = parse_browser_page(reader.pages[1].extract_text())
    p3_recs = parse_log_page(reader.pages[2].extract_text())
    p4_browsers = parse_browser_page(reader.pages[3].extract_text())
    p5_recs = parse_log_page(reader.pages[4].extract_text())
    p6_browsers = parse_browser_page(reader.pages[5].extract_text())

    all_recs = p1_recs + p3_recs + p5_recs
    all_browsers = p2_browsers + p4_browsers + p6_browsers

    for i in range(len(all_recs)):
        all_recs[i].append(all_browsers[i])

    df = pd.DataFrame(all_recs, columns=['IP_Address', 'Date_Time', 'Method', 'URL', 'Status_Code', 'Response_Time_ms', 'Browser'])
    df['Status_Code'] = df['Status_Code'].astype(int)
    df['Response_Time_ms'] = df['Response_Time_ms'].astype(int)
    df.to_csv(csv_path, index=False)
    return df

def get_dataframe():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "web_server_log_100_records.csv")
    pdf_path = os.path.join(base_dir, "web_server_log_100_records.pdf")

    if not os.path.exists(csv_path):
        alt_csv = os.path.join(base_dir, "P8", "web_server_log_100_records.csv")
        if os.path.exists(alt_csv):
            csv_path = alt_csv

    if not os.path.exists(pdf_path):
        alt_pdf = os.path.join(base_dir, "P8", "web_server_log_100_records.pdf")
        if os.path.exists(alt_pdf):
            pdf_path = alt_pdf

    if os.path.exists(pdf_path):
        return extract_data_from_pdf(pdf_path, csv_path)
    elif os.path.exists(csv_path):
        return pd.read_csv(csv_path)
    else:
        raise FileNotFoundError("Dataset PDF or CSV file not found.")

def main():
    print("=" * 80)
    print(" STOCK MARKET DASHBOARD - WEB SERVER LOG ANALYSIS (PANDAS LAB EXERCISE) ")
    print("=" * 80)

    print("\n" + "=" * 80)
    print(" PART A: LOAD AND DISPLAY THE DATASET")
    print("=" * 80)

    print("\n[Step 1] Pandas library imported successfully as 'pd'.")

    df = get_dataframe()
    print("[Step 2] Data extracted and loaded into DataFrame successfully!")

    print("\n[Step 3] First 10 Records (df.head(10)):")
    print(df.head(10))

    print("\n[Step 4] Last 10 Records (df.tail(10)):")
    print(df.tail(10))

    print("\n" + "=" * 80)
    print(" PART B: PERFORM FUNCTIONS TO VIEW DATA")
    print("=" * 80)

    print(f"\n1. Shape of Dataset (Rows, Columns): {df.shape}")
    print(f"\n2. Column Names:\n{df.columns.tolist()}")
    print("\n3. Data Types of All Columns:")
    print(df.dtypes)
    print("\n4. General Information (df.info()):")
    df.info()
    print("\n5. Descriptive Statistics (df.describe()):")
    print(df.describe())
    print("\n6. First 5 Rows (df.head(5)):")
    print(df.head(5))
    print("\n7. Last 5 Rows (df.tail(5)):")
    print(df.tail(5))
    print("\n8. Random Sample of 8 Records (df.sample(8)):")
    print(df.sample(8, random_state=42))
    print("\n9. Missing Values Count in Each Column (df.isnull().sum()):")
    print(df.isnull().sum())
    print("\n10. Number of Unique Values in Each Column (df.nunique()):")
    print(df.nunique())
    print("\n11. All Unique Browser Names:")
    print(df['Browser'].unique())
    print("\n12. Frequency of Each HTTP Status Code (df['Status_Code'].value_counts()):")
    print(df['Status_Code'].value_counts())

    print("\n" + "=" * 80)
    print(" PART C: APPLY INDEXING OPERATIONS ([] , .loc[] , .iloc[])")
    print("=" * 80)

    print("\nQuestion 1: Display only the Browser column:")
    print(df['Browser'])

    print("\nQuestion 2: Display the IP_Address and Status_Code columns:")
    print(df[['IP_Address', 'Status_Code']])

    print("\nQuestion 3: Display the first 10 rows using slicing [0:10]:")
    print(df[0:10])

    print("\nQuestion 4: Display rows 20 to 30 using .iloc[20:31]:")
    print(df.iloc[20:31])

    print("\nQuestion 5: Display rows 5 to 15 for Method, URL, Status_Code using .iloc[5:16, [2, 3, 4]]:")
    print(df.iloc[5:16, [2, 3, 4]])

    print("\nQuestion 6: Display the record with index 25 using .loc[25]:")
    print(df.loc[25])

    print("\nQuestion 7: Display records from index 40 to 50 using .loc[40:50]:")
    print(df.loc[40:50])

    print("\nQuestion 8: Display all records where Browser is Chrome:")
    print(df[df['Browser'] == 'Chrome'])

    print("\nQuestion 9: Display all records where Status_Code is 404:")
    print(df[df['Status_Code'] == 404])

    print("\nQuestion 10: Display all records where Method is POST:")
    print(df[df['Method'] == 'POST'])

    print("\nQuestion 11: Display all records where Response_Time_ms is greater than 500 ms:")
    print(df[df['Response_Time_ms'] > 500])

    print("\nQuestion 12: Display URL and Response_Time_ms where Status_Code is 200:")
    print(df.loc[df['Status_Code'] == 200, ['URL', 'Response_Time_ms']])

    print("\nQuestion 13: Display records where Browser is Firefox AND Method is GET:")
    print(df[(df['Browser'] == 'Firefox') & (df['Method'] == 'GET')])

    print("\nQuestion 14: Display records where Status_Code is either 404 or 500:")
    print(df[df['Status_Code'].isin([404, 500])])

    print("\nQuestion 15: Display the last 15 records using indexing df.iloc[-15:]:")
    print(df.iloc[-15:])

    print("\nQuestion 16: Display every 5th record from dataset df.iloc[::5]:")
    print(df.iloc[::5])

    print("\nQuestion 17: Display first 20 records (IP_Address, Method, Browser):")
    print(df.iloc[:20][['IP_Address', 'Method', 'Browser']])

    print("\nQuestion 18: Display all records where URL contains 'products':")
    print(df[df['URL'].str.contains('products', case=False, na=False)])

    print("\nQuestion 19: Display rows with index numbers 5, 15, 25, 35, and 45:")
    print(df.iloc[[5, 15, 25, 35, 45]])

    sample_ip = '192.168.1.26'
    print(f"\nQuestion 20: Set IP_Address as index and display records for IP '{sample_ip}':")
    df_indexed = df.set_index('IP_Address')
    print(df_indexed.loc[sample_ip])

    print("\n" + "=" * 80)
    print(" PANDAS LAB EXERCISE COMPLETED SUCCESSFULLY! ")
    print("=" * 80)

if __name__ == "__main__":
    main()
