import requests
import time
import urllib.parse

class WebsiteChecker:
    def __init__(self, url):
        self.url = url
        self.status_code = None

    def check_status(self):
        try:
            response = requests.get(self.url)
            self.status_code = response.status_code
        except requests.exceptions.RequestException as e:
            print(f"Error: {e}")

    def is_up(self):
        if self.status_code == 200:
            return True
        else:
            return False

    def get_status_code(self):
        return self.status_code

def main():
    urls = ["http://www.google.com", "http://www.example.com", "http://www.python.org"]
    for url in urls:
        checker = WebsiteChecker(url)
        checker.check_status()
        print(f"URL: {url}, Status Code: {checker.get_status_code()}, Is Up: {checker.is_up()}")

def check_all_websites():
    urls = ["http://www.google.com", "http://www.example.com", "http://www.python.org"]
    for url in urls:
        checker = WebsiteChecker(url)
        checker.check_status()
        if checker.is_up():
            print(f"URL: {url}, Status Code: {checker.get_status_code()}, Is Up: {checker.is_up()}")
        else:
            print(f"URL: {url}, Status Code: {checker.get_status_code()}, Is Up: {checker.is_up()}")
            time.sleep(10)
            checker.check_status()
            if checker.is_up():
                print(f"URL: {url}, Status Code: {checker.get_status_code()}, Is Up: {checker.is_up()}")
            else:
                print(f"URL: {url}, Status Code: {checker.get_status_code()}, Is Up: {checker.is_up()}")

main()
check_all_websites()