# credentials_manager.py

# Dictionary to store credentials for each client
CLIENT_CREDENTIALS = {
    "paynearby-master": {"username": "user1", "password": "pass1"},
    "paynearby-prod": {"username": "user2", "password": "pass2"},
    "paynearby-uat": {"username": "user3", "password": "pass3"},
    "paynearby-poc": {"username": "user4", "password": "pass4"},
    "vanan-crm-62": {"username": "user5", "password": "pass5"},
    "vanan-crm-29": {"username": "user6", "password": "pass6"},
    "nn": {"username": "user7", "password": "pass7"},
    "botree-ops": {"username": "user8", "password": "pass8"},
    "botree-secondary": {"username": "user9", "password": "pass9"},
    "finneva": {"username": "user10", "password": "pass10"},
    "lucas": {"username": "user11", "password": "pass11"},
    "5c": {"username": "user12", "password": "pass12"},
    "uwc": {"username": "user13", "password": "pass13"},
}

def get_credentials(client_key):
    """
    Retrieve credentials for a given client key.

    Args:
        client_key (str): The key of the client to retrieve credentials for.

    Returns:
        dict: A dictionary containing the username and password.
    """
    return CLIENT_CREDENTIALS.get(client_key, None)

# Additional credentials and URLs
SERVICE_CREDENTIALS = {
    "grafana_monitoring": {
        "url": "http://3.111.63.10:3100/",
        "id": "admin",
        "password": "quvaAMR7dcw6Uaw"
    },
    "portal": {
        "id": "support.msp@shellkode.com",
        "password": "H!yygy^#wfnQmu!C9L"
    },
    "eset_pnb": {
        "url": "PNB_ESET",
        "access_id": "paynearby.support@shellkode.com",
        "password": "a[z4Hp7K%+vRX%N"
    },
    "alfred_pnb": {
        "url": "https://alfred.paynearby.in/login",
        "access_id": "support@shellkode.com",
        "password": "Shellkode@123"
    },
    "nessus": {
        "url": "https://securevpn.paynearby.in:8834/",
        "access_id": "Administrator",
        "password": "Nessus@123"
    },
    "godaddy_pnb": {
        "url": "https://sso.godaddy.com/",
        "access_id": "paynearby.shellkode",
        "password": "W0rdsarewind!"
    },
    "vanan_mon": {
        "url": "http://52.43.162.131:3000/login",
        "access_id": "admin",
        "password": "7U=L5j9$!8Ny"
    },
    "superset": {
        "url": "https://superset.shellkode.com/",
        "note": "USE SHELLKODE GMAIL"
    },
    "botree_domain_site": {
        "url": "https://www.name.com/",
        "id": "softregn",
        "password": "B$n@m$c0m&2025DeC"
    },
    "finneva_jenkins": {
        "url": "https://jenkins.bemycredapp.ae/",
        "id": "Finneva-UAT",
        "password": "E+a&|f5$H-k320£w"
    },
    "finneva_bitbuckets": {
        "url": "https://bitbucket.org/bemycred/",
        "id": "gokul.a@shellkode.com"
    },
    "finneva_sonarqube": {
        "url": "http://51.112.31.123/admin",
        "id": "admin",
        "password": "77hC3>EWO9kU"
    },
    "finneva_pritunl": {
        "url": "https://51.112.67.220/",
        "id": "Admin",
        "password": "3slroCL51A76"
    },
    "finneva_new_relic": {
        "url": "https://login.newrelic.com/",
        "id": "pujan.rane@finneva.com",
        "password": "pujan@@RANE18"
    },
    "5c_network_datadog": {
        "url": "https://app.datadoghq.com/",
        "id": "hariprasath.j@shellkode.com",
        "password": "c(}5#+Oe,."
    },
    "5c_network_jenkins": {
        "url": "https://prodnew-jenkins.5cnetwork.com/login",
        "id": "Hariprasath",
        "password": "/j]K2K95bhvz"
    },
    "5c_network_crowdstrike": {
        "url": "https://falcon.us-2.crowdstrike.com/login/",
        "id": "shellkode@5cnetwork.com",
        "password": "Qm9EPUJ?qrTL$S6"
    },
    "5c_network_gmail": {
        "url": "https://accounts.google.com/servicelogin?service=mail",
        "id": "shellkode@5cnetwork.com",
        "password": "5U1m8UfsJug4sIwx"
    },
    "5c_network_github": {
        "url": "https://github.com/login",
        "note": "Use 5c Gmail and perform G Login"
    }
}

def get_service_credentials(service_key):
    """
    Retrieve credentials for a given service key.

    Args:
        service_key (str): The key of the service to retrieve credentials for.

    Returns:
        dict: A dictionary containing the credentials.
    """
    return SERVICE_CREDENTIALS.get(service_key, None)
