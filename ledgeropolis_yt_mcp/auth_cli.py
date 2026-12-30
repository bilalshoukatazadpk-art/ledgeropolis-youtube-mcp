"""One-time Google sign-in for Ledgeropolis. Secrets never printed."""

from __future__ import annotations

import argparse
import sys

from . import core


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ledgeropolis-youtube-auth",
        description="Sign in to Google (pick the Ledgeropolis channel). "
                    "Client JSON path comes from LEDGEROPOLIS_YT_CLIENT_SECRET "
                    "or ~/.ledgeropolis-youtube-mcp/client_secret.json.")
    parser.parse_args(argv)
    try:
        title = core.sign_in()
    except core.AuthError as error:
        print(f"Sign-in failed: {error}", file=sys.stderr)
        return 1
    print(f"Signed in to '{title}'. Token saved locally (0600).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
