# oxblade-icon-sets

<!-- kit:badges -->
[![CI](https://img.shields.io/github/actions/workflow/status/bowerbird-si/oxblade-icon-sets/ci.yml?branch=main&style=flat&logo=githubactions&logoColor=white&label=CI)](https://github.com/bowerbird-si/oxblade-icon-sets/actions/workflows/ci.yml) [![status: alpha](https://img.shields.io/badge/status-alpha-orange?style=flat)](#status-and-licence) [![crates.io](https://img.shields.io/crates/v/oxblade-bootstrap-icons?style=flat&logo=rust&label=crates.io)](https://crates.io/crates/oxblade-bootstrap-icons) [![docs.rs](https://img.shields.io/docsrs/oxblade-bootstrap-icons?style=flat&logo=docsdotrs&label=docs.rs)](https://docs.rs/oxblade-bootstrap-icons) [![MSRV 1.99](https://img.shields.io/badge/MSRV-1.99-blue?style=flat&logo=rust)](#compatibility) [![unsafe forbidden](https://img.shields.io/badge/unsafe-forbidden-brightgreen?style=flat&logo=rust)](https://github.com/bowerbird-si/oxblade-icon-sets/blob/main/crates/oxblade-bootstrap-icons/src/lib.rs) [![Discord](https://img.shields.io/badge/community-Discord-5865F2?style=flat&logo=discord)](https://bowerbird.si/community)
<!-- /kit:badges -->

Generated SVG icon sets for oxblade.

Each set is its own data crate: the original SVG files from a pinned release of the PHP icon package,
copied byte for byte, plus their licence notices. Register a set with
[oxblade-icons](https://github.com/bowerbird-si/oxblade-icons) and render it from Rust or oxblade
templates with the same names as in PHP, such as `heroicon-o-home`, `lucide-map-pin` and `phosphor-house-bold`.

| Crate | Icons | Source | Prefix | Artwork licence |
| --- | --- | --- | --- | --- |
| `oxblade-heroicons` | 1,288 | [blade-ui-kit/blade-heroicons](https://github.com/driesvints/blade-heroicons) 2.7.0, Heroicons 2.2.0 | `heroicon` | MIT |
| `oxblade-lucide` | 2,283 | [mallardduck/blade-lucide-icons](https://github.com/mallardduck/blade-lucide-icons) 2.0.38, Lucide 1.66.0 | `lucide` | ISC, with MIT for icons derived from Feather |
| `oxblade-lucide-lab` | 393 | [mallardduck/blade-lucide-icons](https://github.com/mallardduck/blade-lucide-icons) 2.0.58, Lab directory | `lucidelab` | ISC |
| `oxblade-phosphor` | 9,072 | [codeat3/blade-phosphor-icons](https://github.com/codeat3/blade-phosphor-icons) 2.4.0, Phosphor 2.1.1 | `phosphor` | MIT |
| `oxblade-tabler` | 7,659 | [secondnetwork/blade-tabler-icons](https://github.com/secondnetwork/blade-tabler-icons) v3.54.0, Tabler Icons 3.54.0 and legacy files | `tabler` | MIT |
| `oxblade-bootstrap-icons` | 2,078 | [davidhsianturi/blade-bootstrap-icons](https://github.com/davidhsianturi/blade-bootstrap-icons) v2.2.0, Bootstrap Icons 1.13.1 | `bi` | MIT |
| `oxblade-feather` | 286 | [brunocfalcao/blade-feather-icons](https://github.com/brunocfalcao/blade-feather-icons) v6.0.4, Feather 4.29.2 | `feathericon` | MIT |
| `oxblade-fa` | 2,888 | [owenvoke/blade-fontawesome](https://github.com/owenvoke/blade-fontawesome) v3.3.1, Font Awesome Free 7.3.1 and five legacy files | `fas`, `far`, `fab` | CC BY 4.0 |

The crates are versioned independently, so updating one set doesn't touch the others. They have no
dependencies, no build script and no runtime file reads.

**Status:** alpha.

## Quick start

```toml
[dependencies]
oxblade-icons = "0.8"
oxblade-lucide = "0.1"
```

```rust
use oxblade_icons::{Attributes, Icons, icon_set};

fn main() -> oxblade_icons::Result<()> {
    let icons = Icons::builder().set(icon_set!(oxblade_lucide)).build()?;
    let svg = icons.svg("lucide-map-pin", "w-4", Attributes::new().decorative())?;
    println!("{svg}");
    Ok(())
}
```

It prints Lucide's `map-pin` SVG with `aria-hidden="true" class="w-4"` added to the `<svg>` tag.
`icon_set!` takes one set per call. Add `.set(icon_set!(oxblade_heroicons))` for a second set.
The `oxblade-fa` crate exposes one set per style.
CI builds and runs a [standalone consumer](examples/consumer) with the set crates and a pinned renderer.

## Installation and configuration

Add only the crates you use. Rendering, defaults, fallbacks and the Blade integration belong to
oxblade-icons; see [its guide](https://github.com/bowerbird-si/oxblade-icons/blob/main/docs/index.md).
This repository's [guide](docs/index.md) covers the sets themselves: names, licences and how the crates
are generated.

## Compatibility

<!-- kit:compatibility -->
| Crate | Framework | Lowest supported | Latest tested | MSRV |
| --- | --- | --- | --- | --- |
| `oxblade-bootstrap-icons` | none | — | — | 1.99 |
| `oxblade-fa` | none | — | — | 1.99 |
| `oxblade-feather` | none | — | — | 1.99 |
| `oxblade-heroicons` | none | — | — | 1.99 |
| `oxblade-lucide` | none | — | — | 1.99 |
| `oxblade-lucide-lab` | none | — | — | 1.99 |
| `oxblade-phosphor` | none | — | — | 1.99 |
| `oxblade-tabler` | none | — | — | 1.99 |
<!-- /kit:compatibility -->

The set crates are `no_std` and export data format 1, which oxblade-icons' `icon_set!` checks at
compile time.

<!-- kit:counts -->
0 tests (counted by `kit readme`)
<!-- /kit:counts -->

<!-- kit:related -->
## Related packages

- [`oxblade-icons`](https://github.com/bowerbird-si/oxblade-icons) ([docs](https://oss.bowerbird.si/oxblade-icons/)): inline SVG icon renderer and Blade directives for these icon sets.
- [`oxblade`](https://github.com/bowerbird-si/oxblade) ([docs](https://oss.bowerbird.si/oxblade/)): core Blade template engine for Rust and Laravel for Rust.
<!-- /kit:related -->

## Contributing

Issues and pull requests are welcome, of any size: bug reports, failing test cases, docs fixes, new
features. Contributions written with AI coding agents are welcome too; please say what you checked. Run
`scripts/kit ci` before opening a pull request, and see [CONTRIBUTING.md](CONTRIBUTING.md). If you aren't
sure, open an issue first.

## Credits

- [Feather](https://github.com/feathericons/feather), MIT, through
  [brunocfalcao/blade-feather-icons](https://github.com/brunocfalcao/blade-feather-icons) (MIT).
- [Font Awesome Free](https://github.com/FortAwesome/Font-Awesome) by Fonticons, Inc., CC BY 4.0
  for the icons, through [owenvoke/blade-fontawesome](https://github.com/owenvoke/blade-fontawesome) (MIT).
- [Bootstrap Icons](https://github.com/twbs/icons), MIT, through
  [davidhsianturi/blade-bootstrap-icons](https://github.com/davidhsianturi/blade-bootstrap-icons) (MIT).
- [Tabler Icons](https://github.com/tabler/tabler-icons), MIT, through
  [secondnetwork/blade-tabler-icons](https://github.com/secondnetwork/blade-tabler-icons) (MIT).
- [Phosphor](https://github.com/phosphor-icons/core) by Phosphor Icons, MIT, through
  [codeat3/blade-phosphor-icons](https://github.com/codeat3/blade-phosphor-icons) (MIT).
- [Heroicons](https://github.com/tailwindlabs/heroicons) by Tailwind Labs, MIT, through
  [blade-ui-kit/blade-heroicons](https://github.com/driesvints/blade-heroicons) (MIT).
- [Lucide](https://github.com/lucide-icons/lucide), ISC, through
  [mallardduck/blade-lucide-icons](https://github.com/mallardduck/blade-lucide-icons) (MIT). Some Lucide
  icons derive from [Feather](https://github.com/feathericons/feather), MIT; the list is in the notice.

Each crate packages the full notices in its `NOTICE` file and the licence texts in `LICENSES/`:
[oxblade-heroicons](crates/oxblade-heroicons/NOTICE), [oxblade-lucide](crates/oxblade-lucide/NOTICE)
[oxblade-phosphor](crates/oxblade-phosphor/NOTICE) [oxblade-tabler](crates/oxblade-tabler/NOTICE),
[oxblade-bootstrap-icons](crates/oxblade-bootstrap-icons/NOTICE) [oxblade-feather](crates/oxblade-feather/NOTICE) [oxblade-fa](crates/oxblade-fa/NOTICE) and [oxblade-lucide-lab](crates/oxblade-lucide-lab/NOTICE).
Include them when you redistribute the artwork. The generated Rust code is MIT.

## Status and licence

Maintenance status: active. The Rust code is MIT, see [LICENSE](LICENSE). The artwork keeps its own
terms. Consult each crate's full notice when redistributing icons, including when using alternate
names.
