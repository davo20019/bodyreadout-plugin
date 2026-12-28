# BodyReadout for ChatGPT Desktop, Codex and Claude Code

Use the reports you choose to share from your Android phone in a local chat on your Mac. This plugin launches the [BodyReadout](https://github.com/davo20019/bodyreadout) app over standard input and output. The app manages the private Wi-Fi connection.

## Before you install

You need a Mac build of BodyReadout with **AI Assistants** and a phone build with **Phone server → Sharing → AI assistant**. Move BodyReadout.app into Applications on your Mac. Older builds without these features need an update. The plugin does not install the apps.

## Install once

Use the [davo20019 marketplace](https://github.com/davo20019/plugins). If you already have the marketplace, skip the first command. Use just one integration per client. If BodyReadout has already configured that client directly, you can keep using it.

**ChatGPT Desktop and Codex** use a local plugin. In a supported desktop client, add the marketplace and install **BodyReadout**. You can also run these commands with the Codex CLI.

```sh
codex plugin marketplace add davo20019/plugins
codex plugin add bodyreadout@davo20019
```

**Claude Code** supports the following commands.

```text
/plugin marketplace add davo20019/plugins
/plugin install bodyreadout@davo20019
```

## Pair your phone

1. Connect your Mac and phone to the same private Wi-Fi.
2. On your Mac open **BodyReadout → AI Assistants**. On your phone open **Phone server → Sharing**. For 15 minutes, choose **AI assistant**. For ongoing read-only access on builds that support it, choose **Trust a Mac**. Select the permissions and start pairing.
3. Pair from your Mac using the phone QR code or enter the address, fingerprint and single-use code. Keep Sharing open until pairing finishes.
4. Enable **ChatGPT Desktop** for the OpenAI plugin, or **Claude Code** for the Claude plugin. In builds that offer manual setup, choose **Allow**. The standalone Codex connection uses a separate permission. If Claude Code already reports both a direct server and this plugin, use only one to avoid duplicate tools.
5. Start a new local chat or reconnect MCP. To test without requesting any reports, ask the assistant to list the available BodyReadout tool names without calling them.

The server advertises tools based on your permissions. If no tools appear, check Sharing on the phone and reopen the client.

**Temporary sessions** end after 15 minutes, when you leave Sharing or when you tap **Stop sharing**. Start a new session to reconnect.

**Trusted Mac** remembers one Mac and its selected read-only permissions. You can leave Sharing after connecting. Use **Pause access** and **Resume access** on your phone to stop and restart without a new code. After a restart or network change you may need to resume access and update the address in the Mac app. Use **Revoke Mac** on the phone to invalidate the connection for all assistants. To change permissions, revoke and pair again.

Web and mobile chats cannot launch programs on your Mac.

## Privacy

Only connect assistants you trust. Each enabled assistant can request everything you approved on the phone. Results can reach the assistant’s model provider. Some optional permissions also allow public workout messages or meal updates.

The launcher passes no pairing codes or credentials on the command line. It looks for BodyReadout.app in your own Applications folder and then in the shared Applications folder. The Mac app keeps the pairing credential in its private Application Support folder. Previously returned results may remain in the client.

## License

MIT
