# Getting started

Add one or more generated icon set crates to a Rust project and register them with oxblade-icons.

## Install

There is no umbrella `oxblade-icon-sets` crate on crates.io; add the renderer and only the set crates your application uses:

```toml
[dependencies]
oxblade-icons = "0.4"
oxblade-heroicons = "0.1"
oxblade-lucide = "0.1"
```

All eight published crates (`oxblade-heroicons`, `oxblade-lucide`, `oxblade-lucide-lab`, `oxblade-phosphor`, `oxblade-tabler`, `oxblade-bootstrap-icons`, `oxblade-feather`, and `oxblade-fa`) are `no_std` with zero dependencies.

## Register

`icon_set!` (exported by `oxblade-icons`) takes one set crate or submodule and returns an `IconSet` with the set's name, prefix, upstream source and licence notice. Call `.set(...)` once per set:

```rust
use oxblade_icons::{Attributes, Icons, icon_set};

fn main() -> oxblade_icons::Result<()> {
    let icons = Icons::builder()
        .set(icon_set!(oxblade_heroicons))
        .set(icon_set!(oxblade_lucide))
        .build()?;

    println!("{}", icons.svg("heroicon-o-home", "size-6", Attributes::new().decorative())?);
    println!("{}", icons.svg("lucide-map-pin", "w-4", Attributes::new().decorative())?);
    Ok(())
}
```

For Font Awesome (`oxblade-fa`), register the individual style modules rather than the crate root:

```rust
use oxblade_icons::{Icons, icon_set};

let icons = Icons::builder()
    .set(icon_set!(oxblade_fa::solid))
    .set(icon_set!(oxblade_fa::regular))
    .set(icon_set!(oxblade_fa::brands))
    .build()?;
```

`icon_set!` checks `FORMAT == 1` at compile time, so a set crate and an `oxblade-icons` version whose data formats differ fail to compile instead of failing at run time.

## Use in Laravel and oxblade

Enable the `laravel` feature on `oxblade-icons`, register `BladeServiceProvider` and `IconsServiceProvider` with your chosen set crates, and render icons in `.blade.html` views using the same prefixed names:

```rust
use laravel::Application;
use oxblade_icons::{icon_set, laravel::IconsServiceProvider};
use oxblade_laravel::{BladeEngine, BladeServiceProvider};

let app = Application::configure()
    .with_providers(|providers| {
        providers.add(BladeServiceProvider::new(|_| BladeEngine::new()));
        providers.add(
            IconsServiceProvider::new()
                .set(icon_set!(oxblade_heroicons))
                .set(icon_set!(oxblade_lucide)),
        );
    })
    .create();
```

```html
<x-heroicon-o-home class="size-6" />
<x-icon name="lucide-map-pin" class="w-4" />
{{ svg('heroicon-o-home', 'size-6') }}
```

See the oxblade-icons [Blade templates](https://oss.bowerbird.si/oxblade-icons/docs/blade/) guide for all four template forms and fallback rules.

## Next

- [The sets](sets.md): name styles, key counts, prefixes, versions and licences for all eight crates.
- [Icon gallery](gallery.md): browse Heroicons and Lucide names visually.
- [Cookbook](cookbook.md): choosing a set, Font Awesome styles, Lucide Lab, third-party notices and binary size.
- [oxblade-icons guide](https://oss.bowerbird.si/oxblade-icons/docs/): classes, attributes, fallbacks, custom SVGs and the Laravel provider.
