# Privacy

## Distribution channel

Firefox requests the public update feed and release assets from GitHub using its native update mechanism. GitHub may receive ordinary network/request metadata under its privacy policies: https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement . No additional extension host permissions are required for native updates.

## Extension baseline

The current R20-R2 design uses local settings and local diagnostic exports. Collector exports may contain website structure or activity metadata; inspect them before sharing and do not capture or publish private or identifying material. This is a description of the current design, not an exhaustive audit or a promise of anonymity. Data handling and manifest declarations must be rechecked before each release. A new release must include accurate feature and privacy documentation.
