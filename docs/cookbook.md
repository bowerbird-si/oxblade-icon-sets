# Cookbook

Follow these recipes to choose an icon set, register Font Awesome styles, combine Lucide sets, preserve third-party notices and manage binary size.

## Choose a set for your project

**Goal:** Pick the smallest set whose visual style, sizes, weights and artwork licence match your application.

| Style, sizes and weights | Crate | Prefix | Keys | Artwork licence |
| --- | --- | --- | ---: | --- |
| 24 px outline (`o-`) and solid (`s-`), 20 px mini (`m-`), 16 px micro (`c-`) | `oxblade-heroicons` | `heroicon` | 1,288 | MIT |
| 24 px uniform-stroke UI icons | `oxblade-lucide` | `lucide` | 2,283 | ISC (MIT for Feather-derived icons) |
| Extra 24 px stroke icons from the Lab collection | `oxblade-lucide-lab` | `lucidelab` | 393 | ISC |
| Six weights per icon: regular, thin, light, bold, fill and duotone | `oxblade-phosphor` | `phosphor` | 9,072 | MIT |
| 24 px stroke (`tabler-*`) and filled (`tabler-*-filled`) UI icons | `oxblade-tabler` | `tabler` | 7,659 | MIT |
| 16 px outline and filled Bootstrap UI icons (used with [oxblade-adminlte](https://oss.bowerbird.si/oxblade-adminlte/)) | `oxblade-bootstrap-icons` | `bi` | 2,078 | MIT |
| 24 px stroke icons, small 286-icon core set | `oxblade-feather` | `feathericon` | 286 | MIT |
| Solid (`fas`), regular (`far`) and brand logo (`fab`) icons | `oxblade-fa` | `fas`, `far`, `fab` | 2,888 | CC BY 4.0 |

The generated Rust code in all eight crates is MIT-licensed. Check the artwork licence column before shipping: in particular, verify that `oxblade-fa`'s CC BY 4.0 attribution survives if your build or HTML minifier strips comments.

## Register Font Awesome solid, regular and brand icons

**Goal:** Add Font Awesome icons to an `Icons` registry (or Laravel's `IconsServiceProvider`) while registering only the styles your application uses.

**Setup:** Add `oxblade-icons` and `oxblade-fa`:

```toml
[dependencies]
oxblade-icons = "0.2"
oxblade-fa = "0.1"
```

Register each style module with `icon_set!`:

```rust
use oxblade_icons::{Attributes, Icons, icon_set};

fn main() -> oxblade_icons::Result<()> {
    let icons = Icons::builder()
        .set(icon_set!(oxblade_fa::solid))
        .set(icon_set!(oxblade_fa::regular))
        .set(icon_set!(oxblade_fa::brands))
        .build()?;

    let home = icons.svg("fas-house", "size-4", Attributes::new().decorative())?;
    let bell = icons.svg("far-bell", "size-4", Attributes::new().decorative())?;
    let github = icons.svg("fab-github", "size-5", Attributes::new().label("GitHub"))?;
    println!("{home}\n{bell}\n{github}");
    Ok(())
}
```

**How it works and pitfalls:**

- `oxblade-fa` does not export `NAME`, `PREFIX` or `ICONS` at the crate root; passing `icon_set!(oxblade_fa)` fails to compile. Always name `oxblade_fa::solid` (`fas`), `oxblade_fa::regular` (`far`), or `oxblade_fa::brands` (`fab`).
- In Laravel's `IconsConfig::sets`, the set names are `"fontawesome-solid"`, `"fontawesome-regular"`, and `"fontawesome-brands"` (not `"fas"`, `"far"`, `"fab"`).
- `oxblade-fa` includes Font Awesome Free only (2,002 solid, 274 regular, 612 brand keys). Pro icons and webfont files are not included.

## Combine Lucide and Lucide Lab without prefix collisions

**Goal:** Use standard Lucide icons alongside the 393 icons in `oxblade-lucide-lab` (34 of them retained from earlier archived Lab releases; see [The sets](sets.md)) without colliding on shared names such as `avocado`.

**Setup:**

```toml
[dependencies]
oxblade-icons = "0.2"
oxblade-lucide = "0.1"
oxblade-lucide-lab = "0.1"
```

Register both sets with their own prefixes:

```rust
use oxblade_icons::{Attributes, Icons, icon_set};

fn main() -> oxblade_icons::Result<()> {
    let icons = Icons::builder()
        .set(icon_set!(oxblade_lucide).class("size-4"))
        .set(icon_set!(oxblade_lucide_lab).class("size-4"))
        .build()?;

    // Distinct prefixes keep overlapping icon names separate:
    let main_avocado = icons.svg("lucide-avocado", "", Attributes::new().decorative())?;
    let lab_avocado = icons.svg("lucidelab-avocado", "", Attributes::new().decorative())?;
    assert_ne!(main_avocado.to_html(), lab_avocado.to_html());
    Ok(())
}
```

**How it works and pitfalls:**

- Lucide Lab uses the prefix `lucidelab` (no hyphen between `lucide` and `lab`), matching `mallardduck/blade-lucide-icons`. Lookups such as `lucide-map-pin` exist only in `oxblade-lucide`, while the retained Lab icons live under `lucidelab-`.

## Enable Tabler's fallback and handle pre-existing SVG classes

**Goal:** Opt in to the `tabler-section` fallback from PHP's `blade-tabler-icons` and handle the `class` attribute already present in Tabler, Bootstrap Icons and Feather SVGs.

**Setup:**

```toml
[dependencies]
oxblade-icons = "0.2"
oxblade-tabler = "0.1"
```

```rust
use oxblade_icons::{Attributes, Icons, icon_set};

fn main() -> oxblade_icons::Result<()> {
    let icons = Icons::builder()
        .set(icon_set!(oxblade_tabler).fallback("section"))
        .build()?;

    // Missing names resolve to tabler-section via svg(), icon() or <x-icon>:
    let fallback = icons.icon("tabler-missing-name")?.to_html();
    assert_eq!(fallback, icons.icon("tabler-section")?.to_html());

    // Passing a class prepends class="w-4" ahead of Tabler's source class attribute:
    let home = icons.svg("tabler-home", "w-4", Attributes::new())?.to_html();
    assert!(home.starts_with(r#"<svg class="w-4""#));
    Ok(())
}
```

**How it works and pitfalls:**

- `oxblade-tabler` does **not** enable `tabler-section` automatically; chain `.fallback("section")` when registering the set.
- Blade prefix tags (`<x-tabler-missing-name />`) never use fallbacks; use `<x-icon name="..." />` or `@svg(...)` when you want fallback resolution.
- Tabler, Bootstrap Icons and Feather SVGs already carry a `class="..."` attribute in their upstream files. `oxblade-icons` prepends your `class="..."` at the start of `<svg>`, which browsers prefer in HTML.

## Preserve third-party notices and CC BY 4.0 attribution

**Goal:** Meet the MIT, ISC and CC BY 4.0 redistribution terms when shipping a web app or binary that embeds generated icon crates.

Every registered set attaches its `Notice { title, spdx, text }` to the registry. Read deduplicated notices in Rust via `icons.notices()`, or run `cargo run -- icons:licenses` in a Laravel for Rust app with `oxblade-icons`' `laravel` feature enabled:

```rust
use oxblade_icons::{Icons, icon_set};

fn main() -> oxblade_icons::Result<()> {
    let icons = Icons::builder()
        .set(icon_set!(oxblade_lucide))
        .set(icon_set!(oxblade_fa::solid))
        .set(icon_set!(oxblade_fa::brands))
        .build()?;

    // Font Awesome's solid and brands modules share one deduplicated notice:
    for notice in icons.notices() {
        println!("== {} ({}) ==\n{}\n", notice.title, notice.spdx, notice.text);
    }
    Ok(())
}
```

**How it works and pitfalls:**

- `oxblade-fa` SVGs preserve Font Awesome's original `<!--! Font Awesome Free 7.3.1 ... -->` attribution comments inside each SVG. If your HTML minifier or CDN strips HTML comments, supply equivalent CC BY 4.0 attribution, licence link and modification notice in your application's notices page.
- Each crate also ships `NOTICE`, `LICENSES/` and `svg.sha256` inside its published package on crates.io.

## Keep binary size under control

**Goal:** Avoid embedding tens of thousands of unused SVGs in a size-sensitive binary.

All eight crates compile their entire SVG slice into the binary as static string data (`oxblade-phosphor` holds 9,072 SVGs and `oxblade-tabler` holds 7,659 SVGs). None of the crates have per-icon Cargo features.

1. **Depend only on sets you render.** Do not add unused set crates to `Cargo.toml`.
2. **For Font Awesome, register only the styles you use** (for example `oxblade_fa::solid` alone instead of all three modules) so the linker can drop unreferenced static slices when dead-code stripping or LTO is enabled.
3. **Measure your release binary** (`cargo build --release && ls -lh target/release/<binary>`) before replacing a generated crate with a custom slice.
4. **For a small fixed set of icons** (for example 15 icons in a CLI or edge worker), copy the SVG files you need into your repository along with their upstream notice and register them with `IconSet::from_static` directly in `oxblade-icons`.
