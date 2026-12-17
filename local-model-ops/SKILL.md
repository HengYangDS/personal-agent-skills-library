---
name: local-model-ops
description: Use when choosing or keeping a local model running.
---

# Local model operations

Which model occupies a slot on this machine, what it costs resident, and which process keeps it
alive — for Ollama, MLX and llama.cpp backends and for anything that drives them (an agent runtime, a
retrieval stack, a service that calls a model in the background).

Standard: **best open model at the same positioning** — comparable parameter count and resident
memory — not the newest label and not the incumbent by inertia. Show the comparison with attributed
numbers, then act.

## Choose a model

1. **Name the slot before listing candidates.** Resident-memory ceiling; the context length actually
   used; the job (tool calling, summarising, coding, vision, embedding); language mix; licence
   constraint; whether it must run on the runtime already in use. Without these, "best model" is a
   survey rather than a decision.
2. **Look in two independent directions.** The local catalog (`ollama list`, `ollama show <m>`) says
   what is installed; a registry or hub says what exists. A tag existing in the registry is not an
   installed model — `ollama show` reports an absent tag as missing even when the tag is real.
3. **Download size comes from the manifest.**
   ```bash
   m=$(mktemp)
   curl -sf https://registry.ollama.ai/v2/library/<model>/manifests/<tag> -o "$m"
   python3 -c 'import json,sys;d=json.load(open(sys.argv[1]));print(round(sum(l["size"] for l in d["layers"])/1e9,2),"GB",len(d["layers"]),"layers")' "$m"
   ```
   Write probes to `$(mktemp)`, never to a workspace variable: an unset one expands to `/`, every
   write then fails quietly, and the HTTP codes still look right while the size column comes back
   empty.
4. **Compute resident cost, not file size.** resident ≈ weights + KV cache at the context you will
   really use. Two candidates of equal download size can differ by several GB resident once the KV
   term is counted, so a model with a cheap long context can beat a smaller file.
5. **Weigh capability evidence by kind.** A vendor model card is a self-report. An independent eval
   that fixes its environment (same runtime, temperature, seed, case set) is different evidence, and
   the two disagree in both directions. A general leaderboard score is the weakest of the three for a
   specific job — it says little about tool-call reliability or summary quality on your own data.
6. **Decide before downloading.** Pulling a contender to "see how it feels" and then abandoning it
   spends bandwidth the user may be sharing with other work. Finish the comparison, then pull one.
7. **Verify after install:** `ollama list` (present), `ollama show <m>` (context length, template,
   parameters), and one real call before wiring it into a pipeline.

## Keep it resident, pin it per purpose

- `keep_alive: 0` unloads the weights after every call, so each call pays a full load — the usual
  cause of "the model keeps disappearing" and of slow bursts of small calls. Price a window before
  choosing it: weights + KV at the configured context.
- Where the runtime exposes per-purpose `*_LLM_MODEL` / `*_EXTRA_BODY` keys, give background work its
  own small model with `think: false` and a short window, so it unloads instead of competing with the
  foreground model for memory. A background failure is quiet — verify the model is installed before
  pointing a background operation at it.
- A per-call override also beats a longer window set globally: whichever call touched the model last
  decides when it unloads. `ollama ps` UNTIL reflects that last call, not the configured policy.
- Options do not transfer by family name: confirm a new model honours `think: false` and the context
  size you pass with a single call before believing it.

For reading a switch's real value out of a running service (file vs launcher vs process), restarting
it safely, and slicing its log without counting stack-trace lines as if they were in the window:
[`references/service-config-verification.md`](references/service-config-verification.md).

## Pitfalls

- `.../v2/library/<model>/tags/list` is not one JSON document; a plain `json.load` on it fails. Probe
  `manifests/<tag>` per tag instead.
- Judge a pull by the growth of `~/.ollama/models/blobs/*.tmp`, not by `ollama list` or `ollama ps`: an
  unfinished model appears in neither, so their silence proves nothing in either direction.
- `du -sm` on the blobs tree is too coarse to measure a rate (1 MB granularity, whole-tree churn); sum
  the `*.tmp` files instead. A stopped pull leaves `.tmp` blobs behind for the runtime to reuse.
- A few bits per weight is not a free win: a ternary or 1-bit variant can outscore a 4-bit model of the
  same size class on a leaderboard while its tool-call stability is unverified. Do not put one into an
  automated pipeline on score alone.

## Report the choice

A short table — candidate, download size, context overhead, capability evidence with its source,
 trade-off — then the decision in one line and what would change it. Say who measured what: "model
card" and "independent eval" carry different weight and that difference is the point.
