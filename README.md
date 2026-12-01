# web-buster v1.0
A simple python tool directory and file Brute-forcer Developed for web-enumeration and HTTP status code on authorized targets
## Features
- check paths from a given wordlist against a target URL
- Highlight `200 Ok` responses clearly in terminal
- Handles request timeout without stopping the scan loop
## Requirements
Install the dependencies list in `requirements.txt`
## Usage
```bash 
git clone https://github.com/belal-the-eagle/web-buster.git
cd web-buster
pip install -r requirements.txt
chmod +x Tool.py
./Tool.py
```
## example
python3 Tool.py http://<TARGET_IP> wordlist.txt
## Screenshot
![Testing on metasploitable2](demo.png)
