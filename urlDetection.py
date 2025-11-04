import requests
import os
import re
import difflib
from urllib.parse import urlparse, urlunparse
from dotenv import load_dotenv

load_dotenv()

class URLDetector:
    def __init__(self):
        self.__apiKey = os.getenv("apiKey")  
        if not self.__apiKey:
            print("Warning: API key not found.")

        self.brands = [
            "google", "facebook", "paypal", "netflix", "instagram",
            "youtube", "apple", "microsoft", "microsoftonline", "ebay",
            "amazon", "outlook", "yahoo", "adobe", "steam",
            "naver", "linkedin", "whatsapp", "fedex"
        ]
        self.safeDomains = [
            "google.com", "facebook.com", "paypal.com", "netflix.com", "instagram.com",
            "youtube.com", "apple.com", "microsoft.com", "microsoftonline.com", "ebay.com",
            "amazon.com", "outlook.com", "yahoo.com", "adobe.com", "steam.com",
            "naver.com", "linkedin.com", "whatsapp.com", "fedex.com"
        ]

        self.was_normalized = False
    
    def normalize_url(self, url):
            if not url:
                return None

            url = url.strip()
            self.was_normalized = False  

            domain_regex = r'[A-Za-z0-9-]+\.[A-Za-z]{2,}'
            ip_regex = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'

            if not (re.search(domain_regex, url) or re.search(ip_regex, url)):
                return None

            parsed = urlparse(url)
            scheme = parsed.scheme

            if not scheme:
                self.was_normalized = True  
            return url

    def apiCheck(self, url):
        url = self.normalize_url(url)
        if not url:
            return "Error"
        
        if not self.__apiKey:
            return "Error: API key missing"
        
        endpoint = f'https://safebrowsing.googleapis.com/v4/threatMatches:find?key={self.__apiKey}'
        payload = {
            "client": {"clientId": "PhishCatcher", "clientVersion": "1.0"},
            "threatInfo": {
                "threatTypes": [
                    "MALWARE", "SOCIAL_ENGINEERING", 
                    "UNWANTED_SOFTWARE", "POTENTIALLY_HARMFUL_APPLICATION"
                ],
                "platformTypes": ["ANY_PLATFORM"],
                "threatEntryTypes": ["URL"],
                "threatEntries": [{"url": url}]
            }
        }

        try:
            response = requests.post(endpoint, json=payload, timeout=10)
            if response.status_code == 200:
                data = response.json()
                result = "Unsafe" if data.get("matches") else "Safe"
                return result
            else:
                error_msg = f"Error: API returned {response.status_code}"
                print(f"  {error_msg}")
                return error_msg
        except requests.RequestException as e:
            error_msg = "Error"
            print(f"  {error_msg}")
            return error_msg

    def suspiciousKeywords(self, url):
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.lower()
            full_url = url.lower()

            keywords = [
                "login", "verify", "verification", "secure", "account", "update", "payment", 
                "password", "bank", "confirm", "security", "signin", "alert", "alerts",
                "check", "auth", "portal"
            ]

            keyword_found = any(word in full_url for word in keywords)
            is_safe = any(safe_domain in domain for safe_domain in self.safeDomains)
            if keyword_found and not is_safe:
                return True
            return False
        except Exception:
            return False

    def insecureConnection(self, url):
        if not url.startswith("https://"):
            return True
        return False

    def suspiciousChar(self, url):
        try:
            parsed = urlparse(url)
            target = (parsed.netloc + parsed.path).lower()

            chars = re.findall(r'%[0-9A-Fa-f]{2}', target)
            if len(chars) >= 3:
                return True  
            if target.count('@') > 1:
                return True  
            
            if re.search(r'[$*^{}|]', target):
                return True  
            return False  
        except Exception:
            return False

    def suspiciousIP(self, url):
        match = re.search(r"https?://(\d{1,3}(?:\.\d{1,3}){3})", url)
        if match:
            ip = match.group(1)
            if ip.startswith(("10.", "172.16.", "192.168.", "127.")):
                return False
            return True
        return False

    def suspiciousBrand(self, url):
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.lower()
            path = parsed.path.lower()
            for brand in self.brands:
                if re.search(rf"\b{brand}\b", domain) or re.search(rf"\b{brand}\b", path):
                    if not any(safe_domain in domain for safe_domain in self.safeDomains):
                        return True
            return False
        except Exception:
            return False

    def typoSquatting(self, url):
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.lower().replace("www.", '')
            brandName = domain.split(".")[0]

            for brand in self.brands:
                similarity = difflib.SequenceMatcher(None, brand, brandName).ratio()
                if similarity >= 0.75 and domain not in self.safeDomains:
                    return True
            return False
        except Exception:
            return False
        
    def suspiciousTLD(self, url):
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.lower()
            tld = domain.split('.')[-1] if '.' in domain else ''

            riskyTLDs = ['xyz', 'top', 'vip', 'buzz', 'shop', 'tk', 'ml', 'ga', 'cf', 'gq']

            if tld in riskyTLDs:
                return True  
            return False     
        except Exception:
            return False

        
    def heuristicCheck(self, url, api_result):  
        url = self.normalize_url(url)
        score = 0
        triggers = []

        if self.insecureConnection(url):
            score += 1  
            triggers.append("Website uses an insecure connection (no https).")
        if self.suspiciousChar(url):
            score +=1
            triggers.append("Suspicious characters detected.")
        if self.suspiciousKeywords(url):
            score +=1
            triggers.append("Suspicious keywords detected.")
        if self.suspiciousTLD(url):
            score +=2
            triggers.append("Suspicious Top-Level Domain(TLD) detected.")
        if self.suspiciousKeywords(url) and self.insecureConnection(url):
            score += 3
            triggers.append("Suspicious keywords found in a website with insecure connection.")
        if self.suspiciousKeywords(url) and self.suspiciousTLD(url):
            score += 3
            triggers.append("Suspicious keywords found in website with a suspicious TLD.")
        if self.suspiciousIP(url):
            score += 3
            triggers.append("Raw URL (IP Address) used.")
        if self.suspiciousBrand(url):
            score +=3
            triggers.append("Possible brand impersonation.")
        if self.typoSquatting(url):
            score +=3
            triggers.append("Possible typosquatting detected.")
        
        
        if api_result == "Unsafe":
            score +=5
            triggers.append("A known threat is detected by the Google Safe Browsing database.")
        
        if score > 1:
            result = "Unsafe", triggers, score
        else:
            result = "Safe", triggers, score
        return result

    def finalVerdict(self, api_result, trigger_result):
        status, triggers, score = trigger_result
        if api_result == "Unsafe" or score > 1:
            verdict = "phishing"
        else:
            verdict = "safe"
       
        if score <= 2:
            risk = "Low"
        elif score <= 4:
            risk = "Medium"
        else:
            risk = "High"

        return {"verdict": verdict, "score":score, "risk": risk, "triggers": triggers}
    
