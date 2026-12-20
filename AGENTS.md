<!-- LOVABLE:BEGIN -->
> [!IMPORTANT]
> This project is connected to [Lovable](https://lovable.dev). Avoid rewriting
> published git history — force pushing, or rebasing/amending/squashing commits
> that are already pushed — as it rewrites history on Lovable's side and the
> user will likely lose their project history.
>
> Commits you push to the connected branch sync back to Lovable and show up in
> the editor, so keep the branch in a working state.

## What Lovable manages

Rules outside this block are the project's own. Change the pieces below in
Lovable, not by hand. With the [Lovable MCP](https://mcp.lovable.dev)
connected, `send_message` asks Lovable to do it; otherwise ask the user to
use the editor.

- **Database.** Do not add or edit `supabase/migrations/` or `drizzle/`.
  Ask Lovable to change the schema.
- **Generated files.** Do not edit a file whose header says it is automatically
  generated.
- **AI gateway.** Keep model calls on Lovable's gateway, and keep
  `LOVABLE_API_KEY` out of browser code.
- **Connectors.** Lovable provides native connectors. `list_connectors` shows
  which are enabled; `get_connector_setup_url` only returns the dashboard link. When a
  connector is enabled, calls go through the connector gateway and need
  `LOVABLE_API_KEY`. When Lovable does not provide one, users can bring their
  own key and store it in Secrets.
- **Secrets.** Lovable manages them. Do not put secret values in the repo.
<!-- LOVABLE:END -->

## Posters
- Posters are prebuilt 2160x2880 PNGs made by `scripts/build_libur_*.py` (Pillow); the page only shows and downloads them. Why: crisp HD downloads without browser rendering differences. To change poster text, edit the script, rerun, save the new file in `src/assets/` and switch the import.
- Poster and video files are committed in `src/assets/` and imported directly (`import x from "@/assets/x.png"`), not referenced through `.asset.json` pointers. Why: the owner wants the content to travel with the code when the project is remixed. Only a file over 10 MB (too large to commit) stays a CDN asset pointer. The leftover `.asset.json` pointers beside the files are kept only so earlier versions of the project still load.

## Poster scripts
- Rules for the poster build scripts live in `scripts/AGENTS.md`. Why: they apply only to that folder and keep this file within its size budget.
- The page shows one poster at a time behind compact group and slide dropdowns in `src/routes/index.tsx`. Why: the owner does not want posters stacking down the page.
- Editable Cowok portfolios live in `src/components/pakem-cowok.tsx`, rendering uploaded photos locally to a 2160x2880 canvas and preparing a PNG before download; static posters remain prebuilt. Why: changing photos and capster names needs instant, private previews without replacing existing posters.
- The Beauty magazine/grid video (`scripts/build_video_dokumentasi_majalah.py`) is shown on the page as a looping MP4 asset (a slide with a `video` field in `src/routes/index.tsx`), replaced in `src/assets/` after each re-render; the one-photo-at-a-time cut (`scripts/build_video_dokumentasi_carousel.py`) stays in Files only. Why: the owner wants to watch and download it in the preview.
- Downloads go through `src/lib/unduh.ts`: share sheet on touch devices (file prefetched), blob download elsewhere. Why: a plain phone download lands in Files, not the gallery.
