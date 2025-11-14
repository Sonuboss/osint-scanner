import requests
from colorama import Fore, Style

# ================================
#     CUSTOM BANNER - MR. SONU
# ================================
print(Fore.MAGENTA + r"""
███████╗██╗   ██╗██████╗      ███████╗ ██████╗ ███╗   ██╗██╗   ██╗
██╔════╝██║   ██║██╔══██╗     ██╔════╝██╔═══██╗████╗  ██║██║   ██║
█████╗  ██║   ██║██████╔╝     ███████╗██║   ██║██╔██╗ ██║██║   ██║
██╔══╝  ██║   ██║██╔═══╝      ╚════██║██║   ██║██║╚██╗██║██║   ██║
██║     ╚██████╔╝██║          ███████║╚██████╔╝██║ ╚████║╚██████╔╝
╚═╝      ╚═════╝ ╚═╝          ╚══════╝ ╚═════╝ ╚═╝  ╚═══╝ ╚═════╝
                MR. SONU  -  OSINT USERNAME FINDER v4
""" + Style.RESET_ALL)

username = input(Fore.CYAN + "Enter username: " + Style.RESET_ALL).strip()

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

# ================================
#   SOCIAL MEDIA SITES
#   (Only Facebook changed)
# ================================
sites = [
    {
        "name": "Facebook",
        "url": f"https://www.facebook.com/search/top/?q={username}",
        "not_found_patterns": [
            "no results",
            "we couldn't find anything",
            "didn't match any results",
            "no results for"
        ],
        "found_patterns": [
            "people",
            "results",
            "profile",
            "og:title"
        ]
    },
    {
        "name": "Instagram",
        "url": f"https://www.instagram.com/{username}/",
        "not_found_patterns": ["Sorry, this page isn't available", "Page Not Found"],
        "found_patterns": ["profilePage", "og:image"]
    },
    {
        "name": "Twitter/X",
        "url": f"https://x.com/{username}",
        "not_found_patterns": ["This account doesn't exist", "This account doesn’t exist"],
        "found_patterns": ["profile", "followers"]
    },
    {
        "name": "GitHub",
        "url": f"https://github.com/{username}",
        "not_found_patterns": ["Not Found", "Page not found"],
        "found_patterns": ["followers", "repositories"]
    },
    {
        "name": "Reddit",
        "url": f"https://www.reddit.com/user/{username}",
        "not_found_patterns": ["page not found", "nobody on reddit goes by that name"],
        "found_patterns": ["profile--id-card"]
    },
    {
        "name": "TikTok",
        "url": f"https://www.tiktok.com/@{username}",
        "not_found_patterns": ["Couldn't find this account"],
        "found_patterns": ["seo.metaparams", "seo.metaParams", "seo"]
    },
    {
        "name": "YouTube",
        "url": f"https://www.youtube.com/@{username}",
        "not_found_patterns": ["This channel does not exist", "404 Not Found"],
        "found_patterns": ["channelId"]
    },
    {
        "name": "Twitch",
        "url": f"https://www.twitch.tv/{username}",
        "not_found_patterns": ["is unavailable", "Unless you’ve got a time machine"],
        "found_patterns": ["og:video"]
    },
    {
        "name": "Snapchat",
        "url": f"https://www.snapchat.com/add/{username}",
        "not_found_patterns": ["Page Not Found"],
        "found_patterns": ["Snapcode"]
    },
    {
        "name": "Steam",
        "url": f"https://steamcommunity.com/id/{username}",
        "not_found_patterns": ["The specified profile could not be found"],
        "found_patterns": ["profile_header"]
    },
    {
        "name": "Tumblr",
        "url": f"https://{username}.tumblr.com",
        "not_found_patterns": ["There's nothing here"],
        "found_patterns": ["tumblr.com"]
    }
]

# ================================
#   VERIFY FUNCTION
# ================================
def verify(site):
    try:
        r = requests.get(site["url"], headers=headers, timeout=8, allow_redirects=True)
        html = r.text.lower()

        # --- FACEBOOK SEARCH SPECIAL CHECK ---
        if site["name"] == "Facebook":
            if "/login" in r.url or "checkpoint" in r.url:
                return True

            for p in site.get("not_found_patterns", []):
                if p.lower() in html:
                    return False

            for f in site.get("found_patterns", []):
                if f.lower() in html:
                    return True

            if len(html) < 200:
                return False

            return True

        # Generic checks for other sites
        for p in site.get("not_found_patterns", []):
            if p.lower() in html:
                return False

        for f in site.get("found_patterns", []):
            if f.lower() in html:
                return True

        if len(html) < 120:
            return False

        if r.status_code == 404:
            return False

        if r.url != site["url"] and site["name"] not in ("Tumblr",):
            return False

        return True

    except:
        return False


# ================================
#   RUN SCANNER
# ================================
print(Fore.YELLOW + "\nChecking profiles...\n" + Style.RESET_ALL)

for site in sites:
    if verify(site):
        print(Fore.GREEN + f"[FOUND] {site['name']}: {site['url']}" + Style.RESET_ALL)
    else:
        print(Fore.RED + f"[NOT FOUND] {site['name']}" + Style.RESET_ALL)

print(Fore.CYAN + "\nScan complete.\n" + Style.RESET_ALL)
