# The sets

This page lists each icon set crate with its source version, icon count, name style and licence terms.

To preview Heroicons and Lucide glyphs and copy exact Blade icon names, see the [Icon gallery](gallery.md).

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
the names blade-lucide-icons keeps for older Lucide icons. Lucide Lab icons are available separately in [the Lab crate](#lucide-lab-oxblade-lucide-lab).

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

## Tabler: `oxblade-tabler`

| | |
| --- | --- |
| Icons | 7,659 |
| Source | [secondnetwork/blade-tabler-icons](https://github.com/secondnetwork/blade-tabler-icons) v3.54.0 |
| Artwork | [Tabler Icons](https://github.com/tabler/tabler-icons) 3.54.0, plus retained legacy files |
| Prefix | `tabler` |
| Artwork licence | MIT |
| Crate licence | MIT |

Outline icons normally have no weight suffix, as in `tabler-home`. The two filled names
`tabler-home-f` and `tabler-home-filled` resolve to identical artwork. Some outlines end in
`-f` because F is part of the name, as in `tabler-letter-f`. The crate has 7,659 lookup keys,
including filled aliases and 22 legacy files retained by the PHP set.

PHP's default fallback is `tabler-section`. The Rust set does not enable it by default. To match
the PHP helper's fallback, configure the set before registering it:

```rust
let set = oxblade_icons::icon_set!(oxblade_tabler).fallback("section");
```

Per-set Blade tags still require an exact icon name. The SVGs already carry Tabler's CSS classes.
As in PHP, passing a custom class puts a second `class` attribute before the source one. Inline
HTML uses the first, but the result is not valid standalone XML.

## Bootstrap Icons: `oxblade-bootstrap-icons`

| | |
| --- | --- |
| Icons | 2,078 |
| Source | [davidhsianturi/blade-bootstrap-icons](https://github.com/davidhsianturi/blade-bootstrap-icons) v2.2.0 |
| Artwork | [Bootstrap Icons](https://github.com/twbs/icons) 1.13.1 |
| Prefix | `bi` |
| Artwork licence | MIT |
| Crate licence | MIT |

Names match blade-bootstrap-icons, including `bi-alarm` and `bi-alarm-fill`. The two variants
are separate 16 px SVGs. Bootstrap Icons, like Tabler, embed CSS classes in the SVG source.
When passing a custom class, use the inline HTML rendering behavior described above.

## Feather: `oxblade-feather`

| | |
| --- | --- |
| Icons | 286 |
| Source | [brunocfalcao/blade-feather-icons](https://github.com/brunocfalcao/blade-feather-icons) v6.0.4 |
| Artwork | [Feather](https://github.com/feathericons/feather) 4.29.2 |
| Prefix | `feathericon` |
| Artwork licence | MIT |
| Crate licence | MIT |

Names match the PHP set's default prefix, for example `feathericon-home`. The PHP release doesn't
ship Feather's `table` icon, so the crate omits it too. Source SVGs carry their own CSS classes and
handle custom classes [the same way as Tabler](#tabler-oxblade-tabler).
For a custom prefix, register the table using
[`IconSet::from_static`](https://docs.rs/oxblade-icons/0.5.0/oxblade_icons/struct.IconSet.html#method.from_static).

## Free solid, regular and brand icons: `oxblade-fa`

| | |
| --- | --- |
| Icons | 2,888 (2,002 solid, 274 regular, 612 brands) |
| Source | [owenvoke/blade-fontawesome](https://github.com/owenvoke/blade-fontawesome) v3.3.1 |
| Artwork | [Font Awesome Free](https://github.com/FortAwesome/Font-Awesome) 7.3.1 by Fonticons, Inc., plus five legacy files |
| Prefixes | `fas` (solid), `far` (regular), `fab` (brands) |
| Artwork licence | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Crate licence | `MIT AND CC-BY-4.0` |

Register the styles you need with `icon_set!(oxblade_fa::solid)`, `icon_set!(oxblade_fa::regular)`
and `icon_set!(oxblade_fa::brands)`. Names match the PHP wrapper, for example `fas-house`,
`far-bell` and `fab-github`. The crate has no Pro icons or font files.

The PHP package adds `fill="currentColor"` to the upstream SVG root. It also retains five icons removed from the current
artwork release. The crate copies the PHP files without changes and preserves their original
attribution comments. See [NOTICE](../crates/oxblade-fa/NOTICE) for the five legacy files and full
credits. When redistributing the SVGs, retain the comments and notices. If your build removes comments,
for example when minifying or rasterizing, include credit and the licence link in your own notices and
indicate any changes you made:

> Icons from [Font Awesome Free](https://fontawesome.com/) by Fonticons, Inc., licensed under
> [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The blade-fontawesome wrapper added
> `fill="currentColor"` to the SVG root. See the [full upstream notices](../crates/oxblade-fa/NOTICE).

Brand icons are trademarks of their respective owners. Font Awesome asks that they be used only to
represent the company, product or service they refer to.

## Lucide Lab: `oxblade-lucide-lab`

| | |
| --- | --- |
| Icons | 393 |
| Source | [mallardduck/blade-lucide-icons](https://github.com/mallardduck/blade-lucide-icons) 2.0.58 |
| Artwork | [Lucide Lab](https://github.com/lucide-icons/lucide/tree/63ca41480af7e4a76d8d3484b9f61fcf96d90f9a/packages/lab) 0.2.0, plus names retained by the PHP set |
| Prefix | `lucidelab` |
| Artwork licence | ISC |
| Crate licence | `MIT AND ISC` |

Register with `icon_set!(oxblade_lucide_lab)`. Names use the PHP prefix without an extra hyphen,
for example `lucidelab-airplane-small`. This crate copies only the PHP release's Lab directory.
It also retains 34 earlier Lab icons. Some now share names with core icons but have different
artwork, such as `lucidelab-avocado`. You can register it alongside `oxblade-lucide` without changing
the existing `lucide-` names. The notice includes the archived Lucide Lab repository's ISC terms
for the retained artwork.

## Licences and notices

Each crate packages:

- `NOTICE`: the pinned source, the artwork's original licence notice and the PHP package's licence
  notice. For Lucide it also lists the icons derived from Feather, with Feather's MIT notice.
- `LICENSES/`: the SPDX licence texts (one file per SPDX ID); full upstream artwork and PHP wrapper notices are in `NOTICE`.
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
