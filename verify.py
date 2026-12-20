"""Local release checks. No device access or network requests."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def tool(*command):
    result = subprocess.run(command, text=True, capture_output=True, check=True, timeout=60)
    return result.stdout


def verify(apk, sums, signers, run=tool):
    require(re.fullmatch(r"[\w.-]+\.apk", apk.name), "Expected an APK filename")
    digest = hashlib.sha256()
    with apk.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    require(sums.read_text().splitlines() == [digest.hexdigest() + "  " + apk.name],
            "Release checksum mismatch")
    path = str(apk.resolve())
    cert = run("apksigner", "verify", "--print-certs", path)
    require("android debug" not in cert.lower(), "Debug certificate")
    hashes = re.findall(r"^Signer #\d+ certificate SHA-256 digest: ([0-9a-fA-F]{64})$", cert, re.M)
    require(len(hashes) == 1, "Expected one signer")
    allowed = {line.lower() for line in signers.read_text().splitlines()
               if re.fullmatch(r"[0-9a-fA-F]{64}", line)}
    require(hashes[0].lower() in allowed, "No approved signer for this APK")
    manifest = run("aapt", "dump", "badging", path)
    package = re.search(r"^package: name='([^']+)' versionCode='(\d+)'", manifest, re.M)
    require(package and package[1] == "com.ikawn.mirror", "Wrong Android package")
    require("application-debuggable" not in manifest, "Debuggable APK")
    return package[2]


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python3 verify.py mirror.apk SHA256SUMS")
    try:
        code = verify(Path(sys.argv[1]), Path(sys.argv[2]), Path(__file__).with_name("release-signers.txt"))
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        sys.exit(f"Verification failed: {error}")
    print(f"Verified package, checksum and signer for version code {code}. Check the release notes.")
