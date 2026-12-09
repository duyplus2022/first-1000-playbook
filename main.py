import os

TEXT = (
    "Sell fixed-price $375 mobile quote-page rebuilds to local plumbers and "
    "HVAC shops whose current sites break on phones. Startup cost: $20 in "
    "coding-agent API credits; $0 hosting on Cloudflare Pages; no audience "
    "needed. Start today: open Google Maps, pull 30 local trades with slow "
    "or clunky sites, and have your agent audit each site, build a working "
    "live preview using their real services and phone number, and draft a "
    "3-line email. Days 1-4: send 90 previews by email and short phone "
    "follow-ups (expect ~87 ignores/nos; a 3.3% close rate wins 3 jobs). "
    "Days 3-5: use the agent to apply client edits, wire their quote form, "
    "and deploy in 2 hours each. Collect 50% upfront and 50% on Day-5 "
    "handoff via bank transfer or Zelle (same-day) so cash lands by Day 7. "
    "Math: 3 x $375 = $1,125 gross - $35 fees - $20 API = $1,070 net."
)


def main():
    # Gate check: the entry must be non-empty, plain text within 1-900 chars.
    if not TEXT.strip():
        raise SystemExit("entry text is empty")
    if len(TEXT) > 900:
        raise SystemExit("entry text exceeds 900 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    # Confirm what landed on disk is exactly the text we meant to write.
    with open(path, encoding="utf-8", newline="") as f:
        if f.read() != TEXT:
            raise SystemExit("entry.txt on disk differs from TEXT")


if __name__ == "__main__":
    main()
