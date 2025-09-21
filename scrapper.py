from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains
import pandas as pd
import time
import logging
from tqdm import tqdm

class ARWUScraper:
    def __init__(self, headless=True):
        self.setup_driver(headless)
        self.base_url = "https://www.shanghairanking.com/rankings/arwu"
        self.metrics = ['Alumni', 'Award', 'HiCi', 'N&S', 'PUB', 'PCP']
        self.years = [2025]
        
        # Setup simple logging
        logging.basicConfig(level=logging.WARNING)
        self.logger = logging.getLogger(__name__)
        
    def setup_driver(self, headless):
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument('--headless')
        
        # Better stability options
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--disable-extensions')
        options.add_argument('--disable-web-security')
        options.add_argument('--disable-features=VizDisplayCompositor')
        options.add_argument('--window-size=1920,1080')
        options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
        
        # Prevent crashes
        options.add_experimental_option('useAutomationExtension', False)
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        
        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, 15)
    
    def go_to_page(self, year):
        """Navigate to year page"""
        url = f"{self.base_url}/{year}"
        self.driver.get(url)
        time.sleep(2)
        
    def select_metric(self, metric):
        """Select metric from dropdown - CRASH FIXED"""
        try:
            # Wait for page to be stable first
            time.sleep(3)
            
            # Check if browser is still alive
            try:
                self.driver.current_url
            except:
                print("Browser crashed, restarting...")
                self.setup_driver(False)
                return False
            
            # Find dropdown with multiple approaches
            dropdown = None
            selectors = [
                "//th[last()]//input",
                "//input[contains(@class, 'ant-select')]",
                "//div[contains(@class, 'rank-select')]//input"
            ]
            
            for selector in selectors:
                try:
                    dropdown = self.driver.find_element(By.XPATH, selector)
                    break
                except:
                    continue
            
            if not dropdown:
                print(f"Can't find dropdown for {metric}")
                return metric == 'Alumni'  # Alumni is default, so it's OK
            
            # Scroll to dropdown first
            self.driver.execute_script("arguments[0].scrollIntoView(true);", dropdown)
            time.sleep(1)
            
            # Click carefully
            try:
                dropdown.click()
            except:
                # Try JavaScript click if regular click fails
                self.driver.execute_script("arguments[0].click();", dropdown)
            
            time.sleep(2)
            
            # If this is Alumni (default), we're done
            if metric == 'Alumni':
                return True
            
            # Find and click the metric option
            option_selectors = [
                f"//div[text()='{metric}']",
                f"//li[text()='{metric}']",
                f"//span[text()='{metric}']"
            ]
            
            for selector in option_selectors:
                try:
                    option = self.wait.until(EC.element_to_be_clickable((By.XPATH, selector)))
                    option.click()
                    time.sleep(3)  # Wait for page to update
                    return True
                except:
                    continue
            
            print(f"Couldn't find option for {metric}")
            return False
            
        except Exception as e:
            print(f"Error selecting {metric}: {str(e)[:100]}")
            return False
    
    def get_data_from_page(self):
        """Get university data from current page"""
        try:
            table = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "rk-table")))
            rows = table.find_elements(By.XPATH, ".//tbody/tr")
            
            data = []
            for row in rows:
                cells = row.find_elements(By.TAG_NAME, "td")
                if len(cells) >= 6:
                    data.append({
                        'rank': cells[0].text.strip(),
                        'university': cells[1].text.strip(),
                        'country': self.get_country(cells[2]),
                        'national_rank': cells[3].text.strip(),
                        'total_score': cells[4].text.strip(),
                        'metric_score': cells[5].text.strip()
                    })
            return data
        except:
            return []
    
    def get_country(self, cell):
        """Extract country from flag"""
        try:
            flag = cell.find_element(By.CLASS_NAME, "region-img")
            style = flag.get_attribute("style")
            import re
            match = re.search(r'/([a-z]{2})\.png', style)
            return match.group(1).upper() if match else ""
        except:
            return ""
    
    def get_total_pages(self):
        """Get number of pages"""
        try:
            items = self.driver.find_elements(By.CLASS_NAME, "ant-pagination-item")
            numbers = [int(item.text) for item in items if item.text.isdigit()]
            return max(numbers) if numbers else 1
        except:
            return 1
    
    def go_to_page_number(self, page_num):
        """Go to specific page number"""
        if page_num == 1:
            return
        try:
            link = self.driver.find_element(By.XPATH, f"//li[@title='{page_num}']//a")
            link.click()
            time.sleep(2)
        except:
            pass
    
    def scrape_metric(self, year, metric):
        """Scrape all pages for one metric - CRASH RESISTANT"""
        print(f"Scraping {metric}...")
        
        # Check browser health
        try:
            self.driver.current_url
        except:
            print("Browser died, restarting...")
            self.setup_driver(False)
        
        self.go_to_page(year)
        
        if not self.select_metric(metric):
            print(f"Failed to select {metric} - skipping")
            return []
        
        # Double check we're on the right page
        time.sleep(2)
        
        total_pages = self.get_total_pages()
        print(f"Found {total_pages} pages for {metric}")
        
        all_data = []
        
        # Progress bar for pages
        for page in tqdm(range(1, total_pages + 1), desc=f"{metric} pages", leave=False):
            try:
                if page > 1:
                    self.go_to_page_number(page)
                
                page_data = self.get_data_from_page()
                
                for item in page_data:
                    item['year'] = year
                    item['metric'] = metric
                
                all_data.extend(page_data)
                time.sleep(1)
                
            except Exception as e:
                print(f"Error on page {page}: {str(e)[:50]}")
                continue
        
        print(f"✓ Got {len(all_data)} universities for {metric}")
        return all_data
    
    def scrape_all(self):
        """Scrape everything"""
        print("Starting scraper...")
        print(f"Will scrape {len(self.metrics)} metrics: {self.metrics}")
        
        all_data = []
        
        # Progress bar for metrics
        for metric in tqdm(self.metrics, desc="Metrics"):
            for year in self.years:
                data = self.scrape_metric(year, metric)
                all_data.extend(data)
        
        return pd.DataFrame(all_data)
    
    def save_data(self, df, filename="arwu_data"):
        """Save to CSV and Excel"""
        if df.empty:
            print("No data to save")
            return
        
        print("Saving data...")
        
        # Save CSV
        df.to_csv(f"{filename}.csv", index=False)
        
        # Save Excel
        df.to_excel(f"{filename}.xlsx", index=False)
        
        print(f"Saved {len(df)} records")
        print(f"Universities: {df['university'].nunique()}")
        print(f"Metrics: {df['metric'].unique().tolist()}")
    
    def close(self):
        try:
            self.driver.quit()
        except:
            pass  # Browser might already be dead

def main():
    scraper = ARWUScraper(headless=False)
    
    try:
        df = scraper.scrape_all()
        scraper.save_data(df)
        print("Done!")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        scraper.close()

if __name__ == "__main__":
    main()