# oxblade-icon-sets

Use independently versioned Rust crates to render SVGs from pinned Blade icon sets with oxblade-icons.

Each crate holds the SVG files of one pinned PHP icon package release, copied byte for byte, with the
upstream licence notices. [oxblade-icons](https://oss.bowerbird.si/oxblade-icons/) renders them in plain Rust,
[oxblade](https://oss.bowerbird.si/oxblade/) templates, or Laravel for Rust; these crates only provide the data.

Install only the set crates you need with Cargo. Each crate has its own version.

## Start

| If you want to… | Read |
| --- | --- |
| Add a set crate and render a first icon | [Getting started](getting-started.md) |

## Reference

| If you want to… | Read |
| --- | --- |
| Preview Heroicons and Lucide glyphs and copy Blade icon names | [Icon gallery](gallery.md) |
| Find icon names, counts, prefixes, versions and licences for all eight sets | [The sets](sets.md) |

## Cookbook

| If you want to… | Read |
| --- | --- |
| Choose a set, register Font Awesome styles, handle notices and manage binary size | [Cookbook](cookbook.md) |

## Maintenance and troubleshooting

| If you want to… | Read |
| --- | --- |
| Understand how the crates are generated and verified from pinned releases | [Generating the sets](generating.md) |
| Fix compile errors, missing aliases, duplicate classes and generator issues | [Troubleshooting](troubleshooting.md) |
