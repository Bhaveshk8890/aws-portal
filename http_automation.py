import requests
import json
from credentials_manager import get_service_credentials

def automate_http_login(service_key):
    """
    Automate login for a given service using HTTP requests.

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

    try:
        # Ensure the URL ends with a trailing slash for consistency
        if not url.endswith("/"):
            url += "/"

        # Example payload and headers (update based on the service's requirements)
        payload = {
            "username": username,
            "password": password
        }
        headers = {
            "Content-Type": "application/x-www-form-urlencoded"
        }

        # Send POST request to the login endpoint
        response = requests.post(url, data=payload, headers=headers, allow_redirects=True)

        # Log response for debugging
        print("Response Status Code:", response.status_code)
        print("Response Headers:", response.headers)
        print("Response Body:", response.text)

        # Check if login was successful
        if response.status_code == 200:
            try:
                response_data = response.json()
                if response_data.get("success"):
                    return f"Successfully logged in to {service_key}"
                else:
                    return f"Login failed for {service_key}: {response_data.get('message', 'Unknown error')}"
            except json.JSONDecodeError:
                return f"Login response for {service_key} could not be parsed. Status: {response.status_code}"
        elif 300 <= response.status_code < 400:
            return f"Login redirected for {service_key}. Final URL: {response.url}"
        else:
            return f"Failed to log in to {service_key}: {response.status_code} {response.reason}"

    except Exception as e:
        return f"Error during login for {service_key}: {str(e)}"
