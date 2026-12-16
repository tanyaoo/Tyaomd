# Tyaomd

A Markdown editor for people who want to write without learning Markdown syntax. Tyaomd is a derivative of [ColaMD](https://github.com/marswaveai/ColaMD), focused on mouse-friendly writing and a calm reading experience.

**Language / 语言:** [English](README.md) · [中文](README_CN.md)

> Tyaomd is an independently developed derivative. ColaMD and its contributors retain their original attribution. Report Tyaomd issues and feature requests to [this repository](https://github.com/tanyaoo/Tyaomd/issues).

## What it can do today

- **See formatting as you write**: headings, lists, quotes, code, math and Mermaid diagrams render directly in the editor. Switch to source mode when you need the raw Markdown.
- **Right-click for common edits**: set headings, bold, italic, links, quotes and lists; insert tables; move the current line; and reorder sections. The link dialog accepts display text and a URL directly.
- **Edit tables**: right-click a cell to add or remove rows and columns.
- **Images**: select, drag or paste images into saved documents. Images are stored in an `images` folder beside the document and referenced with relative paths. Clipboard screenshots can be inserted with `Ctrl+V`.
- **Everyday writing tools**: search and replace, outline navigation, tabs, recent files, font settings, autosave and live updates from changes on disk.
- **Export and copy**: export to PDF, HTML, Word or images, and copy formatted text to other editors.
- **Windows integration**: the installer adds Start menu and desktop entry points and registers Markdown file associations. The paper-and-fold icon uses a light visual style.

Behavior is defined by the code in this repository. Some editing interactions are still being validated.

## Run from source

Requires Node.js 20 or newer and npm.

```powershell
npm ci
npm run dev
```

Build the main, preload and renderer code:

```powershell
npm run build
```

Run type checks and project verification:

```powershell
npm run check:ci
```

Some checks on Windows require system tools such as `unzip`.

## Build the Windows installer

```powershell
npm run dist:win
```

Output is written to `release/`. The first build needs a local Electron distribution or network access to the download source. No code-signing certificate is configured yet, so Windows may warn about an unknown publisher. The application version follows `package.json`.

## Relationship to Fomo

We are investigating how to embed Tyaomd editing in Fomo long-form writing so Fomo users can write in one application. The Fomo entry point is not implemented yet; Tyaomd is currently a standalone desktop editor.

## Project layout

- `src/main/`: Electron main process, windows, files and OS integration.
- `src/preload/`: bridge between main and renderer processes.
- `src/renderer/`: editor shell, CodeMirror core, themes and writing interactions.
- `resources/`: app icons, installer script and templates.
- `brand/`: Tyaomd brand exploration, icon assets and export scripts.
- `docs/`: writing experience plans and development notes.

## Origin and license

Based on [marswaveai/ColaMD](https://github.com/marswaveai/ColaMD) under the MIT License. Original copyright notices and third-party license files are retained. See [LICENSE](LICENSE). Tyaomd modifications and new brand assets are also provided under the MIT License.
