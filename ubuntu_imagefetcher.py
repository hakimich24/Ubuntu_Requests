# ubuntu_image_fetcher.py

import os
import requests
from urllib.parse import urlparse
from datetime import datetime

def fetch_image():
    print("🌍 Ubuntu Image Fetcher")
    print("‘I am because we are.’\n")

    # Prompt the user for a URL
    image_url = input("Please enter the image URL: ").strip()

    # Validate URL
    if not image_url.lower().startswith(('http://', 'https://')):
        print("⚠️ Invalid URL. Please enter a valid http or https URL.")
        return

    # Create directory 'Fetched_Images' if it doesn't exist
    folder_name = "Fetched_Images"
    os.makedirs(folder_name, exist_ok=True)

    try:
        # Send GET request to fetch image
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()  # Raise error for bad status codes

        # Extract filename from URL
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)

        # If filename is empty (e.g., URL ends in /), generate one
        if not filename or '.' not in filename:
            ext = response.headers.get('Content-Type', '').split('/')[-1]
            ext = ext if ext else 'jpg'  # default to jpg
            timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
            filename = f"image_{timestamp}.{ext}"

        # Full path to save the image
        file_path = os.path.join(folder_name, filename)

        # Save the image in binary mode
        with open(file_path, 'wb') as f:
            f.write(response.content)

        print(f"✅ Image successfully saved to: {file_path}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet or the URL.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
