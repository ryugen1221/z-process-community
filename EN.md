# Z Process Community

[中文](README.md) · [日本語](JA.md)

**Z Process is the photography workstation. This is its public community.** Recipes, developer tools and examples are public. Workstation installers are currently private.

## What is Z Process?

Z Process is a modular photography workstation designed for an open-source community. It brings native AI interfaces, editing tools and reusable workflows together so you can adapt your edits to the subject, the framing and the conditions you shot in.

## Why Z Process?

The name comes from *The Process*. Between pressing the shutter and choosing the final photograph, you make a series of decisions that are yours alone.

When the technical side of editing gets in the way of what you want to express, it helps to see how another photographer approached a similar problem. We want to make it easy to share those workflows and adapt them to your own photographs.

## How do I use Z Process?

Import a photo, choose a subject or use the core tools, adjust tone, color and masks, compare with the original and export JPEG or 16-bit TIFF.

- **Mac** (Apple Silicon, macOS 14+). Extract the full bundle. Run `安装全部模块.command` before moving and opening the app.
- **Windows x64**. Extract the bundle, run `安装全部模块.cmd`, then open `Z Process 工作站.exe`. The desktop window requires WebView2.
- **Individual packs**. Install Core first. In Modules, install each compatible .zpm from file and restart. Keep the previous package for rollback.
- **Local AI assistant**. Ask it to verify SHA256SUMS and compatibility, install only selected packs, avoid downgrades and check the active versions after restarting. Keep photos local.

### Community workflows

[Download the community ZIP](https://github.com/ryugen1221/z-process-community/archive/refs/heads/main.zip). Extract it and launch your workstation. In the extracted directory, check the recipe first, then export a copy. Replace photo.jpg with your file path.

```sh
python3 run.py workflows/soft-film.json
python3 run.py workflows/soft-film.json --out exports photo.jpg
```

On Windows, use `py` instead of `python3`.

Download or adapt the [recipes](workflows) without applying. Running them requires a compatible local workstation, distributed separately. Start the app and run `python3 clients/zp_client.py tools`. See the [API examples](API.md) and [sample module](hello_pack).

## Current version · Z Process 1.7.0

**Mac** includes four subject packs and one optional model pack. Portrait 1.1.0 adds mole reduction and lens tint correction. Landscape, Birds and Astro are at 1.0.1.

**Windows x64 · win.3** includes Portrait, Birds for still images and two model packs. Landscape and Astro are Mac-only in this build. Cross-checks passed. Native Windows testing is pending.

Click the persistent signature to switch languages. Hover over or focus a heading for help.

| Component | View existing features | New in 1.7.0 | Planned work |
|---|---|---|---|
| Core | [Masks, curves, color, denoising, preview and export](roadmap/en/platform.md) | Edit and export with Core alone, without any photography packs | Automatic translation and shared tools |
| Portrait | [Face detection and lip color](roadmap/en/portrait.md) | Install and load portrait workflows independently | Keeping the light of a place in a portrait |
| Landscape | [Monochrome presets and grayscale output](roadmap/en/landscape.md) | Add monochrome processing as a separate workflow step | Separating reflections from headlights |
| Birds | [Detection and upscaling models, shared denoising](roadmap/en/birds.md) | Install Birds on its own and use Core denoising | Preserving feather detail against noisy backgrounds |
| Astro | [Analysis, stacking, 16-bit export and processing logs](roadmap/en/astro.md) | Analyze and stack exposures without installing Birds | Preserving faint stars and foregrounds |
| AI models | [SCUNet denoising and SwinIR upscaling](roadmap/en/models.md) | Install denoising and upscaling models separately from Core | Comparing detail loss across scenes |

## Development index

Choose a topic to see what ships, work in progress, goals and practical examples.

1. [Workstation platform](roadmap/en/platform.md) · UI, animation, packs and APIs
   - [Simple mode · One-click edits](roadmap/en/simple.md) · Planned
2. [AI models and algorithms](roadmap/en/models.md) · Denoising, upscaling, masks and local edits
3. [Color recipes and shared controls](roadmap/en/color.md) · Planned
4. **Photography**
   - [Portrait](roadmap/en/portrait.md) · Environmental, indoor and close-up portraits
   - [Landscape](roadmap/en/landscape.md) · Night cities, polar snow and distant mountains
   - [Birds](roadmap/en/birds.md) · Perched birds and woodland telephoto
   - [Astro](roadmap/en/astro.md) · Wide star fields and foregrounds

### Credits and creative roles

- Every published color recipe must credit its author. Aliases are welcome. Adaptations must credit the original author, link the source and name the adapter.
- Only the founding developer writes the category statement. Keep the final text unchanged. Add separately credited workflows alongside it.
- Scene developers may add a personal line and design a menu. We propose customizable scene layouts with consistent Back, Undo and Export controls. Custom layouts are still a proposal.

## The moment you pressed the shutter

Is there a photograph you love that’s been tucked away on a hard drive for years? Perhaps it’s a light on a rainy night, or an ordinary afternoon just around the corner from home.

What did the world look like to you that day?

## How would you like to join in?

Choose any of these today and another tomorrow. [Write a line in your own language](https://github.com/ryugen1221/z-process-community/issues/new?template=blank). You can keep the original photo private.

- **Photographer** · What were you trying to keep in the frame? Where did you get stuck?
- **Explorer** · Change a recipe and tell us which step brought the image closer to your memory.
- **Developer** · Add a step to [hello_pack](https://github.com/ryugen1221/z-process-community/tree/main/hello_pack), try it on another photo, reproduce a bug or improve a translation.
- **Creator** · Bring a subject you know. A wish to adjust reflections alone could grow into a rainy-night workflow with other street photographers.

## Testing and release

Submit a Beta after testing your change and an existing workflow in the workstation. Include steps, results and rollback instructions. One successful reuse by someone else on the same revision qualifies it for maintainer review before stable release and UI integration. No photos are required. [Submit or review](https://github.com/ryugen1221/z-process-community/issues).
