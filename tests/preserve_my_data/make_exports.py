"""Write realistic fake Google Takeout, LinkedIn and ChatGPT exports for testing preserve-my-data.

    python3 tests/preserve_my_data/make_exports.py <out-dir>

Formats follow what the services export: Takeout's JSON activity files and Chrome
history, LinkedIn's CSVs (including the notes LinkedIn puts above the header of
Connections.csv), and ChatGPT's conversations.json. The data is made up and the
same on every run; the expected record counts are printed as JSON.
"""

import csv
import io
import json
import random
import sys
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

rng = random.Random(1200)
START = datetime(2024, 1, 1, tzinfo=timezone.utc)
END = datetime(2026, 12, 15, tzinfo=timezone.utc)

CHANNELS = ["Veritasium", "Kurzgesagt", "3Blue1Brown", "Tasting History", "Wendover Productions"]
WORDS = "garden river quantum bread history engine orbit piano coffee mountain city robot".split()
PEOPLE = [("Ada", "Lovelace"), ("Grace", "Hopper"), ("Alan", "Turing"), ("Katherine", "Johnson"),
          ("Tim", "Berners-Lee"), ("Margaret", "Hamilton"), ("Linus", "Torvalds"), ("Radia", "Perlman")]


def times(n):
    span = (END - START).total_seconds()
    return sorted((START + timedelta(seconds=rng.random() * span) for _ in range(n)), reverse=True)


def iso_ms(t):
    return t.strftime("%Y-%m-%dT%H:%M:%S.") + f"{t.microsecond // 1000:03d}Z"


def phrase(k=3):
    return " ".join(rng.choice(WORDS) for _ in range(k))


def takeout():
    watches = []
    for i, t in enumerate(times(400)):
        if i % 50 == 7:  # a video that has since been removed: no link or channel
            watches.append({"header": "YouTube", "title": "Watched a video that has been removed",
                            "time": iso_ms(t), "products": ["YouTube"],
                            "activityControls": ["YouTube watch history"]})
            continue
        vid = "".join(rng.choice("abcdefghijkABCDEFGHIJK0123456789_-") for _ in range(11))
        ch = rng.choice(CHANNELS)
        entry = {"header": "YouTube", "title": f"Watched The {phrase().title()}",
                 "titleUrl": f"https://www.youtube.com/watch?v={vid}",
                 "subtitles": [{"name": ch, "url": f"https://www.youtube.com/channel/UC{vid}"}],
                 "time": iso_ms(t), "products": ["YouTube"],
                 "activityControls": ["YouTube watch history"]}
        if i % 40 == 3:  # an ad the user was shown
            entry["details"] = [{"name": "From Google Ads"}]
        watches.append(entry)
    searches = [{"header": "YouTube", "title": f"Searched for {phrase(2)}",
                 "titleUrl": "https://www.youtube.com/results?search_query=" + phrase(2).replace(" ", "+"),
                 "time": iso_ms(t), "products": ["YouTube"],
                 "activityControls": ["YouTube search history"]} for t in times(120)]
    chrome_start = END - timedelta(days=90)
    visits = [{"favicon_url": "https://example.com/favicon.ico", "page_transition": rng.choice(["LINK", "TYPED", "RELOAD"]),
               "title": phrase().title(), "url": f"https://{rng.choice(WORDS)}.example.com/{rng.choice(WORDS)}",
               "client_id": "Zm9vYmFyMTIz", "time_usec": int((chrome_start + timedelta(seconds=rng.random() * 90 * 86400)).timestamp() * 1e6)}
              for _ in range(600)]
    mbox = "".join(f"From 1234@xxx {t:%a %b %d %H:%M:%S %Y}\nFrom: friend@example.com\nSubject: {phrase()}\n\n{phrase(12)}\n\n" for t in times(5))

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        write(z, "Takeout/archive_browser.html", "<html><body><h1>Your Google data archive</h1></body></html>")
        write(z, "Takeout/YouTube and YouTube Music/history/watch-history.json", json.dumps(watches, indent=2))
        write(z, "Takeout/YouTube and YouTube Music/history/search-history.json", json.dumps(searches, indent=2))
        write(z, "Takeout/Chrome/History.json", json.dumps({"Browser History": visits}, indent=2))
        write(z, "Takeout/Mail/All mail Including Spam and Trash.mbox", mbox)
    return buf.getvalue(), {"youtube_watches": len(watches), "youtube_watches_with_link": sum("titleUrl" in w for w in watches),
                            "youtube_ads": sum("details" in w for w in watches), "youtube_searches": len(searches),
                            "chrome_visits": len(visits)}


def write(z, name, text):
    """Add a file with a fixed timestamp, so the zip is identical on every run."""
    z.writestr(zipfile.ZipInfo(name, date_time=(2026, 12, 19, 10, 15, 0)), text, zipfile.ZIP_DEFLATED)


def csv_text(header, rows):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return out.getvalue()


