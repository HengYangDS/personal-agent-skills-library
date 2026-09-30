# Web Pages and RSS

Use the configured Exa server to fetch source content after search. A search
highlight is not the page. Check the live tool signature when in doubt:

```bash
mcporter call exa.web_fetch_exa --args '{"urls":["https://agentskills.io/specification"],"maxCharacters":6000}' --no-oauth
```

If the signature is rejected, inspect `mcporter list exa --schema --json` once.
An `offline` listing alone does not prove a no-OAuth read call will fail.

`maxCharacters` bounds the returned text; a truncated response does not prove
the entire page. Record the source URL, retrieval time, backend, relevant
excerpt, and any inaccessible or omitted content. For a named platform with a
working official CLI or API, use that native reader when it gives a more exact
source identity.

If Exa is unavailable, preserve the exact error and use an already configured
read-only platform reader. Do not assume a `web-reader` MCP server exists, treat
an HTTP error such as 401 as usable content, install a new reader, or retry an
unchanged authentication failure. If no reader works, report the source as
unverified rather than turning a search snippet into evidence.

For RSS, fetch the feed URL through an available reader. Parse entries with
`feedparser` only after verifying that the selected Python environment already
provides it. If it is absent, do not silently install it or claim structured
feed extraction from a raw response.
