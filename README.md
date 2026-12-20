# iKawn Mirror Kiosk

Set up a shop tablet for virtual try-on without building an Android app.

**No public APK has been released.** This is the distribution and support repository for the commercial iKawn app. It contains the installation guide, verification tools and release information. Commercial source stays private. The developer sample is available separately in [Mirror Kiosk Starter](https://github.com/ikawn/mirror-kiosk-starter).

[Guia em português](GUIA-PT-BR.md) · [Release status](https://github.com/ikawn/mirror-kiosk/releases) · [Platform](https://platform.ikawn.com/)

## Prepare your store

1. Choose a tablet with a front camera, a stable internet connection and a secure stand. Keep the tablet powered and place it where shoppers can step away from the camera.
2. Decide which business will pay for try-ons. Have an authorized person from that business sign in on their own phone. The account that approves a tablet pays for its usage.
3. Wait for a signed build and a supported device list in [Releases](https://github.com/ikawn/mirror-kiosk/releases). Do not install test APKs, files from issue comments or builds sent by an unknown reseller.

## Pairing when available

Pairing needs the supported Android release and an enabled Platform account. These instructions describe the planned flow. The public release and Platform rollout are pending.

1. Open the installed app. Scan its QR code with your phone. Confirm the browser is on `platform.ikawn.com` before signing in.
2. Compare all eight letters on both screens. Check the app verification, device and billing account. If anything differs or the app is unverified, decline and contact your deployment lead.
3. Give the tablet a name such as “São Paulo entrance” and approve once. Keep Mirror open while the tablet finishes connecting. A code expires after ten minutes.
4. In **Devices**, confirm that the expected tablet is connected. Set limits where your account supports them. Always disconnect a lost or reassigned tablet before replacing it.

Never enter a developer API key on a shop tablet or send a pairing code to support. Approval permits account usage. Verification describes the app at enrollment. A verified app and an approved account are separate checks.

## For deployment partners

Use the customer's own account for customer-funded deployments. A reseller can use its own account when the reseller is responsible for the charges. Keep customer credentials separate. A partner that needs custom branding or a custom application can build with the [Android SDK](https://github.com/ikawn/mirror-android-sdk) and [open-source starter](https://github.com/ikawn/mirror-kiosk-starter). Partner builds use their own application ID and signing key.

## Verify a future download

Use the [verification guide](VERIFY.md) before installing a direct download. A checksum validates a file against the published release. A separate check validates the package signer. Neither check marks a deployment as official in Platform.

Report documentation issues without credentials, shopper images, QR codes, account details or private logs. For account issues, use [Platform support](https://platform.ikawn.com/support).
