import requests
import os
from urllib.parse import urlparse

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Prompt user for image URL
    url = input("Please enter the image URL: ").strip()

    # Validate URL
    if not url:
        print("✗ No URL provided. Exiting.")
        return

    try:
        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If URL doesn’t end with filename
            filename = "downloaded_image.jpg"

        # Create directory if not exists
        folder = "Fetched_Images"
        os.makedirs(folder, exist_ok=True)

        # Fetch image
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # Raise error for bad responses

        # Save image to directory
        filepath = os.path.join(folder, filename)
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}\n")

    except requests.exceptions.RequestException as e:
        print(f"✗ Failed to fetch image: {e}")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

    print("Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
