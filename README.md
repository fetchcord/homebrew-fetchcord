# Homebrew tap for FetchCord

[FetchCord](https://github.com/fetchcord/FetchCord) displays your system
information as Discord Rich Presence.

## Install

```bash
brew tap fetchcord/homebrew-fetchcord
brew install fetchcord
```

This installs `fetchcord` and its dependencies (`python@3.12`, `fastfetch`).

## Keep it up to date

`brew upgrade fetchcord` pulls the latest release. The formula is also updated
automatically: a scheduled workflow in this repo watches
[fetchcord/FetchCord](https://github.com/fetchcord/FetchCord) for new release
tags and updates the formula's `url`/`sha256` on its own.

## Development

The formula lives in `Formula/fetchcord.rb`. Its updater is maintained in the
main FetchCord repo (`scripts/update_formula.py`) and is pulled by
`.github/workflows/update-formula.yml` here.
