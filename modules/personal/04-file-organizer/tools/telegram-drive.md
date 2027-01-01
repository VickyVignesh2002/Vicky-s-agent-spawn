# Telegram Drive: setup and safe use

[Telegram Drive](https://telegram-drive.com/) is a free, open-source app (GPL-3.0) that uses your Telegram account as file storage. It is made by an independent developer, not by Telegram.

## Set it up

1. Download `Telegram.Drive_4.7.2_x64-setup.exe` from the [release page](https://github.com/caamer20/Telegram-Drive/releases/tag/v4.7.2).
2. Check the file in PowerShell:

   ```powershell
   (Get-FileHash "$env:USERPROFILE\Downloads\Telegram.Drive_4.7.2_x64-setup.exe").Hash
   ```

   It should be `A23DA12624B430F7D5AEA3C809946B726E7B11BFA4C77D3D54B236806CACEB5E`. Stop if it is different.
3. Open [my.telegram.org](https://my.telegram.org/apps), sign in, and create an app under **API development tools**. Choose a name without the word "Telegram".
4. Type the `api_id` and `api_hash` into Telegram Drive only. Do not put them in chat, in this project or in `input.html`.
5. Create a private channel, such as "Archive", and upload one small test file.

## Use it with the file agent

Say "Prepare these files for Telegram Drive". The agent copies chosen files to the outbox folder and writes a list. You upload them in the app. No agent reads your Telegram data, because Telegram's terms forbid using it to develop AI.

## What to know first

| Point | Detail |
|---|---|
| Account risk | Telegram says accounts that use unofficial clients are put under observation. Upload slowly, and do not spam. |
| Not a backup | You could lose the account or the channel. Keep a second copy of anything important. |
| File size | 2 GB for each stored file. Larger manual uploads are split. |
| Folder Sync | It works in both directions and can delete files. Leave it off at first. |
| Private files | Encryption is optional, and nobody independent has audited it. Do not store IDs, bank files or work files. |

## Telegram Desktop's own cache

You asked about moving it to another drive. On 1 January 2027 its data folder on C held 0.57 GB, so a move would save very little. That folder (`tdata`) also contains your login, and I found no official support for moving it.

Instead, look in Telegram Desktop's settings for the storage limit and the download folder. Set the download folder to `J:` or `V:`, which are inside the laptop. D is a USB drive, so Telegram would fail when it is unplugged.
