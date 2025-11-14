from flask import Flask, request, jsonify
from flask_cors import CORS
import boto3
import json
import requests
import threading
from urllib.parse import quote_plus
from credentials_manager import get_service_credentials
from http_automation import automate_http_login
from aws_credentials_store import save_base_credentials, load_base_credentials, assume_role_for_client
from session_manager import log_session, get_session_history, get_recent_accounts, toggle_favorite, get_favorites, calculate_expiry
from auto_login_integration import auto_login_async, AUTO_LOGIN_SERVICES

app = Flask(__name__)
CORS(app)

# In-memory store for the last logged-in client.
# For a multi-user or production app, this should be a proper session management system.
current_session = {
    "client_key": None
}

# ✅ All client accounts
CLIENT_ACCOUNTS = {
    'paynearby-master': {'name': 'PayNearby Master', 'account_id': '030412357151', 'role_name': 'shellkode-power', 'region': 'ap-south-1'},
    'paynearby-prod': {'name': 'PayNearby Prod', 'account_id': '816678308720', 'role_name': 'shellkode-power', 'region': 'ap-south-1'},
    'paynearby-uat': {'name': 'PayNearby UAT', 'account_id': '705454746869', 'role_name': 'shellkode-power', 'region': 'ap-south-1'},
    'paynearby-poc': {'name': 'PayNearby POC', 'account_id': '906267046346', 'role_name': 'shellkode-power', 'region': 'ap-south-1'},
    'vanan-crm-62': {'name': 'Vanan CRM-62', 'account_id': '628668872251', 'role_name': 'ShellKode-power-team', 'region': 'ap-south-1'},
    'vanan-crm-29': {'name': 'Vanan CRM-29', 'account_id': '294433585290', 'role_name': 'shellkode-power', 'region': 'ap-south-1'},
    'nn': {'name': 'Narayana Nethralaya', 'account_id': '885020727075', 'role_name': 'shellkode-power', 'region': 'ap-south-1'},
    'botree-ops': {'name': 'Botree Operations', 'account_id': '181833654912', 'role_name': 'operations-shellkode', 'region': 'ap-south-1'},
    'botree-secondary': {'name': 'Botree Secondary', 'account_id': '396913726602', 'role_name': 'Shelkode', 'region': 'ap-south-1'},
    'finneva': {'name': 'Finneva', 'account_id': '308756928929', 'role_name': 'shellkode-power', 'region': 'ap-south-1'},
    'lucas': {'name': 'Lucas TVS', 'account_id': '360634778320', 'role_name': 'Lucas_Indian', 'region': 'ap-south-1'},
    '5c': {'name': '5C Network', 'account_id': '256388944172', 'role_name': 'shellkode-power', 'region': 'ap-south-1'},
    'uwc': {'name': 'UWC Client', 'account_id': '571429118589', 'role_name': 'Shellkode-team', 'region': 'us-east-1'}
}

