from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By 
import pandas as pd
import time
import os

chrome_options = Options()
chrome_options.add_argument("--headless")

service = Service("C:/chromedriver/chromedriver.exe")
driver = webdriver.Chrome(service=service, options=chrome_options)

jobs = []

print("Program started \n")

for page_num in range(1, 4):  # pages 1 to 3
    print(f"Scraping page {page_num}...")
    driver.get(f"https://www.careerjet.ie/jobs?s=java+developer&l=Ireland&p={page_num}")
    time.sleep(5)
    
    job_elements = driver.find_elements(By.CSS_SELECTOR, "ul.jobs > li")
    page_count = 0

    for job in job_elements:
        classes = job.get_attribute("class")
        if "cjgad-outer" in classes:
            continue

        try:
            title = job.find_element(By.CSS_SELECTOR, "h2").text
        except:
            title = "N/A"

        try:
            company = job.find_element(By.CSS_SELECTOR, "p.company").text
        except:
            company = "N/A"
        
        try:
            location = job.find_element(By.CSS_SELECTOR, "ul.location li").text
        except:
            location = "N/A"

        try:
            date_posted = job.find_element(By.CSS_SELECTOR, "footer li span").text
        except:
            date_posted = "N/A"

        page_count += 1
        
        # extract title, company, location, date
        jobs.append({
            "Title": title,
            "Company": company,
            "Location": location,
            "Date Posted": date_posted
        })
    print(f"Collected {page_count} jobs from page {page_num}\n")
    print()

# save once after all pages
df = pd.DataFrame(jobs)

#create a folder for output (csv file)
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "careerjet_jobs.csv")
df.to_csv(output_path, index=True)

driver.quit()

print(f"Total jobs collected: {len(jobs)}")
print(f"Data saved to {output_path}")
print("Program finished")

