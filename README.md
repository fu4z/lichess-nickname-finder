# Lichess Nickname Finder

```text
           |\
          /  \
     ____/ /o |
   /~____  = /
  (______)__|
     /      \
    /  /    |
   /  /     |
  (_________)
   |       |
   |_______|
  /_________\
```

Find short Lichess usernames with a Python script using the official Lichess API. Names start with an English letter and contain only English letters and digits.

## Getting started

1. Install Python 3 from [python.org](https://www.python.org/downloads/).
2. Download `lichess_nick.py` from this repository.
3. Open a terminal in the same folder and run:

```bash
python lichess_nick.py
```

On Windows, you can use `py lichess_nick.py` instead. Press Ctrl+C to stop.

## How it works

The script checks all two-character combinations, followed by up to 1,000 random three-character combinations. It checks up to 100 names per API request and waits 60 seconds if the API returns HTTP 429. It stops when it finds names without matching profiles.

**A missing profile does not guarantee that a username can be registered.** A name may be reserved or held by a closed account. Check the result on the [Lichess registration page](https://lichess.org/signup).
