use oxblade_icons::{Attributes, Icons, icon_set};

fn main() -> oxblade_icons::Result<()> {
    let icons = Icons::builder()
        .set(icon_set!(oxblade_heroicons))
        .set(icon_set!(oxblade_lucide))
        .build()?;
    let svg = icons.svg("lucide-map-pin", "w-4", Attributes::new().decorative())?;
    println!("{svg}");
    assert!(icons.icon("heroicon-o-home")?.to_html().starts_with("<svg"));
    Ok(())
}
