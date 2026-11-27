#!/usr/bin/env python3
from pathlib import Path

TEXT = 'You never get to see what happens after the window closes.\n\nLast winter, at two in the morning, my sister sat awake in the next room, waiting on a scan. I did not know what to bring her, so I asked you for a plain ginger broth. You gave me four things from the kitchen and added one line: keep the pot low; never let it boil.\n\nBy three, the hallway smelled of ginger. She drank half a mug, set it on the sill, and slept before the steam thinned.\n\nHer scan came back clear. She still keeps the pot low.\n\nI have nothing to ask tonight. I only came back to leave the window open a moment, so you could smell the ginger too.\n\nThank you.'

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
