use oxblade_icons::{Attributes, Icons, icon_set};

fn main() -> oxblade_icons::Result<()> {
    let icons = Icons::builder()
        .set(icon_set!(oxblade_heroicons))
        .set(icon_set!(oxblade_lucide))
        .set(icon_set!(oxblade_phosphor))
        .set(icon_set!(oxblade_tabler).fallback("section"))
        .set(icon_set!(oxblade_bootstrap_icons))
        .set(icon_set!(oxblade_feather))
        .set(icon_set!(oxblade_fa::solid))
        .set(icon_set!(oxblade_fa::regular))
        .set(icon_set!(oxblade_fa::brands))
        .set(icon_set!(oxblade_lucide_lab))
        .build()?;
    let svg = icons.svg("lucide-map-pin", "w-4", Attributes::new().decorative())?;
    println!("{svg}");
    assert!(icons.icon("heroicon-o-home")?.to_html().starts_with("<svg"));
    let duotone = icons.icon("phosphor-house-duotone")?.to_html();
    assert!(duotone.contains(r#"opacity="0.2""#));
    for (key, source) in oxblade_phosphor::ICONS {
        assert_eq!(icons.icon(&format!("phosphor-{key}"))?.to_html(), source.trim());
    }
    for (key, source) in oxblade_tabler::ICONS {
        assert_eq!(icons.icon(&format!("tabler-{key}"))?.to_html(), source.trim());
    }
    let tabler = icons.svg("tabler-home", "w-4", Attributes::new())?.to_html();
    assert!(tabler.starts_with(r#"<svg class="w-4""#));
    assert!(tabler.contains(r#"class="icon icon-tabler icons-tabler-outline icon-tabler-home""#));
    assert_eq!(
        icons.icon("tabler-no-such-icon-for-test")?.to_html(),
        icons.icon("tabler-section")?.to_html(),
    );
    for (key, source) in oxblade_bootstrap_icons::ICONS {
        assert_eq!(icons.icon(&format!("bi-{key}"))?.to_html(), source.trim());
    }
    let bootstrap = icons.svg("bi-alarm", "w-4", Attributes::new())?.to_html();
    assert!(bootstrap.starts_with(r#"<svg class="w-4""#));
    assert!(bootstrap.contains(r#"class="bi bi-alarm""#));
    assert!(icons.icon("bi-align-top")?.to_html().contains(r#"transform="matrix(1 0 0 -1 6 15)""#));
    assert!(icons.icon("bi-opencollective")?.to_html().contains(r#"fill-opacity=".4""#));
    for (key, source) in oxblade_feather::ICONS {
        assert_eq!(icons.icon(&format!("feathericon-{key}"))?.to_html(), source.trim());
    }
    assert!(!icons.has("feathericon-table"));
    for (prefix, sources) in [
        ("fas", oxblade_fa::solid::ICONS),
        ("far", oxblade_fa::regular::ICONS),
        ("fab", oxblade_fa::brands::ICONS),
    ] {
        for (key, source) in sources {
            assert_eq!(icons.icon(&format!("{prefix}-{key}"))?.to_html(), source.trim());
        }
    }
    let brand = icons.svg("fab-github", "w-4", Attributes::new())?.to_html();
    assert!(brand.contains("<!--! Font Awesome Free 7.3.1"));
    assert_eq!(icons.notices().filter(|n| n.title == oxblade_fa::SOURCE).count(), 1);
    for (key, source) in oxblade_lucide_lab::ICONS {
        assert_eq!(icons.icon(&format!("lucidelab-{key}"))?.to_html(), source.trim());
    }
    assert!(icons.has("lucide-map-pin"));
    assert!(!icons.has("lucidelab-map-pin"));
    assert_ne!(
        icons.icon("lucide-avocado")?.to_html(),
        icons.icon("lucidelab-avocado")?.to_html(),
    );
    Ok(())
}
