---
name: remotion-best-practices
description: Create, edit, review and export Remotion videos, animated explainers, captions or motion graphics; not a default Studio launch or cloud rendering request.
metadata:
  version: "4.0.547"
---

## Host execution, preview and license boundary

The quiet-execution policy has priority over the automatic preview instructions below. Open Studio or a browser only when the user explicitly requests an interactive preview. During unattended production or export, do not open/refocus a user window; use an existing project-local CLI for bounded still/video rendering, review actual frames and the exported file, and stop exact owned processes afterward. If an interactive preview is requested later, retain the complete Studio workflow below and use its native `--no-open` path when appropriate.

For unattended exports on this host, prefer an existing Chrome Headless Shell with the original default `--chrome-mode=headless-shell`. The qualified full Chrome-for-Testing executable could list compositions but failed the actual multi-page render, including with its matching mode; catalog success is not rendering acceptance. Resolve the current executable through its native installation owner and qualify a bounded real export before reuse. Keep temporary profiles isolated; do not reuse a historical cache path, modify vendor code, download another browser or take over a user window merely to hide this failure.

Resolve the existing Node, package manager, browser and project lockfile before dependency/scaffold examples. Prefer an official project-local, stable runtime; never install a second global manager or modify vendor code. Keep every complete referenced workflow. Automatic captions, remote map tiles, transcription, cloud rendering, paid models and SaaS deployment require their own data/authorization contract; a local video request does not authorize them. Use local original/authorized assets and preserve caption text, numbers, source claims and uncertainty.

The official Remotion License is retained in `LICENSE.md`. Its evaluation/noncommercial eligibility does not establish that a large for-profit employer may use the runtime commercially for free. Verify the legal entity and applicable company license before such production; no payment, account or upload is authorized by this package. Installation/format checks, a rendered frame and a model task are separate acceptance claims.

Read the map and render credentials in the complete publisher examples as placeholders. Supply authorized MapTiler and Google Maps credentials at runtime through the project’s existing secret configuration. Keep real values out of source, example files, logs and shell history. For Remotion license keys, follow the runtime’s documented input and keep private keys on the server or local render process. Use the free-license sentinel only when the legal entity qualifies.

## Preserve user changes

Users may make edits in the code outside of the conversation.

If you detect a surprising change made in the meanwhile, don't overwrite it, assume it was intentional or ask for confirmation.

## Creating a video

If the user asks to make, create, or build a new video or composition, load [Create a new Remotion video](./remotion-create/REFERENCE.md), whether or not a Remotion project already exists.

## New project setup

If no Remotion project currently exists, load [Create a new Remotion project](./remotion-create/REFERENCE.md)

## React Markup Best Practices

If you are writing Remotion React Markup, load [Remotion Markup Best Practices](./remotion-markup/REFERENCE.md)

## Elements

To install Elements, reusable video components from Element libraries, load [Elements](./remotion-elements/REFERENCE.md).
Also load it when given an Element page URL or an Element library URL.

## Maps

For static maps, animated routes and markers, geographic explainers, Mapbox, MapLibre, MapTiler, GeoJSON, or 3D geographic flyovers, load [Remotion Maps](./remotion-maps/REFERENCE.md).

## Multimedia

For achieving multimedia tasks in the browser, such as trimming, cropping videos, or getting metadata from them, load [Remotion Multimedia](./remotion-multimedia/REFERENCE.md)

For video matting, background removal, or placing content behind a subject,
load [Remotion Markup](./remotion-markup/REFERENCE.md).

## Interactivity

New markup is editable in Studio by default. When writing or restructuring markup, load [Interactivity Best Practices](./remotion-interactivity/REFERENCE.md).

## Open the preview

When creating or editing a video, you SHOULD open Studio once the project can run, so the user can preview changes and steer.

### If you are using Cursor

Run Studio without `--no-open` so it opens the browser automatically:

```bash
npx remotion studio
```

### If you are using another agent client with an in-app browser

You can use the command above to let Studio open the browser, or run:

```bash
npx remotion studio --no-open
```

This will start a long-running process and print the server URL for the preview.  
If the server is already started, it will print the URL.
If you use `--no-open`, open the exact printed URL in the in-app browser and verify that Studio loads. Once a composition exists, verify that its video preview loads. If you cannot open it there, run Studio without `--no-open`.
You can visit a specific composition by navigating to `/[composition-id]`, for example `http://localhost:3000/MapAnimation`.

:::note
The Studio supports WebMCP tools.
:::

### If you do not have an in-app browser

This will open the Studio in the browser or refocus it if it is already open.

```bash
npx remotion studio
```

### More options

To launch a project in Remotion Studio, open its exact local URL, or configure Studio CLI flags, load [Remotion Studio](./remotion-studio/REFERENCE.md).

## Render the video

Only render if the user is very explicit in asking for it.  
E.g. "Render the video", "Export", "Give me the MP4".

The preview also has a more intuitive rendering interface, so consider using it instead of the command line for rendering.

```
npx remotion render
```

For more options, see [Rendering](./remotion-render/REFERENCE.md).

For advanced rendering beyond simple `npx remotion render`, see: [Rendering Best Practices](./remotion-render/REFERENCE.md)

## Captions

When working with Captions, load [Remotion Captions](./remotion-captions/REFERENCE.md).

## Creating a SaaS, automation or application

Use the [Remotion SaaS skill](./remotion-saas/REFERENCE.md) for knowledge about Remotion-powered SaaS apps, such as `<Player>`, rendering on Lambda, Vercel, Cloudflare, via Express.js, client-side rendering, or for finding the right SaaS template.

## Looking up Remotion APIs and documentation

To find and read current Remotion documentation, load [Remotion Docs](./remotion-docs/REFERENCE.md).

## Licensing

For Remotion license information, FAQs, terms, or buying a license, load [Remotion License](./remotion-license/REFERENCE.md).

## Upgrading

To upgrade Remotion, related packages, compatible Mediabunny packages, and installed Remotion Agent Skills, load [Remotion Upgrade](./remotion-upgrade/REFERENCE.md).
