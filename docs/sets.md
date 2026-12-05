# The sets

This page lists each icon set crate with its source version, icon count, name style and licence terms.

To preview vetted glyphs from both sets and copy exact Blade icon names, see the [Icon gallery](gallery.md).

## Heroicons: `oxblade-heroicons`

| | |
| --- | --- |
| Crate | [oxblade-heroicons](https://crates.io/crates/oxblade-heroicons) |
| Icons | 1,288 |
| Source | [blade-ui-kit/blade-heroicons](https://github.com/driesvints/blade-heroicons) 2.7.0 |
| Artwork | [Heroicons](https://github.com/tailwindlabs/heroicons) 2.2.0 |
| Prefix | `heroicon` |
| Artwork licence | MIT |
| Crate licence | MIT |

Icons come in up to four styles, as in blade-heroicons: `heroicon-o-*` (outline, 24 px), `heroicon-s-*`
(solid, 24 px), `heroicon-m-*` (mini, 20 px) and `heroicon-c-*` (micro, 16 px). For example
`heroicon-o-home`, `heroicon-s-home`, `heroicon-m-home` and `heroicon-c-home`. The micro style has 316
icons; the other three have 324 each.

## Lucide: `oxblade-lucide`

| | |
| --- | --- |
| Crate | [oxblade-lucide](https://crates.io/crates/oxblade-lucide) |
| Icons | 2,283 |
| Source | [mallardduck/blade-lucide-icons](https://github.com/mallardduck/blade-lucide-icons) 2.0.38 |
| Artwork | [Lucide](https://github.com/lucide-icons/lucide) 1.66.0 |
| Prefix | `lucide` |
| Artwork licence | ISC; MIT for the icons derived from [Feather](https://github.com/feathericons/feather) |
| Crate licence | `MIT AND ISC` |

Names match blade-lucide-icons, for example `lucide-map-pin` and `lucide-circle-help`. The set includes
the names blade-lucide-icons keeps for older Lucide icons. Lucide Lab icons are not included.

## Phosphor: `oxblade-phosphor`

| | |
| --- | --- |
| Icons | 9,072 |
| Source | [codeat3/blade-phosphor-icons](https://github.com/codeat3/blade-phosphor-icons) 2.4.0 |
| Artwork | [Phosphor](https://github.com/phosphor-icons/core) 2.1.1 |
| Prefix | `phosphor` |
| Artwork licence | MIT |
| Crate licence | MIT |

Icons come in six weights. Regular has no suffix, as in `phosphor-house`. The other styles use
`phosphor-house-thin`, `phosphor-house-light`, `phosphor-house-bold`, `phosphor-house-fill` and
`phosphor-house-duotone`. Each weight has 1,512 icons. Duotone artwork preserves the opacity values
in the source SVG.

## Licences and notices

Each crate packages:

- `NOTICE`: the pinned source, the artwork's original licence notice and the PHP package's licence
  notice. For Lucide it also lists the icons derived from Feather, with Feather's MIT notice.
- `LICENSES/`: the licence texts, one file per licence, plus the PHP package's licence.
- `svg.sha256`: the SHA-256 of every SVG file.

The Rust code that the generator writes is MIT. The artwork keeps its own terms. If you redistribute
the artwork, for example in a binary or a web page you ship, include the full notices even for icons
used under alternate names.

At run time, oxblade-icons exposes the same text: `Icons::notices()` returns each registered set's
notice, and `IconSet::provenance()` returns its source line, for example
`mallardduck/blade-lucide-icons 2.0.38 (Lucide 1.66.0)`.

## Versions

Each crate has its own version and changelog entry. A new upstream release of one set changes only that
crate. A crate's version changes when its icons, names or notices change; see the
[versioning rules](https://github.com/bowerbird-si/package-kit/blob/main/STANDARDS.md) in the package
standards.
