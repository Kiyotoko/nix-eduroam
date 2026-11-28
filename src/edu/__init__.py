import logging
import argparse
from edu.find import find
from edu.exec import execute

logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(
        prog="edu",
        description="Search and install eduroam profiles.",
        fromfile_prefix_chars="@",
    )
    parser.add_argument(
        "-i", "--institution", type=str, required=False, help="Name of your institution"
    )
    parser.add_argument(
        "-p", "--profile", type=str, required=False, help="Name of your profile"
    )
    parser.add_argument(
        "--profile-id",
        type=int,
        required=False,
        help="Profile Id, if specified skips the search",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Use verbose output"
    )
    parser.add_argument(
        "--timeout", default=10.0, help="Set timeout for network requests"
    )
    parser.add_argument(
        "--expected-hash",
        required=False,
        help="Expected hash of the python installer, will cancel operation if hashes differ",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Perform all checks without running the installer",
    )

    args = parser.parse_args()

    level = logging.DEBUG if args.verbose else logging.INFO
    logging.basicConfig(format="%(message)s", level=level)

    profile_id = args.profile_id
    if profile_id is None:
        profile = find(args.institution, args.profile)
        if profile is None:
            logger.warn("No profile found")
            return
        profile_id = int(profile["profile"])
    execute(profile_id, args.expected_hash, args.dry_run, args.timeout)