def linkedin():
    connections = []
    for t in times(150):
        first, last = rng.choice(PEOPLE)
        connections.append([first, last, f"https://www.linkedin.com/in/{first.lower()}-{last.lower()}-{rng.randrange(10**6)}",
                            "", rng.choice(["Fulcra", "Acme", "Initech", "Globex"]), rng.choice(["Engineer", "Designer", "CEO"]),
                            t.strftime("%d %b %Y")])
    notes = ('Notes:\n"When exporting your connection data, you may notice that some of the email addresses are missing. '
             'You will only see email addresses for connections who have allowed their connections to see or download their email address."\n\n')
    messages = []
    for i, t in enumerate(times(90)):
        first, last = rng.choice(PEOPLE)
        content = f"Hi, {phrase(6)}, thanks!" if i % 9 else f"Line one about {phrase()},\nline two, with \"quotes\""
        mine = i % 2 == 0
        messages.append([f"2-{rng.randrange(10**9)}", "", "Me" if mine else f"{first} {last}",
                         "https://www.linkedin.com/in/me", f"{first} {last}" if mine else "Me", "https://www.linkedin.com/in/them",
                         t.strftime("%Y-%m-%d %H:%M:%S UTC"), "", content, "INBOX", "", "", ""])
    shares = [[t.strftime("%Y-%m-%d %H:%M:%S"), f"https://www.linkedin.com/feed/update/urn%3Ali%3Ashare%3A{rng.randrange(10**18)}",
               f"Excited to share {phrase(5)}", "", "", "MEMBER_NETWORK"] for t in times(20)]

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        write(z, "Connections.csv", notes + csv_text(
            ["First Name", "Last Name", "URL", "Email Address", "Company", "Position", "Connected On"], connections))
        write(z, "messages.csv", csv_text(
            ["CONVERSATION ID", "CONVERSATION TITLE", "FROM", "SENDER PROFILE URL", "TO", "RECIPIENT PROFILE URLS", "DATE",
             "SUBJECT", "CONTENT", "FOLDER", "ATTACHMENTS", "IS MESSAGE DRAFT", "IS CONVERSATION DRAFT"], messages))
        write(z, "Shares.csv", csv_text(["Date", "ShareLink", "ShareCommentary", "SharedUrl", "MediaUrl", "Visibility"], shares))
        write(z, "Profile.csv", csv_text(
            ["First Name", "Last Name", "Maiden Name", "Address", "Birth Date", "Headline", "Summary", "Industry", "Zip Code",
             "Geo Location", "Twitter Handles", "Websites", "Instant Messengers"],
            [["Sam", "Tester", "", "", "", "Builder of things", "I test skills.", "Software Development", "", "San Francisco Bay Area", "", "", ""]]))
        write(z, "Positions.csv", csv_text(["Company Name", "Title", "Description", "Location", "Started On", "Finished On"],
                                             [["Fulcra", "Engineer", "", "Remote", "Jan 2024", ""]]))
    return buf.getvalue(), {"linkedin_connections": len(connections), "linkedin_messages": len(messages), "linkedin_shares": len(shares)}


def chatgpt():
    conversations = []
    for c, t in enumerate(times(25)):
        mapping, parent, msg_t = {}, None, t.timestamp()
        root = f"root-{c}"
        mapping[root] = {"id": root, "message": None, "parent": None, "children": []}
        parent = root
        for m in range(4):
            mid = f"msg-{c}-{m}"
            role = "user" if m % 2 == 0 else "assistant"
            mapping[mid] = {"id": mid, "parent": parent, "children": [],
                            "message": {"id": mid, "author": {"role": role}, "create_time": msg_t,
                                        "content": {"content_type": "text", "parts": [f"{role} says {phrase(8)}"]}}}
            mapping[parent]["children"].append(mid)
            parent, msg_t = mid, msg_t + 30
        conversations.append({"title": phrase().title(), "create_time": t.timestamp(), "update_time": msg_t,
                              "mapping": mapping, "current_node": parent, "conversation_id": f"conv-{c:04d}"})

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        write(z, "conversations.json", json.dumps(conversations))
        write(z, "chat.html", "<html><body>ChatGPT conversations</body></html>")
        write(z, "user.json", json.dumps({"id": "user-abc", "email": "sam@example.com", "chatgpt_plus_user": False}))
        write(z, "message_feedback.json", "[]")
    return buf.getvalue(), {"chatgpt_conversations": len(conversations), "chatgpt_messages": 4 * len(conversations)}


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    out.mkdir(parents=True, exist_ok=True)
    google, google_counts = takeout()
    (out / "takeout-20261219T101500Z-001.zip").write_bytes(google)
    li, li_counts = linkedin()
    (out / "Complete_LinkedInDataExport_12-19-2026.zip").write_bytes(li)
    gpt, gpt_counts = chatgpt()
    (out / "8f2c41d0e5b7a96f3d1c2e4b5a6978f0d1e2c3b4a5968778695a4b3c2d1e0f9a-2026-12-19-10-15-00.zip").write_bytes(gpt)
    print(json.dumps(google_counts | li_counts | gpt_counts, indent=2))
