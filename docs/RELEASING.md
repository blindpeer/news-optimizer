# Release procedure

## Fixed identity

- Gecko ID: `news-optimizer@newsoptimizer.invalid`
- Feed: `https://raw.githubusercontent.com/blindpeer/news-optimizer/main/updates.json`
- Versioned asset: `https://github.com/blindpeer/news-optimizer/releases/download/v<VERSION>/News-Optimizer.xpi`
- Existing R20-R2 (20.0.1) is manual-distribution only. Do not edit an already signed or submitted artifact.

## Release gates

1. Confirm repository ownership, public access, branch `main`, and fetch the initial empty feed anonymously. Protect branch/release access and enable account 2FA.
2. In a separately versioned source candidate, add `browser_specific_settings.gecko.update_url` above. Preserve ID, compatibility floors and existing settings. Review privacy and permission changes, run official lint and targeted/full regressions. Use a monotonically increasing version; do not reuse an AMO submission version for changed bytes.
3. Submit the exact unsigned XPI and matching review source via the existing Mozilla AMO entry (On your own/unlisted). Do not submit internal evidence. Download the signed XPI; verify manifest identity/version/update URL, verify actual Mozilla acceptance/signature using Firefox, record signed SHA256 and provenance. Never edit signed bytes.
4. Create a GitHub Release tagged `v<VERSION>` and upload the signed binary as `News-Optimizer.xpi`. Add release notes and signed SHA256. Use immutable releases where available. Do not publish unsigned builds, raw Collector data, signing credentials or private evidence.
5. Fetch the exact versioned asset anonymously over HTTPS; check redirects and byte hash against the signed artifact. Test installation in a disposable Firefox profile. Only after these checks, add an update entry in `updates.json` with version, versioned `update_link`, and `update_hash` formatted `sha256:<64 lowercase hex characters>`. Never use a placeholder in production. Preserve earlier release assets.
6. Run `python3 scripts/check_feed.py updates.json` and `python3 -m unittest discover -s tests`. Publish the feed only after the release asset is available; read back the public raw URL and check exact JSON. Test upgrade from an earlier GitHub-enabled signed version in Firefox. Test Android separately; first GitHub-enabled install is manual on devices running a version without update_url.
7. Record source and signed hashes, AMO receipt, public URLs, test scope and rollback in the private project archive. Failed gates stay failed or pending. Do not call a syntax check signature verification.

## Rollback

For an unsafe release, remove the entry to stop new downloads, retain historical evidence, and distribute a corrected higher signed version. Existing installations are not automatically downgraded. Do not overwrite assets or reuse version IDs.

## References

- https://extensionworkshop.com/documentation/manage/updating-your-extension/
- https://extensionworkshop.com/documentation/publish/self-distribution/
- https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/browser_specific_settings
- https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases
