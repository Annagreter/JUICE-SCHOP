TARGET_URL=https://juice-shop.herokuapp.com/

zap-cli -host 0.0.0.0 --port 8000 &


sleep 10

zap-cli context new ZAP-DAST-Scan

zap-cli context import ZAP-DAST-Scan context.xml

zap-cli scan.run -u $TARGET_URL

zap-cli report -f markdown  -o report.md