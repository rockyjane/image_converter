# updater.py
import requests

GITHUB_API = "https://api.github.com/repos/rockyjane/image_converter/releases/latest"

def check_update(current_version):
    """
    檢查最新 GitHub Release
    """
    r = requests.get(GITHUB_API).json()
    latest_version = r['tag_name']
    url = r['assets'][0]['browser_download_url']
    if latest_version > current_version:
        return True, url
    return False, None