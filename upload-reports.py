import requests
import sys

file_name = sys.argv[1]

# TODO add fiel from args

if file_name == 'gitleaks.json':
   scan_type = 'Gitleaks Scan'
elif file_name == 'njsscan.sarif':
   scan_type = 'SARIF'
elif file_name == 'semgrep.json':
   scan_type = 'Gitleaks Scan'

url = 'https://demo.defectdojo.org/api/v2/import-scan/'
headers = {'content-type': 'application/json',
           'Authorization': 'Token 7592d4075cedb68f86f68de50182e6b7a630fcc5'}

data = {
  'active': True,
  'verified': True,
  'scan_type': scan_type,
  'minimum_severity': 'LOW',
  'engagement': 19
}

files = {
   'file' : open(file_name, 'rb')
}

r = requests.get(url, headers=headers, data=data, files=files) # set verify to False if ssl cert is self-signed
print(r)
if r.status_code == 201:
   print('ok')
else:
   print('KO')