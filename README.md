# All-In-One Snapchat Downloader

Save your Snapchat Memories and chat photos and videos to your computer, with the right dates and locations and with captions and stickers back in place. It's free, and your files never leave your computer.

You need a Windows, Mac, or Linux computer. It takes a few minutes of your time, plus a wait of a day or two for Snapchat.

## 1. Ask Snapchat for your files

1. Log in at [accounts.snapchat.com](https://accounts.snapchat.com) and open **My Data**.
2. Turn on these five and leave the rest off, then click **Next**:
   - **Export your Memories**
   - **Export JSON Files**
   - **Chat History**
   - **Export Shared Stories**
   - **Export Chat Media**
3. Choose **All Time**, check your email address, and click **Submit**.
4. Wait for Snapchat's email, usually 1–2 days.
5. Follow the link in the email and download **every** ZIP file into one new, empty folder. Don't unzip them. The downloads expire after a few days, so don't wait too long.

> [!IMPORTANT]
> **My Eyes Only** is not included. Save those photos and videos from the Snapchat app yourself.

## 2. Install the app

Download the file for your computer:

| Computer | Download |
|---|---|
| Windows | **[Download for Windows](https://github.com/runarmod/All-In-One-Snapchat-Downloader/releases/latest/download/AllInOneSnapchatDownloader-Setup.exe)** |
| Mac with an Apple chip (M1 or newer) | **[Download for Apple chip](https://github.com/runarmod/All-In-One-Snapchat-Downloader/releases/latest/download/AllInOneSnapchatDownloader-macos-arm64.zip)** |
| Mac with an Intel chip | **[Download for Intel](https://github.com/runarmod/All-In-One-Snapchat-Downloader/releases/latest/download/AllInOneSnapchatDownloader-macos-intel.zip)** |
| Linux | **[Download for Linux](https://github.com/runarmod/All-In-One-Snapchat-Downloader/releases/latest/download/AllInOneSnapchatDownloader-linux.tar.gz)** |

Not sure which Mac you have? Check **Apple menu → About This Mac**.

Your computer will probably warn you about the app, because it isn't signed with a paid certificate. Here's how to open it anyway:

- **Windows:** Open the downloaded file. If you see "Windows protected your PC", click **More info → Run anyway**. Then follow the installer.
- **Mac:** Double-click the ZIP, then the app. When it's blocked, click **Done**, go to **System Settings → Privacy & Security**, scroll down, and click **Open Anyway**.
- **Linux:** Extract the file and run `AllInOneSnapchatDownloader` inside the folder. It needs Ubuntu 24.04 or [similarly new](docs/DETAILS.md#linux-versions).

Still blocked? See [more ways to open it](docs/DETAILS.md#if-the-app-is-still-blocked).

## 3. Save your photos and videos

1. Open the app, choose **Memories**, and click **Continue**.
2. Click **Browse...** and select the folder with your ZIP files. Click **Continue**.

   ![The app after selecting a folder of ZIP files](images/wizard_step2_source.png)

3. Choose where to save everything, or keep the suggested folder. Click **Review**.
4. Click **Process Local Files** and wait. A large collection can take hours, so keep the computer on.
5. When it's done, click **Open save folder**. Your files are sorted by year, month, and day.

**Want your chat photos and videos too?** Go back to the first step, choose **Chat media**, and do the same again. They are sorted by conversation.

You need free disk space for about twice the size of your ZIP files. The app warns you if there isn't enough.

## 4. Check the result

Look through your photos and videos before you delete anything from Snapchat. **Keep the ZIP files as a backup**: this is a hobby project, and it can make mistakes. You can delete the `extracted` folder that the app made next to them.

## Something not working?

- **The app can't find your memories:** select the folder that has the ZIP files in it, and check that you downloaded all of them.
- **It stopped halfway:** see [how to continue](docs/DETAILS.md#stopping-and-resuming).
- **Anything else:** see [questions and problems](docs/DETAILS.md#questions-and-problems).

---

Based on [All-In-One Snapchat Downloader](https://github.com/ethanwheatthin/All-In-One-Snapchat-Downloader) by ethanwheatthin, whose work you can [support here](https://buymeacoffee.com/ethancollins). Not affiliated with Snapchat. For developers: [run, test, and build](docs/DETAILS.md#development).
