# Details

Extra information for when the [step-by-step guide](../README.md) isn't enough.

- [If the app is still blocked](#if-the-app-is-still-blocked)
- [Options](#options)
- [Stopping and resuming](#stopping-and-resuming)
- [Memories](#memories)
- [Chat media](#chat-media)
- [What happens to your files](#what-happens-to-your-files)
- [Linux versions](#linux-versions)
- [Questions and problems](#questions-and-problems)
- [Development](#development)

## If the app is still blocked

Only do this with a file you downloaded from [this project's releases page](https://github.com/runarmod/All-In-One-Snapchat-Downloader/releases/latest).

**Windows**

- **The browser blocks the download:** open the browser's downloads list and choose to keep the file.
- **There's no Run anyway button:** right-click the setup file → **Properties**, tick **Unblock** at the bottom of the **General** tab, click **OK**, and open it again.

**Mac**

- **There's no Open Anyway button:** it only shows for about an hour after you try to open the app. Double-click the app again and go back to the settings page.
- **"This application is not supported on this Mac":** you have the download for the other type of chip.
- **"The app is damaged":** download it again. If that doesn't help, open **Terminal** and run this, using the app's actual location. It skips macOS's security check for this app:

  ```bash
  xattr -dr com.apple.quarantine ~/Downloads/AllInOneSnapchatDownloader.app
  ```

## Options

Choose where to save the finished files and what to do with captions and stickers. Files go to a `Snapchat Memories` folder in your Pictures unless you change it. If OneDrive manages your Pictures folder, the default is your user folder instead, so your library isn't uploaded.

- **With overlay only** (default): merges captions and stickers onto your media
- **Original only**: saves the photo or video without them
- **Both versions**: saves one of each

The defaults under **Advanced options** suit most people. Click it to see or change them:

| Option | Default | What it does |
|---|---|---|
| Skip already-processed files in the output folder | Off | Leaves finished files alone when you run again. Turn it on to [resume a stopped run](#stopping-and-resuming) |
| Join videos Snapchat split into 10-second clips | On | Saves the joined video as `..._joined` beside the original clips. Only for **Process your export files** |
| Sort into a folder per conversation / group chat | On | Chat media only |
| Use GPS coordinates to determine local timezone | On | Names and dates each memory in the local time of where it was taken. Without GPS, it uses your computer's time zone |
| Convert HEVC/H.265 videos to H.264 | On | Makes them play in more apps, with some quality loss |
| Make videos compatible with iCloud.com uploads | Off | Turn it on if the iCloud website rejects your videos with "file type not supported". Affected videos are re-encoded |

**Download from Snapchat** has a few options of its own: number of retries, concurrent downloads, **Skip existing files**, and re-converting existing videos.

## Stopping and resuming

Click **Stop** at any time. To continue, turn on **Skip already-processed files in the output folder** (or **Skip existing files** if you're downloading from Snapchat), then run the same task again with the same folders. Extraction always picks up where it left off, but without the skip option every file is processed again.

Split videos are joined at the end of a run, and only from clips processed in that run. If you resumed a stopped run and some recordings weren't joined, run again into a new, empty save folder.

## Memories

### Which method to choose

| Method | What it does | When to use it |
|---|---|---|
| **Process your export files** (recommended) | Uses the photos and videos inside your export | Almost always |
| **Download from Snapchat** | Fetches each memory using the links in `memories_history.json` | Only if your export has links but not the media itself |

Many exports contain no download links at all. If you select a `memories_history.json` without links, the app switches to **Process your export files** for you.

### Where files are saved

Memories go into Year / Month / Day folders and are named by the date and time they were taken:

```
2024/01 - January/2024-01-15/20240115_143022_17.jpg
```

The number at the end keeps names unique. Files fetched with **Download from Snapchat** normally don't have it.

### Using an export you already unzipped

Select any one of these on the Source step:

- A `memories/` folder
- The export folder that contains it
- A parent folder holding several exports, which are all processed in one run:

  ```
  snapchat/               ← select this
  ├── mydata~AAA123/
  │   └── memories/
  └── mydata~BBB456/
      └── memories/
  ```

The app looks for `memories_history.json` automatically. If it can't find the file, it asks you to select it.

### How files are matched to dates and locations

The app pairs each file with its entry in `memories_history.json`, trying these in order:

1. **Memory ID** in the filename.
2. **Capture time**, compared with the file's timestamp.
3. **Same day**: if a day has as many files as entries, they're paired in order. If it has only one entry, that entry is used.

Files with no match are still processed using the date in their filename, but without an exact time or location.

## Chat media

Snapchat exports chat photos and videos with scrambled names and captions stored as separate images. This task puts them back together.

Make sure your export includes the [chat media toggles](../README.md#1-ask-snapchat-for-your-files):

![The four toggles to turn on for a chat media export](../images/toggles_for_chat_media_export.png)

On the **Task** step, choose **Chat media**, then select your folder of ZIPs. You can also select an already-extracted export folder or its `chat_media/` folder.

**Dates and times.** Files are matched to your chat and snap history, typically 98% or more of them. The rest use the video's embedded date, then the file's time in the export, then noon on the date in the filename. Chat media has no GPS data, so times use your computer's time zone.

**Folders.** Each conversation gets a folder named after the group or the other person's username. A snap sent to several conversations is copied into each one. Files that match no conversation go to `Unsorted/`. If your export has no `json/` folder, everything is saved to one folder.

**Captions.** When several snaps share a date, the app uses Snapchat's thumbnails to check which caption belongs to which snap. Captions it can't place confidently go to `unmatched_overlays/` rather than onto the wrong photo.

**Skipped files.** Some exports contain a few unreadable files, which are likely encrypted. They're listed in the log and skipped.

## What happens to your files

The app writes new copies and doesn't change the originals in your export. The copies are handled like this:

| File | What happens | Re-encoded? |
|---|---|---|
| JPEG photos | Date, time zone, and GPS are added. The image data is untouched | No |
| H.264 videos | Metadata is added. The video and audio streams are copied unchanged | Only with the iCloud option on |
| HEVC and other videos | Converted to H.264 | Yes. For HEVC, you can turn this off |
| Photos and videos with a merged caption or sticker | The overlay is drawn onto the media | Yes, once. Choose **Both versions** to also keep a copy without the overlay |
| Photos with an animated sticker | Saved as a looping video | Yes |

Some files can't be handled normally:

- **First-generation Spectacles overlays** can't be merged. The video is kept without its overlay, which is copied to `unsupported_overlays/`.
- **Videos that fail to convert** may be copied to a `failed_conversions/` folder.

## FFmpeg

The app uses [FFmpeg](https://ffmpeg.org/), a free video tool, to merge captions onto videos, use animated stickers, and join split videos. It is included in every download, so there is nothing to install.

FFmpeg is a separate program under the GPL. Its licence and build details are in the app's `ffmpeg` folder. The builds come from [ffmpeg-static](https://github.com/eugeneware/ffmpeg-static).

## Linux versions

The app needs the same glibc version as the system it was built on, or newer. On an older system it fails with an error like `version 'GLIBC_2.42' not found`. Check yours with `ldd --version`.

| Release | Built on | Needs glibc | Runs on (examples) |
|---|---|---|---|
| v11.0.0 and later | Ubuntu 24.04 | 2.39 or newer | Ubuntu 24.04 LTS and newer, Debian 13, Fedora 40 and newer |

On an older system such as Ubuntu 22.04, [run from source](#run-from-source) instead.

## Questions and problems

If something goes wrong, **Open log** on the Run step has the details. The log can contain file paths, usernames, and locations, so check it before sharing it.

### Getting your export

**Snapchat says "Security Restriction, try again after 72 hours".**
That's Snapchat's own limit on data requests. Wait and request again.

**How long do I have to process my export?**
The links inside it last about 7 days. Once you've downloaded ZIPs that include your media, you can process them at any time.

**Do I need to unzip anything first?**
No. Select the folder with the ZIPs in it.

#### Are My Eyes Only memories included?

No. Snapchat's data export doesn't support My Eyes Only, so this app can't process those memories. You'll need to save them manually: open **My Eyes Only** in the Snapchat app, enter your passcode, and save the photos and videos to your phone. Do this before you delete anything from Snapchat or close your account.

### Running the app

**Windows or Chrome says the download is dangerous. Is it safe?**
Unsigned apps packaged this way are often flagged by mistake. See [how to open it](#if-the-app-is-still-blocked). If you'd rather not run the download, you can [run it from source](#run-from-source) or [build it yourself](#build-the-app).

**It says there are no download links, or skips every file with "no download URL found".**
Your export has no links, or they've expired. Choose **Process your export files** on the Source step. If your ZIPs don't contain the media either, request a new export with **Export your Memories** turned on.

**It can't find my memories.**
Make sure you selected the folder containing the ZIPs, and that every ZIP from Snapchat is in it.

**It stopped partway through a large export.**
[Resume the run](#stopping-and-resuming). Very large exports, with tens of thousands of memories, can take several runs.

**Does it work on a phone or tablet?**
No, only on Windows, macOS, and Linux computers. You can copy the finished files to your phone afterward.

### Results

**A few files are off by a minute or two.**
When several memories were captured within seconds of each other, one can be matched to its neighbor's time. The date is still right.

**Some older memories won't open.**
Snapchat sometimes exports these in an old or encrypted format that the app can't decode. My Eyes Only memories [have to be saved manually](#are-my-eyes-only-memories-included).

**Will it find duplicates in my existing photo library?**
No. The skip options only check the app's own save folder.

**How do I uninstall the app?**
On Windows, use **Settings → Apps → Installed apps**. On macOS and Linux, delete the app. Your finished files stay where they are.

**I can't use the Windows installer. Is there another way?**
Yes. Download `AllInOneSnapchatDownloader-windows-portable.zip` from the same page, right-click it → **Extract All**, and open `AllInOneSnapchatDownloader.exe` in the extracted folder.

**Is my data sent anywhere?**
No. All processing happens on your computer. The app only goes online to fetch memories from Snapchat, if you choose that method.

## Development

### Run from source

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs the right Python version and all dependencies for you.

```bash
git clone https://github.com/runarmod/All-In-One-Snapchat-Downloader.git
cd All-In-One-Snapchat-Downloader
uv run download_snapchat_memories_gui.py
```

If FFmpeg isn't installed, the app offers to download it.

### Run the tests

```bash
uv run pytest
```

The tests use the FFmpeg version that ships in the app if you've run `uv run installer/build.py --fetch-ffmpeg`, and the one on your computer otherwise.

### Build the app

```bash
uv run installer/build.py
```

This downloads the pinned FFmpeg, builds the app, runs the finished app's self-test, and packages it into `dist/`. App contents are defined in `AllInOneSnapchatDownloader.spec`. On Windows, the setup file also needs [Inno Setup](https://jrsoftware.org/isinfo.php) (`winget install JRSoftware.InnoSetup`); without it you only get the portable ZIP.

Build on the operating system you're targeting. A Linux build runs only on systems with the same glibc version or newer.

Pushing a version tag (`v*`) makes [GitHub Actions](../.github/workflows/build.yml) build all the downloads and attach them to the release.
