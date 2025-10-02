# url_shortener.py
import pyshorteners

def shorten_url(url):
    s = pyshorteners.Shortener()
    return s.tinyurl.short(url)

url = input("Enter a URL to shorten: ")
print("Shortened URL:", shorten_url(url))
