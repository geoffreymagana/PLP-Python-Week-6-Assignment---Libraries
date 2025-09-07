import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def fetch_image(url):
    """
    Fetch an image from the given URL and save it
    into the Fetched_Images directory.
    """
    # Directory for storing images
    save_dir = Path("Fetched_Images")
    save_dir.mkdir(exist_ok=True)

    try:
        # Make the request with streaming to handle large files
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # Raises HTTPError for 4xx/5xx

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If URL has no filename, generate one
        if not filename:
            filename = "image_from_web.jpg"

        save_path = save_dir / filename

        # Prevent overwriting duplicates by renaming
        counter = 1
        while save_path.exists():
            stem, ext = os.path.splitext(filename)
            save_path = save_dir / f"{stem}_{counter}{ext}"
            counter += 1

        # Save file in binary mode
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image saved as: {save_path}")

    except requests.exceptions.HTTPError as e:
        print(f"⚠️ HTTP error: {e}")
    except requests.exceptions.ConnectionError:
        print("⚠️ Connection error. Please check your internet.")
    except requests.exceptions.Timeout:
        print("⚠️ Request timed out.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    url = input("🌍 Enter an image URL: ").strip()
    fetch_image(url)
