from credentials_manager import get_credentials, get_service_credentials

# Test CLIENT_CREDENTIALS
client_key = "paynearby-master"
client_credentials = get_credentials(client_key)
print(f"Credentials for {client_key}: {client_credentials}")

# Test SERVICE_CREDENTIALS
service_key = "grafana_monitoring"
service_credentials = get_service_credentials(service_key)
print(f"Credentials for {service_key}: {service_credentials}")
