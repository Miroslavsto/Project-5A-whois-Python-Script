# whois_script.py
# Simple WHOIS to JSON script for class project
# pip install whois

import whois
import json
from datetime import datetime

# ask user for a domain
domain = input("Enter a domain name (ex: example.com): ")

try:
    # run whois lookup
    w = whois.whois(domain)

    # turn into dictionary and make sure it's JSON safe
    result = {}
    for key, value in w.items():
        # convert dates to string if needed
        if isinstance(value, (list, tuple)):
            value = [str(v) for v in value]
        elif isinstance(value, (datetime)):
            value = value.isoformat()
        elif value is None:
            value = ""
        else:
            value = str(value)
        result[key] = value

    # add some metadata
    result["_queried_domain"] = domain
    result["_queried_at"] = datetime.utcnow().isoformat() + "Z"

    # print JSON
    print(json.dumps(result, indent=4))

except Exception as e:
    print("Error running whois:", e)
