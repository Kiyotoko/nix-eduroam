from edu.api import query, api_request
import re
import logging
import os
import json
import time
from pathlib import Path

logger = logging.getLogger(__name__)


def cache_folder():
    base = os.getenv("XDG_CACHE_HOME")
    if base is not None:
        return Path(base) / "edu"
    base = os.getenv("HOME")
    if base is not None:
        return Path(base) / ".cache" / "edu"
    return Path("~/.cache/edu").expanduser()


def fetch_institutions(timeout=10.0):
    cache = cache_folder()
    cache.mkdir(exist_ok=True)

    file = cache / "institutions.json"
    if file.exists():
        logger.debug("Found cache file")
        modified = os.stat(file).st_mtime
        current = time.time()
        if current - modified < 60 * 60 * 2:
            try:
                with open(file, "r") as f:
                    return json.load(f)
            except json.decoder.JSONDecodeError:
                logger.warn("Cache file is invalid, skipping")
        else:
            logger.debug("Cache outdated")

    logger.debug("Fetch institutions")
    result = api_request(query("listAllIdentityProviders"), timeout=timeout).json()
    with open(file, "w") as f:
        json.dump(result, f, ensure_ascii=False)
    return result


def fetch_profiles(institution, timeout=5.0):
    logger.debug("Fetch profiles")

    profiles = api_request(
        query("listProfiles", idp=str(institution["idp"])),
        timeout=timeout,
    ).json()
    if profiles["status"] != 1:
        logger.error("Could not fetch institution %s", institution["title"])
        return []

    return profiles["data"]


def enter_option(msg, options: list[str]) -> int:
    print(
        f"{msg}\n\n{"\n".join(map(lambda pair: f"\t{pair[0] + 1}: {pair[1]}", enumerate(options)))}\n",
    )
    while True:
        try:
            chosen = int(input("Select an option: ")) - 1
            if chosen < 0 or chosen >= len(options):
                logger.error("Option not found, try again")
                continue
            return chosen
        except ValueError:
            logger.error("Input is not a number, try again")


def find_institution(institution):
    if institution is None:
        institution = input("Enter your institution: ")
    pattern = re.compile(re.sub(r"\s", ".*", institution.lower()))

    institutions = list(
        filter(
            lambda e: pattern.search(e["title"].lower()) is not None,
            fetch_institutions(),
        )
    )

    if len(institutions) == 0:
        logger.error("No institution found")
        return None
    elif len(institutions) > 1:
        options = list(map(lambda e: e["title"], institutions))
        return institutions[enter_option("Multiple institutions found.", options)]
    else:
        logger.debug(f"Found institution {institutions[0]["title"]}")
        return institutions[0]


def find_profile(institution, profile):
    profiles = fetch_profiles(institution)
    if profile is not None:
        pattern = re.compile(re.sub(r"\s", ".*", profile.lower()))
        profiles = list(
            filter(lambda e: pattern.search(e["display"].lower()) is not None, profiles)
        )

    if len(profiles) == 0:
        logger.error("No profile found")
        return None
    elif len(profiles) > 1:
        options = list(map(lambda e: e["display"], profiles))
        return profiles[enter_option("Multiple profiles found.", options)]
    else:
        logger.debug(f"Found profile {profiles[0]["display"]}")
        return profiles[0]


def find(institution, profile):
    institution = find_institution(institution)
    if institution is None:
        return None
    return find_profile(institution, profile)
