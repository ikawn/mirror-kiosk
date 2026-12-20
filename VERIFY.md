# Verify a Mirror Kiosk release

There is no approved public signer or APK yet. The verifier refuses every file until an approved fingerprint is published in `release-signers.txt`. Never add a fingerprint copied from the APK being checked.

For a future release, confirm the approved signing certificate through an independent iKawn channel. Use a trusted copy of this repository and install Android SDK Build Tools 36 or later. Put `aapt` and `apksigner` on your PATH. On macOS or Linux, run the following from the repository with the downloaded APK and its release checksum file.

```sh
python3 verify.py /path/to/mirror.apk /path/to/SHA256SUMS
```

The checksum file must contain a single line with the SHA-256 digest, two spaces and the exact APK filename. The script checks the file digest, Android signature, signer allowlist, app ID and debug status. Check the expected version against the release page as well. Never bypass a failed check.

A locally verified APK may still appear unverified during enrollment. Play recognition may be unavailable on sideloaded or unmanaged devices. Contact the deployment lead before approving any such installation.

## Release checklist for maintainers

1. Build a non-debuggable, release-signed APK in the private commercial project. Review for embedded secrets and production readiness. Keep signing keys, source, settings and build logs private.
2. Confirm the distribution signer separately from the Play app signing certificate. Review allowed fingerprints through a protected change. Record version, Android requirements, supported hardware, privacy details, upgrade path and rollback instructions.
3. Generate a single-file checksum and run the verifier. Check install, upgrade, QR approval, billing attribution, camera denial, disconnection and cleanup on supported hardware and the approved Platform release.
4. Only after sign-off, attach the signed APK and checksum to an approved version tag. Verify both downloaded files again. Do not commit binaries to Git.
