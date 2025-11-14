# aws_credentials_store.py
import boto3
import os
from pathlib import Path

# Store base credentials (your main AWS account)
BASE_CREDENTIALS_FILE = Path.home() / '.aws' / 'portal_base_creds'

def save_base_credentials(access_key, secret_key, session_token=None):
    """Save base AWS credentials securely"""
    BASE_CREDENTIALS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(BASE_CREDENTIALS_FILE, 'w') as f:
        f.write(f"AWS_ACCESS_KEY_ID={access_key}\n")
        f.write(f"AWS_SECRET_ACCESS_KEY={secret_key}\n")
        if session_token:
            f.write(f"AWS_SESSION_TOKEN={session_token}\n")
    os.chmod(BASE_CREDENTIALS_FILE, 0o600)  # Secure permissions

def load_base_credentials():
    """Load base AWS credentials"""
    if not BASE_CREDENTIALS_FILE.exists():
        return None
    
    creds = {}
    with open(BASE_CREDENTIALS_FILE, 'r') as f:
        for line in f:
            if '=' in line:
                key, value = line.strip().split('=', 1)
                if key == 'AWS_ACCESS_KEY_ID':
                    creds['access_key_id'] = value
                elif key == 'AWS_SECRET_ACCESS_KEY':
                    creds['secret_access_key'] = value
                elif key == 'AWS_SESSION_TOKEN':
                    creds['session_token'] = value
    return creds if creds else None

def assume_role_for_client(client_key, account_id, role_name):
    """Assume role into client account using base credentials"""
    base_creds = load_base_credentials()
    if not base_creds:
        return None
    
    sts = boto3.client(
        'sts',
        aws_access_key_id=base_creds['access_key_id'],
        aws_secret_access_key=base_creds['secret_access_key'],
        aws_session_token=base_creds.get('session_token')
    )
    
    role_arn = f"arn:aws:iam::{account_id}:role/{role_name}"
    
    try:
        response = sts.assume_role(
            RoleArn=role_arn,
            RoleSessionName=f"{client_key}-session"
        )
        
        return {
            'accessKeyId': response['Credentials']['AccessKeyId'],
            'secretAccessKey': response['Credentials']['SecretAccessKey'],
            'sessionToken': response['Credentials']['SessionToken']
        }
    except Exception as e:
        print(f"Error assuming role: {e}")
        return None
