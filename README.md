# FlexWAM

Research project website incorporating the finalized design and interactive
examples. The design draws on SuperMimic's oversized
typography, white / soft-gray section rhythm, floating navigation, rounded media
surfaces, and restrained blue interaction accents: https://supermimic.github.io/.

The Method section presents the complete framework first, followed by
five selectable HTML/SVG counterfactual examples: pencil-case placement,
zipper closure, Ethernet cable alignment, conveyor block pickup, and round
peg insertion.
Placement and cable images are extracted from `/home/zming/Downloads/teaser2.0.pptx`.
The other examples use synchronized frames from original routing videos in
`../Flexwam_materials/FlexWAM/HomePage_material/router`: Wan `penbox2` scene
0017 at 33.925 s (midway through the zipper pull), LingBot `conveyor` scene
0008 at 10 s, and LingBot `o` scene 0014 at 6.5 s. The selected zipping frame
shows a Global router weight of 0.672 (Left wrist 0.247, Right wrist 0.080).
Those observed weights motivate the frame selection; the separate CF loss
changes and derived teaching weights remain illustrative.
The source frames are 960 × 1488, before the website’s vertical compression.
Crops remove the old camera-weight labels and chart: top `(0,104,960,768)`,
bottom-left `(0,872,480,1152)`, bottom-right `(480,872,960,1152)` as
`(left,top,right,bottom)`. For round insertion, the top view is Wrist,
bottom-left Global, and bottom-right Side. Crops are saved as lossless WebP
without resizing, retouching, or generated pixels; CSS uses `object-fit: contain`.
An SVG display filter warms the routing frames toward the placement reference,
lifts exposure and midtones, and applies restrained edge sharpening (a symmetric
unit-sum 3 × 3 kernel: center 1.64, four neighbors −0.16). This adjusts existing
edge contrast at display time; it does not reconstruct missing detail. The source crops
stay unchanged. The same filter is applied to full views and task thumbnails;
placement and cable images retain their original appearance.
Only loss symbols and numerical deltas are shown. Delta values and derived
weights are illustrative, not measurements extracted from the routing labels. Each visual branch
is masked in turn with fixed model parameters and action noise. The loss-change
bars transform in place into view weights after normalization. Image-and-text
tabs switch between examples; hidden examples suspend playback. Each example
retains its own state and branch-masking controls. Every animation step lasts
2 seconds, including each masked view and the final weights.

The expandable details explain the training-only critic, detached soft targets,
and KL router calibration. The illustrative critic fits the normalized credits
and the router matches its targets; raw CF losses are not inference-time weights.

Animation: autoplay while visible, pause / restart / manual steps, and a static
initial state when reduced motion is requested. Relevant files are
`src/components/CounterfactualFlow.astro`, `src/lib/counterfactual.ts`,
`src/styles/counterfactual.css`, and `src/styles/supermimic.css`.

Project page for **FlexWAM: Learning Flexible Visual Routing for World Action Models**.

Repository: [FlexWAM/flexwam.github.io](https://github.com/FlexWAM/flexwam.github.io)

## Development

Requires Node.js 24 or later.

```bash
npm install
npm run dev -- --host 127.0.0.1 --port 4321
```

Build the static site with:

```bash
npm run build
```

Pushes to `main` are deployed automatically with GitHub Pages.

## Media loading

Only the Overview poster loads immediately. Other video posters load within
350 px of the viewport, and hidden task panels wait until selected. Video
sources remain deferred until playback is needed. Web MP4s use faststart
(metadata before media data).

CF task selectors use small, aspect-preserving thumbnails; full-size views
remain unchanged. After replacing their source images, regenerate with
`python scripts/generate-cf-thumbnails.py` (requires Pillow).

For loading-performance checks, use the production build rather than the
development server, which may compile assets on first request:

```bash
npm run build
npm run preview -- --host 127.0.0.1 --port 4322
```

### Web video encodes (2026-11-24)

Routing files have their speedups baked in: 2x for Flexiv and 3x for PiPER.
The player starts at 1x; the Autonomous badge reports recorded speed multiplied
by the selected playback rate. Video URLs include a revision to prevent old
raw-speed files from being reused from cache.

The 10 routing, 30 evaluation, and 4 visible randomized-test sequences target
roughly two-thirds of their original file sizes. Overview targets 50 MB.
Encodes retain the source dimensions and 30 fps, using two-pass H.264 encoding.
Evaluation, randomized-test, and Overview timing and audio are preserved;
the audio track in one routing source is retimed with its video.

Originals, staged encodes, checksums, and quality reports are stored outside
the published site in `../Flexwam_materials/web-video-optimization-20261124/`.
The encoding script always reads that workspace's immutable originals, so a
rerun does not compress an already optimized file or apply a speedup twice:

```bash
python scripts/optimize-web-videos.py --ffmpeg /path/to/ffmpeg \
  --workspace ../Flexwam_materials/web-video-optimization-20261124 \
  --groups router random evaluation overview --overview-bytes 50000000
```

Outputs are staged for review, not installed automatically. If source videos
are replaced later, use a new workspace, review the new encodes, copy them to
`public/videos`, and update the URL revision in `VideoPlayer.astro`.
