import requests

def scan_website(url):
    result = {}

    try:
        response = requests.get(url, timeout=5, verify=False)

        result["url"] = url
        result["status_code"] = response.status_code

        headers = response.headers

        # Check HTTPS
        result["https"] = url.startswith("https")

        # Security headers check
        result["content_security_policy"] = "Content-Security-Policy" in headers
        result["x_frame_options"] = "X-Frame-Options" in headers
        result["x_xss_protection"] = "X-XSS-Protection" in headers

        return result

    except Exception as e:
        return {"url": url, "error": str(e)}