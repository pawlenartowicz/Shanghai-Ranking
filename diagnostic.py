from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def diagnose_arwu_page():
    """Analyze the ARWU page structure to identify correct selectors"""
    
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(options=options)
    
    try:
        print("Loading ARWU 2025 page...")
        driver.get("https://www.shanghairanking.com/rankings/arwu/2025")
        time.sleep(5)
        
        print("\n=== PAGE TITLE ===")
        print(driver.title)
        
        print("\n=== TABLE HEADERS ===")
        headers = driver.find_elements(By.XPATH, "//th")
        for i, header in enumerate(headers):
            print(f"Header {i}: {header.text.strip()}")
        
        print("\n=== INPUT ELEMENTS ===")
        inputs = driver.find_elements(By.TAG_NAME, "input")
        for i, inp in enumerate(inputs):
            print(f"Input {i}: class='{inp.get_attribute('class')}', value='{inp.get_attribute('value')}', placeholder='{inp.get_attribute('placeholder')}'")
        
        print("\n=== DROPDOWN/SELECT ELEMENTS ===")
        dropdowns = driver.find_elements(By.XPATH, "//div[contains(@class, 'rank-select')] | //select | //div[contains(@class, 'select')]")
        for i, dropdown in enumerate(dropdowns):
            print(f"Dropdown {i}: class='{dropdown.get_attribute('class')}', text='{dropdown.text.strip()[:50]}'")
        
        print("\n=== FIRST TABLE ROW DATA ===")
        first_row = driver.find_element(By.XPATH, "//tbody/tr[1]")
        cells = first_row.find_elements(By.TAG_NAME, "td")
        for i, cell in enumerate(cells):
            print(f"Cell {i}: {cell.text.strip()}")
        
        print("\n=== ANALYZING LAST COLUMN HEADER (likely metric dropdown) ===")
        last_header = driver.find_element(By.XPATH, "//th[last()]")
        print(f"Last header HTML: {last_header.get_attribute('innerHTML')[:200]}...")
        
        # Look for dropdowns in last header
        header_inputs = last_header.find_elements(By.TAG_NAME, "input")
        for inp in header_inputs:
            print(f"Header input: value='{inp.get_attribute('value')}', class='{inp.get_attribute('class')}'")
        
        # Try clicking the last header input if it exists
        if header_inputs:
            print("\n=== CLICKING DROPDOWN ===")
            header_inputs[0].click()
            time.sleep(2)
            
            # Look for opened dropdown options
            options_list = driver.find_elements(By.XPATH, "//li | //option")
            print("Available options after click:")
            for opt in options_list:
                text = opt.text.strip()
                if text and len(text) < 20:  # Filter out long text
                    print(f"  - {text}")
        
        # Save screenshot
        driver.save_screenshot("arwu_page_structure.png")
        print("\nScreenshot saved as 'arwu_page_structure.png'")
        
    except Exception as e:
        print(f"Error during diagnosis: {e}")
    
    finally:
        driver.quit()

if __name__ == "__main__":
    diagnose_arwu_page()