# FlexWAM

Project page for **FlexWAM: Learning Flexible Visual Routing for World Action Models**.

FlexWAM combines view-aware world modeling, observation-conditioned action attention, and critic-guided counterfactual calibration to learn flexible visual routing for world action models.

- Paper: [arXiv:2611.30024](https://arxiv.org/abs/2611.30024)
- Code: [FlexWAM/FlexWAM](https://github.com/FlexWAM/FlexWAM)
- Website: [flexwam.github.io](https://flexwam.github.io/)
- Source: [FlexWAM/flexwam.github.io](https://github.com/FlexWAM/flexwam.github.io)

## Overview

The site presents the method, interactive demonstrations, and real-world results:

- Overview video and randomized precision tests
- Visual routing rollouts with dynamic camera weights
- Motivation for stage-dependent view importance
- Method framework and counterfactual view-credit examples
- Real-world evaluation on Flexiv and PiPER

The Method section includes five selectable counterfactual examples: pencil-case placement, zipper closure, Ethernet cable alignment, conveyor block pickup, and round peg insertion. Each example shows branch masking, loss-change bars, and the resulting view weights. The displayed loss deltas and teaching weights are illustrative. Raw counterfactual losses are training signals and are not used as inference-time routing weights.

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

Preview the production build with:

```bash
npm run preview -- --host 127.0.0.1 --port 4322
```

Pushes to `main` are deployed automatically with GitHub Pages.

## Media

Videos are stored in `public/videos`, with matching posters in `public/posters`. Only the overview poster loads immediately. Other posters load near the viewport, and video sources are deferred until playback.

After replacing counterfactual source images, regenerate the task thumbnails with:

```bash
python scripts/generate-cf-thumbnails.py
```

This script requires Pillow. Video posters can be regenerated with `scripts/generate-video-posters.py`.

Routing videos are published at accelerated playback: 2x for Flexiv and 3x for PiPER. The player starts at 1x, and the on-screen speed badge reports the recorded speed together with the selected playback rate.

## Citation

```bibtex
@misc{mei2026flexwam,
  title={FlexWAM: Learning Flexible Visual Routing for World Action Models},
  author={Mei, Mingyu and Xu, Haojie and Dai, Zibo and Fang, Hongjie and Tang, Shirun and Lv, Zhengrui and Liu, Yang and Chen, Guang and Zhao, Xingyue and Shen, Huiliang and He, Zaixing},
  year={2026},
  eprint={2611.30024},
  archivePrefix={arXiv},
  primaryClass={cs.RO},
  url={https://arxiv.org/abs/2611.30024}
}
```

## Acknowledgements

We thank [SuperMimic](https://supermimic.github.io/) for the visual design inspiration, and [Roman Hauksson-Neill’s research template](https://research-template.roman.technology) for the site foundation.
