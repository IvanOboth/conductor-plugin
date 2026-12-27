# Browser video evidence procedure

Cold reference for [Conductor](../SKILL.md). Use this procedure only after the evidence gate in [Conductor](../SKILL.md#browser-video-evidence) selects video for an application change.

Each verification order states the evidence choice, reason, named session, initial state, steps, expected observable result, recording path, and independent assertion evidence. Only orders requiring video need a recording path. Keep required application-flow recordings and their assertions; do not reduce regression coverage. Record representative application flows, not every unit test or edit iteration.

## Contract and tool checks

Check the installed CLI before recording: `agent-browser --version`, `agent-browser record --help`, and `agent-browser skills get core --ref commands` (or `agent-browser skills get agent-browser`).

Verified on `agent-browser 0.45.1`: recording preserves the current page, DOM, and login state, writes H.264 MP4 directly, and requires system `ffmpeg`. WebM remains a valid optional format; there is no WebM-to-MP4 conversion mandate. Older versions differ — do not assume they preserve context or write MP4. Run `agent-browser doctor` after upgrades, and upgrade through the installed package manager without changing the default Node runtime for unrelated tools.

Keep plain `record start` as the default when the bench is busy (`--contact-sheet` overload handling under heavy CPU load is tracked upstream). Keep recordings short (one flow per take) so `record stop` does not wedge under load.

## Recording steps

1. Use an owned `--session <lane>` on every command. Stage safe demo data, auth, and the intended viewport before starting. Keep auth files and raw configs outside report roots.
2. Start recording before the actions that matter, using an absolute path:
   ```bash
   agent-browser --session <lane> record start /abs/path/assets/<run>/<flow>.mp4
   ```
   Omit the optional URL to preserve the current page. To capture navigation itself, start on an initialized page and then run `open <url>` separately. Wait for a visible rendered frame before very short flows; an empty capture is not evidence.
3. Drive real actions with fresh snapshot refs. Assert the result independently through visible state, persisted data, row count, download contents, or a test assertion. Video alone is not a pass.
4. Stop recording with `agent-browser --session <lane> record stop`, including on failure paths, and close only the owned session (`agent-browser --session <lane> close`). Check exit status, non-empty output, `ffprobe` duration and codec, and actual playback. Preserve failed-flow evidence.
5. Embed the recording in the run report alongside steps, environment/build, expected/actual results, and assertions:
   ```html
   <video controls playsinline preload="metadata" src="assets/<run>/<flow>.mp4"></video>
   ```
   Verify the served report and media. On the bench, publish with `~/bin/report-link.py <report>` and deliver the verified private Tailscale URL. On Mac, use the established report push and verify the Bench URL. Keep originals when creating derivatives, and run bench `ffmpeg` conversions through `~/bin/bench-media-run -- ffmpeg ...` with bounded threads.

## Bugs, how-tos, and fallbacks

- **Bugs:** capture before and after with matching steps, data, and viewport when reproducible; state explicitly when the before state is unavailable. Never recreate a harmful production failure just for footage. Separate edited demonstrations from unedited verification evidence.
- **How-tos, journeys, and features:** include actor, prerequisites, step labels, and successful end state. Record only material approved for the intended audience.
- **Existing suites and failures:** keep Playwright regression tests, assertions, traces, console/network evidence, and flow-contract scorecards. Reuse an existing Playwright video capture if it covers the same flow rather than duplicating drivers solely for recording. Use native/device capture for native apps. When recording fails, report the actual failure and use captioned screenshots plus assertions as a declared fallback. Screenshots support visual review; the mechanics lane does not self-certify design quality.
