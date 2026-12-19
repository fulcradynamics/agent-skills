# Getting data out of common services

How to get each source's data with the least work for the user, and what to do with it. Services change their pages: if a step doesn't match what the user sees, look up the service's current export instructions. Fulcra keeps a list of where to request data at https://support.fulcradynamics.com/en/articles/16804227-where-to-request-your-data-from-other-services.

For every export: ask for **JSON or CSV** when there's a choice (HTML can't be read back as data), and the **full history** (all time, every category the user wants), not a summary.

## Services

### Google
- **Request:** https://takeout.google.com. Click "Deselect all", then tick only what the user wants. For YouTube and My Activity, open "Multiple formats" (YouTube) or the format button (My Activity) and change HTML to **JSON**. Choose "Export once" and a .zip file. It's ready in minutes to days, depending on size, and the link arrives by email.
- **Records:** YouTube watch and search history (`YouTube and YouTube Music/history/watch-history.json`, `search-history.json`: `title`, `titleUrl`, `subtitles[0].name` for the channel, `time`); My Activity per product (`My Activity/<Product>/MyActivity.json`, same shape), e.g. Search and Maps; Chrome history (`Chrome/History.json`, `"Browser History"` list with `title`, `url`, `time_usec` in microseconds since 1970).
- **Files:** Gmail (`.mbox`), Drive, Photos, Contacts (`.vcf`), Calendar (`.ics`; its events can also become records), Keep.
- **Location history** is no longer in Takeout: Timeline is kept on the phone. In Google Maps on the phone: Settings, then Location and privacy, then "Export Timeline data", which saves a `Timeline.json` the user can upload.

### LinkedIn
- **Request:** https://www.linkedin.com/mypreferences/d/download-my-data. Choose the larger, full archive rather than the fast one: only the full one has the user's history. Ready in about 24 hours, by email.
- **Records:** `Connections.csv` (each connection at its `Connected On` date; the file starts with a few lines of notes before the header row), `messages.csv` (`DATE` like `2024-03-15 18:22:10 UTC`, `FROM`, `TO`, `CONVERSATION TITLE`, `CONTENT`), `Shares.csv` (posts), `Comments.csv`, `Reactions.csv`, `Invitations.csv`.
- **Files:** `Profile.csv`, `Positions.csv`, `Education.csv`, `Skills.csv`, and the rest. A readable Markdown copy of the profile is useful to agents.

### Spotify
- **Request:** https://www.spotify.com/account/privacy. Tick **Extended streaming history** (the basic account data has no listening timestamps). Up to 30 days.
- **Records:** `Streaming_History_Audio_*.json`: one play per entry, `ts` (when it ended), `ms_played`, `master_metadata_track_name`, `master_metadata_album_artist_name`, `master_metadata_album_album_name`, `spotify_track_uri`.

### Netflix
- **Fastest:** viewing history downloads instantly at https://www.netflix.com/viewingactivity (per profile, "Download all"): `NetflixViewingHistory.csv` with `Title`, `Date`.
- **Full export:** https://www.netflix.com/account/getmyinfo, which adds `CONTENT_INTERACTION/ViewingActivity.csv` with start times and durations.

### Amazon
- **Request:** https://www.amazon.com/hz/privacy-central/data-requests/preview.html, "Request My Data", choosing the categories (e.g. Your Orders). Several days.
- **Records:** order history CSVs (order date, product name, quantity, amount).

### Apple
- **Request:** https://privacy.apple.com, "Request a copy of your data", choosing categories and a maximum file size.
- Apple Health data reaches Fulcra directly through the Fulcra Context iOS app, which is easier than an export.

### Facebook and Instagram
- **Request:** https://accountscenter.facebook.com, then "Your information and permissions", then "Download your information". Choose **JSON**, all time. Typically a few days.
- **Records:** posts, comments, likes and messages (each has a timestamp). Messages from Meta exports encode text as Latin-1 escaped UTF-8; decode it before recording.

### X (Twitter)
- **Request:** Settings and privacy, then Your account, then "Download an archive of your data". In the EU, use the privacy form at help.x.com.
- **Records:** `data/tweets.js` and others are JavaScript files: strip the `window.YTD.<name>.part0 = ` prefix to get JSON.

### Others
- **Microsoft:** https://account.microsoft.com/privacy, "Download your data".
- **TikTok:** in the app, Settings and privacy, then Account, then "Download your data". Choose **JSON**.
- **WhatsApp:** "Request account info" in the app excludes messages; each chat's "Export chat" gives its messages as a text file.
- **Reddit:** https://www.reddit.com/settings/data-request (CSV: posts, comments, votes).
- **Venmo:** statements as CSV from the website.
- **eBay:** https://accountsettings.ebay.com/uas, Personal info, "Request your eBay data".
- **Snapchat:** https://accounts.snapchat.com, "My Data".

## The user's AI agents

These hold the user's conversations and what the agent has learned about them. Treat them like any other source.

### ChatGPT
- **Conversations:** Settings, then Data controls, then "Export data". A download link arrives by email; it expires after a day. The zip holds `conversations.json` (every conversation with its messages and times) and `chat.html`.
- **Memory:** there's no export. Ask the user to have ChatGPT "list everything you remember about me, word for word" and paste or save the answer, or copy it from Settings, then Personalization, then "Manage memories".
- **Keep:** the zip as the file, plus one Markdown transcript per conversation the user cares about. A conversation `Event` type (title, start time, message count) makes the history searchable.

### Claude
- **Conversations:** Settings, then Privacy, then "Export data". The link arrives by email; the zip holds `conversations.json`, `projects.json` and `users.json`.
- **Memory and projects:** ask Claude to write out what it remembers about the user; project knowledge files can be downloaded from each project.

### This agent, or another agent on this computer
- If you are the agent whose knowledge the user wants kept, write it out yourself: what you know about the user, their preferences, and your notes and files, as OKF Markdown under `my-data/<agent name>/`.
- To back up an agent's memory files so they can be restored or copied into another agent, use the `fulcra-agent-backup` skill.
