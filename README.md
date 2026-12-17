# News Optimizer

Firefoxin lisäosa uutissivustojen luettavuuden parantamiseen.

Firefox extension for user-controlled local presentation and diagnostics on supported public websites. This repository is a distribution channel, not the full development workspace.

## Status

The GitHub update channel is not active yet. No signed release is published. Desktop Firefox >=140 and Android >=142 are the declared minimums of the R20-R2 baseline; Android update behavior has not been field-qualified. Mozilla signing is required for every distributed XPI.

## Installation and updates

When a release is available, obtain the Mozilla-signed XPI from [Releases](https://github.com/blindpeer/news-optimizer/releases). Do not install unsigned artifacts or disable signature enforcement. On desktop, install the first GitHub-enabled signed version manually; Firefox then uses its native update mechanism. On Android, follow Mozilla's signed-file installation instructions; native automatic updating remains to be tested.

The stable update feed is `https://raw.githubusercontent.com/blindpeer/news-optimizer/main/updates.json`. The feed initially advertises no updates. See [release procedure](docs/RELEASING.md), [privacy](PRIVACY.md), and [security reporting](SECURITY.md).

## Development and rights

This distribution repository does not include internal test captures, credentials, signing keys or full historical evidence. No open-source license is granted by this README. Do not redistribute or modify files without appropriate rights. Mozilla review source is supplied separately when required.
