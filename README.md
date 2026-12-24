<h1 align="center"><img src="./src/assets/icon.png" height="128" /><p>NXMessenger</p></h1>

<h3 align="center">
Simple P2P messenger.
</h3>

<h2 align="center">

[![License](https://img.shields.io/github/license/nxforge/nxmessenger)](https://github.com/nxforge/NXMessenger/blob/main/LICENSE)
[![Release](https://img.shields.io/badge/release-v0.2-blue)](https://github.com/nxforge/NXMessenger/releases)
[![Creator](https://img.shields.io/badge/creator-NXFORGE-purple)](https://github.com/nxforge)

</h2>

## About

NXMessenger is a small desktop messenger experiment focused on direct UDP communication.

### Current status

- Text messages only
- Direct UDP peer-to-peer communication by contact code
- Simple local storage for chats, message history, name, and theme color
- No encryption, no accounts, no central server
- Desktop Flet app

## Features

- **Simple chat UI** — minimal Flet-based interface.
- **Contact code** — share your code so another user can add you.
- **Local data** — chats and message history are stored locally.
- **Basic personalization** — set your display name and theme color.
- **UDP networking** — messages are sent directly to the selected peer address.

## How to use

### 1. Start the app

Launch NXMessenger. On first startup, the app creates local storage and tries to detect your network address.

### 2. Set your name

Before sending messages, set your display name:

1. Open the main menu.
2. Click **Set name**.
3. Enter your name and confirm.

If you try to send a message without a name, the app will show a reminder.

### 3. Get your code

Open **About** from the main menu.

- Your **code** is shown there.
- Use **Copy** to copy it.
- Send this code to the person you want to chat with.

The code contains your contact address in a packed form.

### 4. Add a contact

To add a chat:

1. Open the main menu.
2. Click **Add chat**.
3. Enter a contact name.
4. Paste the other person's code.
5. Confirm.

The contact will appear in the chat list.

### 5. Start chatting

1. Open a contact from the home screen.
2. Type a message.
3. Press **Enter** or click the send button.

Messages are sent over UDP to the contact address from the code.

### 6. Change theme color (optional)

1. Open the main menu.
2. Click **Change theme**.
3. Pick a color.

## Connection notes

NXMessenger works best when both users can reach each other directly.

Possible setups:

- Same local network (LAN/Wi-Fi)
- VPN network where peers can reach each other

Important notes:

- The app uses UDP port `63323` by default.
- Only one running instance can use that port at the same time.
- NAT/router/firewall settings may prevent direct connection.
- On startup, the app tries to detect an external address using a STUN server. If STUN is unavailable, it may still work with local addresses.
- Message delivery is not guaranteed (UDP has no delivery confirmation).

Use the build script for your platform:

- Linux/macOS: `./build.sh`
- PowerShell: `./build.ps1`

Use the script for your platform to compile/build the app.

## Known limitations

- Text-only messaging
- No encryption/authentication
- No delivery/read receipts
- No guaranteed message delivery
- No NAT traversal beyond basic STUN address discovery
- Running two instances on the same machine will fail because the port is already in use
- UI/network behavior may still be unstable

## Data storage

NXMessenger stores local data in the Flet app storage directory.
If Flet storage path is not available, it falls back to `~/.nxmessenger`.

Stored data may include:

- `chats.json` — saved contacts
- `*.json` — message history per contact
- `name.cfg` — your display name
- `color.cfg` — selected theme color

## License

This project is licensed under the MPL 2.0. See [LICENSE](./LICENSE).

> © 2026 [NXFORGE](https://github.com/nxforge)
