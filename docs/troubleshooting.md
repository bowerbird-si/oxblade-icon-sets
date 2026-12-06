# Troubleshooting

Fix common setup, compilation, naming and generator issues when using the oxblade-icon-sets crates.

## `cargo add oxblade-icon-sets` fails with "crate not found"

**Cause:** `oxblade-icon-sets` is the repository name, not a published umbrella crate. Each icon collection is published as its own independently versioned crate.

**Fix:** Add `oxblade-icons` plus the specific set crate you want, such as `cargo add oxblade-icons oxblade-heroicons` or `cargo add oxblade-icons oxblade-lucide`. See [The sets](sets.md) for all eight crate names.

## `icon_set!(oxblade_fa)` fails to compile

**Cause:** Unlike the single-prefix sets, `oxblade-fa` exposes three separate sets under submodules (`oxblade_fa::solid`, `oxblade_fa::regular`, `oxblade_fa::brands`), so the crate root has no `NAME`, `PREFIX` or `ICONS`.

**Fix:** Register the submodule for each style you need:

```rust
let icons = Icons::builder()
    .set(icon_set!(oxblade_fa::solid))
    .set(icon_set!(oxblade_fa::regular))
    .set(icon_set!(oxblade_fa::brands))
    .build()?;
```

## `tabler-section` fallback is not applied automatically

**Cause:** PHP's `secondnetwork/blade-tabler-icons` configures `tabler-section` as its fallback by default, whereas `oxblade-tabler` is a pure data crate with no implicit fallback.

**Fix:** Chain `.fallback("section")` when registering the set (`icon_set!(oxblade_tabler).fallback("section")`). Note that Blade prefix tags (`<x-tabler-... />`) never use fallbacks; use `<x-icon>` or `@svg` for fallback behaviour.

## `feathericon-table` returns `Error::NotFound`

**Cause:** The pinned PHP release (`brunocfalcao/blade-feather-icons` v6.0.4) ships 286 SVGs and doesn't ship `table`, so `oxblade-feather` matches that release byte for byte.

**Fix:** Use another set that ships a table icon (such as `lucide-table` or `heroicon-o-table-cells`), or add a custom `table.svg` via your own `IconSet::from_static`.

## Tabler `-f` names behave differently for `home-f` vs `letter-f`

**Cause:** In `blade-tabler-icons`, `-f` and `-filled` are aliases for filled icons (so `tabler-home-f` and `tabler-home-filled` both resolve to the filled home icon), while some outline icons naturally end in `-f` (such as `tabler-letter-f`).

**Fix:** Prefer the explicit `-filled` suffix (`tabler-home-filled`) when you want a filled variant, and check [The sets](sets.md#tabler-oxblade-tabler) or the `oxblade-icons` Laravel command `icons:list` when unsure.

## Rendered SVGs from Tabler, Bootstrap Icons or Feather have two `class` attributes

**Cause:** Those upstream icon packages include a `class="..."` attribute in their source SVG files, and `oxblade-icons` injects your classes at the front of the `<svg>` opening tag without modifying the source bytes.

**Fix:** In HTML documents, browsers use the first `class` attribute (yours). If you parse the SVG as strict XML instead of HTML, use a set whose source SVGs omit `class` (such as Heroicons, Lucide or Phosphor) or register cleaned copies in your own static set.

## `python3 scripts/generate.py --check` fails with a network or SHA-256 error

**Cause:** `generate.py` fetches pinned upstream archives and licence files from GitHub unless `--archive-cache <dir>` is supplied, and refuses any archive whose SHA-256 or icon count disagrees with `sets.toml`.

**Fix:** Pass `--archive-cache /path/to/cache` for offline verification. When intentionally updating a set pin in `sets.toml`, update its archive SHA-256, licence SHA-256 and expected count together, review the diff in `NOTICE` and `LICENSES/`, and re-run `python3 scripts/generate.py --check`.
