import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Your AKS Public IP
BASE_URL = "http://68.210.89.46"

def get_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    return driver

# ── Test 1: Homepage Loads ───────────────────────────────────
def test_homepage_loads():
    driver = get_driver()
    driver.get(BASE_URL)
    time.sleep(8)
    assert "Hotel" in driver.title or "Smart" in driver.page_source
    print(" Test 1 PASSED: Homepage loaded successfully")
    driver.quit()

# ── Test 2: Add Room Form Works ──────────────────────────────
def test_add_room():
    driver = get_driver()
    driver.get(f"{BASE_URL}/add_room.html")
    time.sleep(10)

    driver.find_element(By.ID, "room_no").send_keys("999")
    driver.find_element(By.ID, "price").send_keys("3000")

    driver.find_element(By.XPATH, "//button[contains(text(),'Add Room')]").click()
    time.sleep(10)

    success = driver.find_element(By.ID, "success-msg")
    assert success.is_displayed()
    print("✅ Test 2 PASSED: Room added successfully")
    driver.quit()

# ── Test 3: Rooms Table Appears on Homepage ──────────────────
def test_rooms_table_visible():
    driver = get_driver()
    driver.get(BASE_URL)
    time.sleep(10)

    table = driver.find_element(By.TAG_NAME, "table")
    assert table.is_displayed()
    print("✅ Test 3 PASSED: Rooms table is visible")
    driver.quit()

# ── Test 4: Navigate to Bookings Page ───────────────────────
def test_navigate_to_bookings():
    driver = get_driver()
    driver.get(BASE_URL)
    time.sleep(10)

    driver.find_element(By.XPATH, "//a[contains(text(),'Bookings')]").click()
    time.sleep(10)

    assert "bookings" in driver.current_url or "Booking" in driver.page_source
    print("✅ Test 4 PASSED: Navigation to bookings page works")
    driver.quit()

# ── Test 5: API Responds Correctly ──────────────────────────
def test_api_response():
    driver = get_driver()
    driver.get(f"{BASE_URL.replace('80', '5000')}/api/rooms")
    time.sleep(7)

    assert "room_no" in driver.page_source or "[]" in driver.page_source
    print(" Test 5 PASSED: Backend API is responding")
    driver.quit()

# ── Manual Browse After Tests ────────────────────────────────
def open_for_manual_browse():
    driver = get_driver()
    driver.get(BASE_URL)
    print("\n Browser is open on your Hotel Booking App!")
    print("👉 You can now:")
    print("   - View Rooms")
    print("   - Check Bookings")
    print("   - Browse any page freely")
    print("\n Press ENTER in terminal when you want to close browser...")
    input()
    driver.quit()
    print("👋 Browser closed. Goodbye!")

# ── Main ─────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n Running Selenium Tests...\n")

    try:
        test_homepage_loads()
        test_add_room()
        test_rooms_table_visible()
        test_navigate_to_bookings()
        test_api_response()
        print("\n All 5 Tests Passed Successfully!\n")

    except AssertionError as e:
        print(f"\n Test Failed: {e}\n")

    finally:
        # Always open browser for manual browsing after tests
        print("─" * 40)
        open_for_manual_browse()