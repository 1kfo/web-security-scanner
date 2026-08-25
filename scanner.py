import requests


def check_security_headers(url):
    try:
        response = requests.get(url, timeout=10)

        headers = response.headers

        security_headers = {
            "Content-Security-Policy": "CSP",
            "Strict-Transport-Security": "HSTS",
            "X-Content-Type-Options": "X-Content-Type-Options",
            "X-Frame-Options": "X-Frame-Options",
            "Referrer-Policy": "Referrer-Policy",
            "Permissions-Policy": "Permissions-Policy",
        }

        print(f"\nSecurity report for: {url}\n")
        print(f"Status Code: {response.status_code}\n")

        for header, name in security_headers.items():
            if header in headers:
                print(f"[+] {name}: Present")
            else:
                print(f"[-] {name}: Missing")

    except requests.RequestException as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    target = input("Enter website URL: ")

    if not target.startswith(("http://", "https://")):
        target = "https://" + target

    check_security_headers(target) 