from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from credentials_manager import get_service_credentials

def automate_login(service_key):
    """
    Automate login for a given service using Selenium.

    Args:
        service_key (str): The key of the service to log in to.

    Returns:
        str: Success message or error message.
    """
    # Fetch credentials for the service
    credentials = get_service_credentials(service_key)
    if not credentials:
        return f"Credentials not found for service: {service_key}"

    url = credentials.get("url")
    username = credentials.get("id")
    password = credentials.get("password")

    if not url or not username or not password:
        return f"Incomplete credentials for service: {service_key}"

    # Set up Selenium WebDriver (using Chrome in this example)
    driver = webdriver.Chrome()

    try:
        # Open the login page
        driver.get(url)

        # Example: Locate username and password fields and log in
        # Note: Update the selectors based on the actual login page structure
        username_field = driver.find_element(By.NAME, "username")
        password_field = driver.find_element(By.NAME, "password")

        username_field.send_keys(username)
        password_field.send_keys(password)
        password_field.send_keys(Keys.RETURN)

        # Wait for a few seconds to ensure login completes
        time.sleep(5)

        return f"Successfully logged in to {service_key}"

    except Exception as e:
        return f"Error during login for {service_key}: {str(e)}"

    finally:
        # Pause to keep the browser open for debugging
        print("Browser will remain open for debugging. Close it manually when done.")
        input("Press Enter to close the browser...")
        driver.quit()
