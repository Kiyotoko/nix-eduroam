from edu.api import api_request, query
import sys
import logging
import hashlib
import time
import requests


logger = logging.getLogger(__name__)


DEVICE = "linux"


def download_installer(profile_id, timeout=5.0, retries=3):
    """Download installer and calculate SHA-256."""

    download = query(
        "downloadInstaller",
        profile=profile_id,
        device=DEVICE,
        generatedfor="user",
        openroaming=0,
    )

    for attempt in range(1, retries + 1):
        try:
            response = api_request(download, timeout=timeout)

            content_type = response.headers.get("Content-Type", "")
            if "application/json" in content_type:
                raise RuntimeError(f"Unexpected API response: {content_type}")

            content = response.content
            if not content:
                raise RuntimeError("Empty installer response")

            return content
        except requests.RequestException as exc:
            logger.debug(
                "Attempt %d/%d failed for profile %s: %s",
                attempt,
                retries,
                profile_id,
                exc,
            )

            if attempt < retries:
                time.sleep(2**attempt)
            else:
                logger.error("Failed to download profile")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def execute(profile_id, expected_hash, dry_run, timeout):
    installer = download_installer(profile_id, timeout=timeout)
    if expected_hash is not None:
        got_hash = sha256(installer)
        if got_hash != expected_hash:
            message = (
                f"Hash mismatch!\n\texpected {expected_hash}\n\t     got {got_hash}"
            )
            logging.error(message)
            return
    if dry_run:
        logging.warning("Dry run, aborting...")
        return

    sys.argv = [sys.argv[0]]
    code = compile(installer, "installer.py.tmp", "exec")
    try:
        namespace = {"__name__": "__main__"}
        exec(code, namespace)
    except:
        with open("installer.py.tmp", "wb") as f:
            f.write(installer)
        raise
