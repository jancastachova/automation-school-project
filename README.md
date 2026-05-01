# Java Developer Job Scraper - CareerJet

This Python script extracts Java developer job listings from [CareerJet Ireland](https://www.careerjet.ie) and saves the data into a CSV file. It collects the following information:

- Job Title  
- Company  
- Location  
- Date Posted  

---

## Prerequisites

Before running the script,you have to have:

1. **Google Chrome**
2. **ChromeDriver** matching your Chrome version:
   1. Open Google Chrome and click the three dots => Help => About Google Chrome
   2. Note your Chrome version (e.g., 143.0.7499.110).  
   3. Go to [ChromeDriver Downloads](https://chromedriver.chromium.org/downloads)  
   4. Download the ChromeDriver version that matches your Chrome version
   5. Extract the `chromedriver.exe` file to a folder of your choice (e.g., `C:/chromedriver/`).  
   6. Make note of this path - you will need it to run the script
3. **Python modules**: Install required packages using pip:
   ```bash
   pip install selenium pandas
   ```

## Usage

1. Open a terminal or command prompt.
2. Navigate to the folder containing the script `webscraper.py`.
3. Run the script with the **path to ChromeDriver** as an argument:

   ```bash
   python webscraper.py "C:/path/to/chromedriver.exe"
   ```
4. Replace the path with the location where you save ChromeDriver
   
---

## Output

The script creates an output folder (if it doesn’t exist)
A CSV file named careerjet_jobs.csv will be saved in the output folder
The CSV contains all scraped job listings with the required information