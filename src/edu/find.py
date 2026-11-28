from edu.api import query, api_request
import re
import logging

logger = logging.getLogger(__name__)


def fetch_institutions(timeout=10.0):
    logger.debug("Fetch institutions")
    return api_request(query("listAllIdentityProviders"), timeout=timeout).json()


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
    logger.info(
        "%s\n\n%s\n",
        msg,
        "\n".join(map(lambda pair: f"\t{pair[0]}: {pair[1]}", enumerate(options))),
    )
    while True:
        try:
            chosen = int(input("Select an option: "))
            if chosen < 0 or chosen >= len(options):
                print("Option not found, try again")
                continue
            return chosen
        except:
            logger.error("Invalid input, try again")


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
