# Oxblade icon sets

This repository publishes independently versioned Rust data crates. A consumer picks a set by
adding its crate as a dependency. A crate can expose separate sets for different prefixes, as
`oxblade-fa` does. Each crate has no dependencies, no build script and no runtime file reads.
The core renderer is a separate package.

## Sources

`sets.toml` records a PHP package release, its full Git commit and archive SHA-256, ordered asset
roots, expected count, artwork source, asset licences, and the original artwork and wrapper
licence hashes. Heroicons comes from the PHP wrapper's single root. `oxblade-lucide` only
includes the main icon directory. `oxblade-lucide-lab` ships the Lab directory separately under
the PHP package's `lucidelab` prefix.

The generator refuses unexpected hashes, counts or asset markup. It processes SVG from the
reviewed input archives, reads no archive member through a link, never extracts an archive
to the filesystem, and validates before writing. It copies allowed SVG files byte for byte,
including line endings. If several roots contain the same key, the first root wins, as in PHP.

## Data contract

`FORMAT = 1` identifies the public representation. `NAME` and `PREFIX` identify the set.
`ICONS` is a static slice of sorted relative lookup keys and SVG strings. Slash-separated
keys represent subfolders and omit the `.svg` extension. `SOURCE`, `LICENSE` and `NOTICE`
describe the source and legal terms. The per-crate `svg.sha256` records the raw asset hashes.

A crate includes the complete upstream notices. No re-license or optimization is done.
A source update that changes copying rights is reviewed before the pin is changed.
