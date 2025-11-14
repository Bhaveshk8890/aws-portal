import subprocess
from typing import Dict, Any

def auto_login_safari(url: str, username: str, password: str) -> Dict[str, Any]:
    """Automated login using Safari and AppleScript"""
    try:
        applescript = f'''
        tell application "Safari"
            activate
            open location "{url}"
            delay 3
            tell application "System Events"
                keystroke "{username}"
                keystroke tab
                keystroke "{password}"
                keystroke return
            end tell
        end tell
        '''
        subprocess.run(['osascript', '-e', applescript], check=True)
        return {"success": True, "message": "Auto-login initiated successfully"}
    except Exception as e:
        return {"success": False, "error": f"Auto-login failed: {str(e)}"}

def auto_login_async(url: str, username: str, password: str) -> None:
    """Run auto-login in a separate thread"""
    result = auto_login_safari(url, username, password)
    print(f"Auto-login result: {result}")

AUTO_LOGIN_SERVICES = {
    "grafana": {
        "name": "Grafana Monitoring",
        "url": "http://3.111.63.10:3100/",
        "username": "admin",
        "password": "quvaAMR7dcw6Uaw",
        "icon": "📊"
    },
    "portal": {
        "name": "Portal",
        "url": "https://portal.example.com/login",
        "username": "support.msp@shellkode.com",
        "password": "H!yygy^#wfnQmu!C9L",
        "icon": "🌐"
    },
    "eset_pnb": {
        "name": "ESET - PNB",
        "url": "https://eset.paynearby.com/login",
        "username": "paynearby.support@shellkode.com",
        "password": "a[z4Hp7K%+vRX%N",
        "icon": "🛡️"
    },
    "alfred_pnb": {
        "name": "ALFRED - PNB",
        "url": "https://alfred.paynearby.in/login",
        "username": "support@shellkode.com",
        "password": "Shellkode@123",
        "icon": "🤖"
    },
    "nessus": {
        "name": "NESSUS",
        "url": "https://securevpn.paynearby.in:8834/",
        "username": "Administrator",
        "password": "Nessus@123",
        "icon": "🔒"
    },
    "godaddy_pnb": {
        "name": "GO DADDY - PNB",
        "url": "https://sso.godaddy.com/",
        "username": "paynearby.shellkode",
        "password": "W0rdsarewind!",
        "icon": "🌍"
    },
    "vanan_mon": {
        "name": "VANAN MON",
        "url": "http://52.43.162.131:3000/login",
        "username": "admin",
        "password": "7U=L5j9$!8Ny",
        "icon": "📈"
    },
    "botree_domain": {
        "name": "BOTREE DOMAIN",
        "url": "https://www.name.com/",
        "username": "softregn",
        "password": "B$n@m$c0m&2025DeC",
        "icon": "🌐"
    },
    "finneva_jenkins": {
        "name": "FINNEVA JENKINS",
        "url": "https://jenkins.bemycredapp.ae/",
        "username": "Finneva-UAT",
        "password": "E+a&|f5$H-k320£w",
        "icon": "🔧"
    },
    "finneva_bitbucket": {
        "name": "FINNEVA BITBUCKET",
        "url": "https://bitbucket.org/bemycred/",
        "username": "gokul.a@shellkode.com",
        "password": "USE_ACCOUNT_PASSWORD",
        "icon": "📦"
    },
    "finneva_sonar": {
        "name": "FINNEVA SONARQUBE",
        "url": "http://51.112.31.123/admin",
        "username": "admin",
        "password": "77hC3>EWO9kU",
        "icon": "🔍"
    },
    "finneva_newrelic": {
        "name": "FINNEVA NEW RELIC",
        "url": "https://login.newrelic.com/",
        "username": "pujan.rane@finneva.com",
        "password": "pujan@@RANE18",
        "icon": "📊"
    },
    "5c_datadog": {
        "name": "5C DATADOG",
        "url": "https://app.datadoghq.com/",
        "username": "hariprasath.j@shellkode.com",
        "password": "c(}5#+Oe,.",
        "icon": "🐕"
    },
    "5c_jenkins": {
        "name": "5C JENKINS",
        "url": "https://prodnew-jenkins.5cnetwork.com/login",
        "username": "Hariprasath",
        "password": "/j]K2K95bhvz",
        "icon": "🔧"
    },
    "5c_crowdstrike": {
        "name": "5C CROWDSTRIKE",
        "url": "https://falcon.us-2.crowdstrike.com/login/",
        "username": "shellkode@5cnetwork.com",
        "password": "Qm9EPUJ?qrTL$S6",
        "icon": "🦅"
    }
}
