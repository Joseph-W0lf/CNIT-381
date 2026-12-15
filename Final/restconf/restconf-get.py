import getpass
import json
import os

import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

SWITCH = "192.168.100.21"
USER = "admin"
PASSWORD = os.environ.get("cisco123") or getpass.getpass("Switch password: ")

url = f"https://{SWITCH}/restconf/data/ietf-interfaces:interfaces"
headers = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json",
}

response = requests.get(url, auth=(USER, PASSWORD), headers=headers, verify=False)

print(response)
print(json.dumps(response.json(), indent=4))