@app.route("/api/save-base-credentials", methods=["POST"])
def save_base_creds():
    """Save base AWS credentials for automatic role assumption"""
    try:
        data = request.json
        save_base_credentials(
            data["access_key_id"],
            data["secret_access_key"],
            data.get("session_token")
        )
        return jsonify({"success": True, "message": "Base credentials saved successfully"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/check-base-credentials", methods=["GET"])
def check_base_creds():
    """Check if base credentials are saved"""
    creds = load_base_credentials()
    return jsonify({"success": True, "has_credentials": creds is not None})


@app.route("/api/generate-console-url", methods=["POST"])
def generate_console_url():
    try:
        data = request.json
        client_key = data["client_key"]
        
        # Try to use stored base credentials first
        if data.get("use_stored_creds", False):
            account = CLIENT_ACCOUNTS[client_key]
            creds = assume_role_for_client(client_key, account['account_id'], account['role_name'])
            if not creds:
                return jsonify({"success": False, "error": "Failed to assume role. Please save base credentials first."}), 400
            base_key = creds['accessKeyId']
            base_secret = creds['secretAccessKey']
            base_token = creds['sessionToken']
        else:
            # Use provided credentials
            base_key = data["access_key_id"]
            base_secret = data["secret_access_key"]
            base_token = data["session_token"]

        # Remove session tracking - let AWS handle multi-account switching
        logout_needed = False

        print("\n🔹 Assuming Role into AWS Account")
        print(f"➡️ {client_key}")
        print(f"🧾 Role ARN: arn:aws:iam::{CLIENT_ACCOUNTS[client_key]['account_id']}:role/{CLIENT_ACCOUNTS[client_key]['role_name']}")
        print(f"🔑 Access Key Prefix: {base_key[:8]}")
        print(f"🔐 Secret Key Prefix: {base_secret[:8]}")
        print(f"🔒 Session Token Length: {len(base_token)} characters")

        account = CLIENT_ACCOUNTS[client_key]
        role_arn = f"arn:aws:iam::{account['account_id']}:role/{account['role_name']}"

        sts = boto3.client(
            "sts",
            aws_access_key_id=base_key,
            aws_secret_access_key=base_secret,
            aws_session_token=base_token,
        )

        assumed_role = sts.assume_role(
            RoleArn=role_arn,
            RoleSessionName=f"{client_key}",
        )

        creds = assumed_role["Credentials"]

        session_json = json.dumps({
            "sessionId": creds["AccessKeyId"],
            "sessionKey": creds["SecretAccessKey"],
            "sessionToken": creds["SessionToken"],
        }, separators=(",", ":"))

        federation_url = "https://signin.aws.amazon.com/federation"
        signin_token = requests.get(
            federation_url,
            params={"Action": "getSigninToken", "Session": session_json}
        ).json()["SigninToken"]

        destination = f"https://console.aws.amazon.com/console/home?region={account['region']}"

        console_url = (
            f"{federation_url}?Action=login"
            f"&Issuer=ShellKodePortal"
            f"&SigninToken={signin_token}"
            f"&Destination={quote_plus(destination)}"
        )

        # Log session
        log_session(client_key, account['name'], "login")
        
        # Calculate expiry time
        expiry_seconds = calculate_expiry(creds["Expiration"])
        
        return jsonify({
            "success": True,
            "console_url": console_url,
            "expiry_seconds": expiry_seconds
        })

    except Exception as e:
        print("❌ ERROR:", str(e))
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/grafana-url", methods=["GET"])
def get_grafana_url():
    try:
        grafana_credentials = get_service_credentials("grafana_monitoring")
        if not grafana_credentials:
            return jsonify({"success": False, "error": "Grafana credentials not found."}), 404

        return jsonify({
            "success": True,
            "url": grafana_credentials["url"],
            "id": grafana_credentials["id"],
            "password": grafana_credentials["password"]
        })
    except Exception as e:
        print("❌ ERROR:", str(e))
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/all-credentials", methods=["GET"])
def get_all_credentials():
    try:
        from credentials_manager import CLIENT_CREDENTIALS, SERVICE_CREDENTIALS

        return jsonify({
            "success": True,
            "client_credentials": CLIENT_CREDENTIALS,
            "service_credentials": SERVICE_CREDENTIALS
        })
    except Exception as e:
        print("❌ ERROR:", str(e))
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/automate-login", methods=["POST"])
def automate_service_login():
    try:
        data = request.json
        service_key = data.get("service_key")

        if not service_key:
            return jsonify({"success": False, "error": "Service key is required."}), 400

        result = automate_http_login(service_key)
        return jsonify({"success": True, "message": result})

    except Exception as e:
        print("❌ ERROR:", str(e))
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/logout", methods=["POST"])
def logout():
    try:
        current_session["client_key"] = None
        logout_url = "https://signin.aws.amazon.com/federation?Action=logout&Issuer=ShellKodePortal"
        return jsonify({"success": True, "message": "Logged out successfully.", "logout_url": logout_url})
    except Exception as e:
        print("❌ ERROR during logout:", str(e))
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/session-history", methods=["GET"])
def session_history():
    """Get session history"""
    try:
        limit = request.args.get('limit', 20, type=int)
        history = get_session_history(limit)
        return jsonify({"success": True, "history": history})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/recent-accounts", methods=["GET"])
def recent_accounts():
    """Get recently accessed accounts"""
    try:
        recent = get_recent_accounts(5)
        return jsonify({"success": True, "recent": recent})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/favorites", methods=["GET"])
def get_favorites_list():
    """Get favorite accounts"""
    try:
        favorites = get_favorites()
        return jsonify({"success": True, "favorites": favorites})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/favorites/toggle", methods=["POST"])
def toggle_favorite_account():
    """Toggle favorite status"""
    try:
        data = request.json
        client_key = data.get("client_key")
        favorites = toggle_favorite(client_key)
        return jsonify({"success": True, "favorites": favorites})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/service-url", methods=["POST"])
def generate_service_url():
    """Generate direct service URL"""
    try:
        data = request.json
        client_key = data["client_key"]
        service = data["service"]
        region = data.get("region", CLIENT_ACCOUNTS[client_key]['region'])
        
        service_urls = {
            "ec2": f"https://console.aws.amazon.com/ec2/home?region={region}",
            "s3": "https://s3.console.aws.amazon.com/s3/home",
            "rds": f"https://console.aws.amazon.com/rds/home?region={region}",
            "lambda": f"https://console.aws.amazon.com/lambda/home?region={region}",
            "cloudwatch": f"https://console.aws.amazon.com/cloudwatch/home?region={region}",
            "iam": "https://console.aws.amazon.com/iam/home",
            "vpc": f"https://console.aws.amazon.com/vpc/home?region={region}",
            "cloudformation": f"https://console.aws.amazon.com/cloudformation/home?region={region}",
            "billing": "https://console.aws.amazon.com/billing/home"
        }
        
        return jsonify({"success": True, "url": service_urls.get(service, "")})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/auto-login-services", methods=["GET"])
def get_auto_login_services():
    """Get available auto-login services"""
    try:
        return jsonify({"success": True, "services": AUTO_LOGIN_SERVICES})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/auto-login", methods=["POST"])
def trigger_auto_login():
    """Trigger auto-login for a specific service"""
    try:
        data = request.json
        service_key = data.get("service_key")
        
        if not service_key or service_key not in AUTO_LOGIN_SERVICES:
            return jsonify({"success": False, "error": "Invalid service key"}), 400
        
        service = AUTO_LOGIN_SERVICES[service_key]
        
        thread = threading.Thread(
            target=auto_login_async,
            args=(service["url"], service["username"], service["password"])
        )
        thread.start()
        
        return jsonify({
            "success": True, 
            "message": f"Auto-login started for {service['name']}"
        })
    except Exception as e:
        print("❌ Auto-login ERROR:", str(e))
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/health")
def health():
    return jsonify({"status": "running"})


if __name__ == "__main__":
    print("🚀 Backend running → http://localhost:5004")
    app.run(host="0.0.0.0", port=5004, debug=True)
