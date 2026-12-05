use oxblade_icons::{Attributes, Icons, icon_set};

fn main() -> oxblade_icons::Result<()> {
    let icons = Icons::builder()
        .set(icon_set!(oxblade_heroicons))
        .set(icon_set!(oxblade_lucide))
        .set(icon_set!(oxblade_phosphor))
        .build()?;
    let svg = icons.svg("lucide-map-pin", "w-4", Attributes::new().decorative())?;
    println!("{svg}");
    assert!(icons.icon("heroicon-o-home")?.to_html().starts_with("<svg"));
    let duotone = icons.icon("phosphor-house-duotone")?.to_html();
    assert!(duotone.contains(r#"opacity="0.2""#));
    for (key, source) in oxblade_phosphor::ICONS {
        assert_eq!(icons.icon(&format!("phosphor-{key}"))?.to_html(), source.trim());
    }
    Ok(())
}
