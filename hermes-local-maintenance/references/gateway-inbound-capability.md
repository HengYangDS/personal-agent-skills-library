# What a messaging platform actually delivers to the agent

Answer "can you see X on <platform>?" from the platform adapter's source, not
from what the platform's own app shows a human. Adapters live at
`$HERMES_HOME/hermes-agent/plugins/platforms/<platform>/adapter.py` in a
git-installed Hermes, with the same file upstream.

Read three things in that file before answering:

1. The inbound item-type constants (`ITEM_TEXT`, `ITEM_IMAGE`, `ITEM_VOICE`,
   `ITEM_FILE`, `ITEM_VIDEO`, or the platform's equivalents) — the closed list of
   what can arrive.
2. The text extractor, which shows how a quoted or referenced message is
   unwrapped and labelled.
3. The drop condition in the inbound handler, typically
   `if not text and not media_paths: return`. Anything the platform sends that
   carries neither text nor a recognised media item is discarded before the
   agent sees it.

Give the user that drop condition as the reason, then propose the route that
survives it. Where the adapter and the platform's own docs disagree, quote both
and keep "we have not seen one arrive" as unproven rather than as a claim about
what the platform can do.

## Weixin (iLink bot identity)

- The connection is a bot identity, not the user's personal account. It receives
  only messages addressed to it: never contacts, other chats, group history,
  favourites, collections or Moments.
- Upstream documents that group events are usually not pushed for bot
  identities, so a group policy setting may have no effect. Treat group delivery
  as unproven until a real group message arrives and the gateway log shows it.
- Article cards (公众号 link cards) carry neither text nor a file or image item,
  so they hit the drop condition. A link the user pastes as text reads normally
  with the web tools; a forwarded card does not.
- Multi-select then 复制 yields only sender, timestamp and a type placeholder
  such as `[笔记]`, never the link inside. 合并转发 produces cards and hits the
  same drop.
- Routes that work: the user pastes link text in batches, or forwards the batch to
  a mailbox and sends the mail body or its saved file. Try two or three items
  first, and confirm what actually arrived before asking for a hundred.
