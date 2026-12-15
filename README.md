# Homebrew tap for FetchCord

[FetchCord](https://github.com/fetchcord/FetchCord) shows your system
information as Discord Rich Presence. This installs the Mac app:

```bash
brew install --cask fetchcord/fetchcord/fetchcord
```

It is not signed with an Apple developer certificate. The first time you open
it, allow it under **System Settings > Privacy & Security**.

FetchCord updates itself. A job in this repository keeps the cask at the
latest release for new installs.

**Coming from FetchCord 2 (the Python version)?** Remove it first with
`brew uninstall --formula fetchcord`.
