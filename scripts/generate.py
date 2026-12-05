#!/usr/bin/env python3
"""Generate reviewed SVG data crates from pinned PHP releases."""
import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import tarfile
import tomllib
import urllib.request
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TAG_NS = "{http://www.w3.org/2000/svg}"
TAGS = {"svg", "circle", "ellipse", "g", "line", "path", "polygon", "polyline", "rect"}
ATTRIBUTES = {
    "aria-hidden", "class", "clip-rule", "cx", "cy", "d", "data-slot", "fill", "fill-opacity", "fill-rule",
    "height", "opacity", "points", "r", "rx", "ry", "stroke", "stroke-linecap", "stroke-linejoin",
    "stroke-width", "transform", "viewBox", "width", "x", "x1", "x2", "y", "y1", "y2",
}
KEY = re.compile(r"[a-z0-9][a-z0-9_-]*(/[a-z0-9][a-z0-9_-]*)*")
LIMIT = 25_000_000


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked(data, expected, description):
    if sha(data) != expected:
        raise ValueError(f"{description}: SHA-256 differs from reviewed source")
    return data


def download(url, cached=None):
    if cached is not None:
        data = cached.read_bytes()
    else:
        with urllib.request.urlopen(url, timeout=30) as response:
            data = response.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError(f"{url}: download exceeds size limit")
    return data


def validate_svg(key, data, attribution_comments=()):
    text = data.decode("utf-8")
    without_credit = text
    if attribution_comments:
        # Permit one exact comment and no other declarations. Parse the original
        # text with comments retained to validate that credit's position.
        start = text.find("<!--")
        end = text.find("-->", start + 4) + 3 if start >= 0 else 0
        if start < 0 or end <= start or text[start:end] not in attribution_comments:
            raise ValueError(f"{key}: missing or unrecognised attribution comment")
        without_credit = text[:start] + text[end:]
    if "<!" in without_credit or "<?" in without_credit:
        raise ValueError(f"{key}: declarations, comments and processing instructions are not allowed")
    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True)) if attribution_comments else None
    root = ET.fromstring(text, parser=parser)
    if root.tag != TAG_NS + "svg":
        raise ValueError(f"{key}: missing an SVG root")
    if attribution_comments:
        if (not len(root) or root[0].tag is not ET.Comment
                or (root.text or "").strip() or (root[0].tail or "").strip()):
            raise ValueError(f"{key}: attribution comment must be the SVG root's first child")
        root.remove(root[0])  # Validate the remaining artwork. Never rewrite the source bytes.
    for node in root.iter():
        if not node.tag.startswith(TAG_NS) or node.tag.removeprefix(TAG_NS) not in TAGS:
            raise ValueError(f"{key}: unexpected element {node.tag!r}")
        if (node.text or "").strip() or (node.tail or "").strip():
            raise ValueError(f"{key}: unexpected character data")
        for name, value in node.attrib.items():
            strict = name in {"fill", "stroke", "clip-rule", "fill-rule", "stroke-linejoin", "stroke-linecap",
                              "aria-hidden", "data-slot"}
            pattern = r"[-#a-zA-Z0-9]+" if strict else r"[0-9a-zA-Z+. ,%\-\s]+"
            if name == "class":
                # Preserve simple upstream CSS class names, not CSS declarations.
                pattern = r"[a-zA-Z0-9_-]+(?: [a-zA-Z0-9_-]+)*"
            elif name in {"opacity", "fill-opacity"}:
                # Shipped alpha values are unitless and in [0, 1].
                pattern = r"(?:0(?:\.[0-9]+)?|1(?:\.0+)?|\.[0-9]+)"
            elif name == "transform":
                # Bootstrap's transformed path uses one matrix of six decimal numbers.
                number = r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)"
                pattern = rf"matrix\({number}(?: {number}){{5}}\)"
            if name not in ATTRIBUTES or not re.fullmatch(pattern, value):
                raise ValueError(f"{key}: unexpected attribute or value for {name!r}")


def load(name, spec, cache):
    commit = spec["commit"]
    archive = checked(
        download(f"https://codeload.github.com/{spec['repo']}/tar.gz/{commit}",
                 cache / f"{spec['package'].split('/')[-1]}-{spec['tag']}.tar.gz" if cache else None),
        spec["archive_sha256"], spec["package"],
    )
    artwork_license = spec.get("artwork_license", "LICENSE")
    artwork = checked(
        download(f"https://raw.githubusercontent.com/{spec['artwork_repo']}/{spec['artwork_commit']}/{artwork_license}",
                 cache / f"{name}-LICENSE" if cache else None),
        spec["artwork_sha256"], spec["artwork_repo"],
    )
    allowed = {"MIT", "ISC", "CC0-1.0", "CC-BY-4.0", "OFL-1.1"}
    ids = spec["licenses"]
    if not ids or len(ids) != len(set(ids)) or not set(ids) <= allowed:
        raise ValueError(f"{name}: unsupported or duplicate licence")
    attribution = spec.get("attribution_comments", [])
    if ((set(ids) & {"CC-BY-4.0", "OFL-1.1"} or attribution)
            and not (name == "fa" and ids == ["CC-BY-4.0"] and attribution)):
        raise ValueError(f"{name}: add reviewed set-specific attribution handling before generating")
    files = {}
    seen = set()
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as tree:
        for member in tree:
            parts = PurePosixPath(member.name).parts
            if len(parts) < 2:
                continue
            if member.name.startswith("/") or ".." in parts:
                raise ValueError(f"{member.name}: unsafe archive path")
            rel = "/".join(parts[1:])
            if rel in seen:
                raise ValueError(f"{rel}: duplicate archive path")
            seen.add(rel)
            if member.isdir():
                continue
            if (not member.isfile()) or member.size > LIMIT:
                raise ValueError(f"{rel}: unsupported archive entry")
            if rel == spec["wrapper_license"] or (
                    rel.endswith(".svg") and any(rel.startswith(root + "/") for root in spec["roots"])):
                source = tree.extractfile(member)
                if source is None:
                    raise ValueError(f"{rel}: could not read archive member")
                files[rel] = source.read()
    wrapper = checked(files[spec["wrapper_license"]], spec["wrapper_sha256"], spec["package"] + " licence")
    icons = {}
    for root in spec["roots"]:  # PHP uses the first path containing the matching icon
        prefix = root + "/"
        for path, data in files.items():
            if not path.startswith(prefix) or not path.endswith(".svg"):
                continue
            key = path.removeprefix(prefix).removesuffix(".svg")
            if not KEY.fullmatch(key):
                raise ValueError(f"{path}: invalid icon name")
            validate_svg(key, data, attribution)
            icons.setdefault(key, data)
    if len(icons) != spec["count"]:
        raise ValueError(f"{name}: expected {spec['count']} icons, got {len(icons)}")
    return icons, artwork, wrapper


def output_path(base, relative):
    """Refuse to read or update generated output through a symlink."""
    path = base
    for part in Path(relative).parts:
        if part in {"..", "/"}:
            raise ValueError(f"{relative}: unsafe output path")
        path = path / part
        if path.is_symlink():
            raise ValueError(f"{path}: symlinked output path")
    return path


def grouped_rust(spec, icons, provenance, expression):
    crate = spec["crate"].replace("-", "_")
    root = [
        f"//! {spec['description']}.",
        "//!",
        f"//! SVG data from {provenance}. Register styles independently.",
        "#![no_std]",
        "#![forbid(unsafe_code)]",
        "",
        "/// Version of the generated icon data format.",
        "///",
        "/// ```",
        f"/// assert_eq!({crate}::FORMAT, 1);",
        "/// ```",
        "pub const FORMAT: u32 = 1;",
        "/// Pinned PHP package and artwork versions.",
        "///",
        "/// ```",
        f"/// assert!({crate}::SOURCE.contains({json.dumps(spec['package'])}));",
        "/// ```",
        f"pub const SOURCE: &str = {json.dumps(provenance)};",
        "/// SPDX terms applying to this crate.",
        "///",
        "/// ```",
        f"/// assert_eq!({crate}::LICENSE, {json.dumps(expression)});",
        "/// ```",
        f"pub const LICENSE: &str = {json.dumps(expression)};",
        "/// Combined upstream notices, shared by every style.",
        "///",
        "/// ```",
        f'/// assert!({crate}::NOTICE.contains("Original artwork notice:"));',
        "/// ```",
        'pub const NOTICE: &str = include_str!("../NOTICE");',
    ]
    modules = {}
    used = set()
    prefixes = set()
    names = set()
    for group in spec["parts"]:
        name, prefix, module = (group[k] for k in ("name", "prefix", "module"))
        if (not re.fullmatch(r"[a-z][a-z0-9_]*", module)
                or not re.fullmatch(r"[a-z][a-z0-9-]*", name)
                or not re.fullmatch(r"[a-z][a-z0-9]*", prefix)
                or f"src/{module}.rs" in modules or prefix in prefixes or name in names):
            raise ValueError(f"{name}: invalid or duplicate style")
        prefixes.add(prefix)
        names.add(name)
        paths = sorted(key for key in icons if key.startswith(module + "/"))
        keys = [path.removeprefix(module + "/") for path in paths]
        example = group["rustdoc_example"]
        if len(keys) != group["count"] or example not in keys or any("/" in key for key in keys):
            raise ValueError(f"{module}: unexpected keys, count or missing Rustdoc example")
        used.update(paths)
        api = f"{crate}::{module}"
        root.extend([
            "",
            f"/// The {module} icons, with the `{prefix}-` prefix.",
            "///",
            "/// ```",
            f"/// assert_eq!({api}::PREFIX, {json.dumps(prefix)});",
            "/// ```",
            f"pub mod {module};",
        ])
        code = [
            "pub use super::{FORMAT, LICENSE, NOTICE, SOURCE};",
            "",
            "/// Registry set name, matching the PHP package.",
            "///",
            "/// ```",
            f"/// assert_eq!({api}::NAME, {json.dumps(name)});",
            "/// ```",
            f"pub const NAME: &str = {json.dumps(name)};",
            "/// Prefix for Blade Icons lookup and components.",
            "///",
            "/// ```",
            f"/// assert_eq!({api}::PREFIX, {json.dumps(prefix)});",
            "/// ```",
            f"pub const PREFIX: &str = {json.dumps(prefix)};",
            "/// Sorted relative icon lookup keys and the original SVG text.",
            "///",
            "/// ```",
            f"/// let icon = {api}::ICONS.iter().find(|(key, _)| *key == {json.dumps(example)});",
            '/// assert!(icon.is_some_and(|(_, svg)| svg.starts_with("<svg")));',
            "/// ```",
            "#[rustfmt::skip]",
            "pub static ICONS: &[(&str, &str)] = &["]
        code.extend(f'    ("{key}", include_str!("../svg/{path}.svg")),' for key, path in zip(keys, paths))
        code.append("];")
        modules[f"src/{module}.rs"] = ("\n".join(code) + "\n").encode()
    if used != set(icons):
        raise ValueError("unregistered icon style directory")
    modules["src/lib.rs"] = ("\n".join(root) + "\n").encode()
    return modules


def generate(name, spec, cache):
    icons, artwork, wrapper = load(name, spec, cache)
    crate = spec["crate"]
    if not re.fullmatch(r"oxblade-[a-z0-9][a-z0-9-]*", crate):
        raise ValueError(f"{crate!r}: invalid output crate name")
    dest = output_path(ROOT, f"crates/{crate}")
    manifest = output_path(dest, "Cargo.toml")
    version = tomllib.loads(manifest.read_text())["package"]["version"] if manifest.is_file() else "0.1.0"
    ids = spec["licenses"]
    expression = " AND ".join(["MIT", *sorted(set(ids) - {"MIT"})])
    provenance = f"{spec['package']} {spec['tag']} ({spec['artwork']})"
    ls = ", ".join(json.dumps(i) for i in ids)
    rights = (("The Lucide artwork carries ISC and the Feather-derived artwork carries MIT. "
               "Consult the complete NOTICE when redistributing, including icons used under alternate names.")
              if name == "lucide" else "The artwork is ISC." if ids == ["ISC"] else "The artwork is MIT.")
    feather = "Feather: https://github.com/feathericons/feather\n" if name == "lucide" else ""
    build = spec.get("artwork_build")
    artwork_notes = spec.get("artwork_notes")
    build_notice = f"Artwork distribution: {build}\n" if build else ""
    extra_notice = f"{artwork_notes}\n" if artwork_notes else ""
    readme_notes = f"{artwork_notes}\n\n" if artwork_notes else ""
    retained_source = ""
    retained_notice = b""
    retained = spec.get("retained_artwork")
    if retained:
        repo, commit = retained["repo"], retained["commit"]
        retained_source = f"Retained artwork: https://github.com/{repo}/tree/{commit}\n"
        retained_notice = checked(download(
            f"https://raw.githubusercontent.com/{repo}/{commit}/LICENSE",
            cache / f"{name}-retained-LICENSE" if cache else None,
        ), retained["sha256"], "retained artwork licence")
    retained_section = (b"\n\nRetained artwork notice:\n" + retained_notice) if retained_notice else b""
    description = spec.get("description", f"SVG icons from {spec['artwork']} for oxblade.")
    grouped = "parts" in spec
    how_to = (", ".join(f"`icon_set!({crate.replace('-', '_')}::{part['module']})` (`{part['prefix']}-`)"
                        for part in spec["parts"]) if grouped else
              f"`icon_set!({crate.replace('-', '_')})` and use the `{spec['prefix']}-` prefix in oxblade-icons")
    lead = f"{description}.\n\n" if grouped else ""
    if name == "fa":
        rights = ("The SVG artwork is CC BY 4.0, by Fonticons, Inc. Keep the attribution comments. "
                  "If your build removes them, provide the credit and licence link in your own notices. "
                  "Brand icons are trademarks of their respective owners.")
    cargo = f'''[package]
name = "{crate}"
version = "{version}"
description = {json.dumps(description)}
documentation = "https://docs.rs/{crate}"
readme = "README.md"
keywords = ["svg", "icons", "{name}", "oxblade"]
categories = ["no-std", "web-programming"]
include = ["src/**", "svg/**", "LICENSE", "LICENSES/**", "NOTICE", "README.md", "CHANGELOG.md", "svg.sha256", "Cargo.toml"]
license = "{expression}"
edition.workspace = true
rust-version.workspace = true
repository.workspace = true
homepage.workspace = true
authors.workspace = true

[package.metadata.kit-icon-data]
licenses = [{ls}]

[lints]
workspace = true
'''
    files = {
        "Cargo.toml": cargo.encode(),
        "LICENSE": (ROOT / "LICENSE").read_bytes(),
        "LICENSES/php-wrapper-MIT.txt": wrapper,
        "NOTICE": (f"{provenance}\n\n"
                   f"PHP source: https://github.com/{spec['repo']}/tree/{spec['commit']}\n"
                   f"Artwork: https://github.com/{spec['artwork_repo']}/tree/{spec['artwork_commit']}\n"
                   f"{build_notice}{retained_source}{extra_notice}{feather}Asset terms: {', '.join(ids)}\n\n"
                   "Original artwork notice:\n").encode() + artwork + retained_section + b"\n\nPHP wrapper notice:\n" + wrapper,
        "README.md": (f"# {crate}\n\n{lead}{len(icons):,} SVGs from {provenance}, copied byte for byte from the "
                      f"[pinned PHP release](https://github.com/{spec['repo']}/tree/{spec['commit']}). "
                      f"Register {'only the styles you need with' if grouped else 'the set with'} {how_to}.\n\n"
                      f"{readme_notes}{rights} The generated Rust code is MIT. "
                      "See [NOTICE](NOTICE) and [LICENSES](LICENSES/) for the upstream terms and credits. "
                      "Include the relevant notices when redistributing the embedded assets.\n").encode(),
    }
    if retained_notice:
        files["LICENSES/retained-artwork-LICENSE.txt"] = retained_notice
    for id_ in ids:
        if id_ == "CC-BY-4.0":
            files["LICENSES/artwork-LICENSE.txt"] = artwork
            files["LICENSES/CC-BY-4.0.txt"] = checked(
                (ROOT / "license-sources/CC-BY-4.0.txt").read_bytes(),
                spec["legalcode_sha256"], "CC BY 4.0 legal code",
            )
        elif id_ == "MIT" and "ISC" in ids:
            marker = b"The MIT License (MIT) (for the icons listed above)"
            if marker not in artwork:
                raise ValueError(f"{name}: missing Feather MIT section")
            files[f"LICENSES/{id_}.txt"] = artwork[artwork.index(marker):]
        else:
            files[f"LICENSES/{id_}.txt"] = artwork

    keys = sorted(icons)
    hashes = []
    for key in keys:
        path = f"svg/{key}.svg"
        files[path] = icons[key]
        hashes.append(f"{sha(icons[key])}  {path}")
    files["svg.sha256"] = ("\n".join(hashes) + "\n").encode()
    if grouped:
        files.update(grouped_rust(spec, icons, provenance, expression))
        return dest, files
    code = [f"//! {spec['artwork']} SVGs. Generated by scripts/generate.py from {provenance}.",
            "#![no_std]", "#![forbid(unsafe_code)]", "",
            "/// Version of the generated icon data format.", "pub const FORMAT: u32 = 1;",
            "/// Registry set name.", f"pub const NAME: &str = {json.dumps(name)};",
            "/// Prefix for Blade Icons lookup and components.", f"pub const PREFIX: &str = {json.dumps(spec['prefix'])};",
            "/// Pinned PHP package and artwork versions.", f"pub const SOURCE: &str = {json.dumps(provenance)};",
            "/// SPDX terms applying to this crate.", f"pub const LICENSE: &str = {json.dumps(expression)};",
            "/// Combined upstream notices.", 'pub const NOTICE: &str = include_str!("../NOTICE");', "",
            "/// Sorted relative icon lookup keys and the original SVG text.", "#[rustfmt::skip]", "pub static ICONS: &[(&str, &str)] = &["]
    if example := spec.get("rustdoc_example"):
        if example not in icons:
            raise ValueError(f"{name}: missing Rustdoc example icon {example!r}")
        rust_crate = crate.replace("-", "_")
        examples = iter((
            f"assert_eq!({rust_crate}::FORMAT, 1);",
            f"assert_eq!({rust_crate}::NAME, {json.dumps(name)});",
            f"let blade_name = format!(\"{{}}-{example}\", {rust_crate}::PREFIX);\n"
            f"assert_eq!(blade_name, {json.dumps(spec['prefix'] + '-' + example)});",
            f"assert!({rust_crate}::SOURCE.contains({json.dumps(spec['package'])}));",
            f"assert_eq!({rust_crate}::LICENSE, {json.dumps(expression)});",
            f"assert!({rust_crate}::NOTICE.contains(\"Original artwork notice:\"));",
            f"let icon = {rust_crate}::ICONS.iter().find(|(key, _)| *key == {json.dumps(example)});\n"
            "assert!(icon.is_some_and(|(_, svg)| svg.starts_with(\"<svg\")));",
        ))
        documented = []
        for line in code:
            documented.append(line)
            if line.startswith("/// "):
                snippet = next(examples)
                documented.extend(["///", "/// ```", *[f"/// {s}" for s in snippet.splitlines()], "/// ```"])
        code = documented
    code.extend(f'    ("{key}", include_str!("../svg/{key}.svg")),' for key in keys)
    code.append("];")
    files["src/lib.rs"] = ("\n".join(code) + "\n").encode()
    return dest, files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sets", nargs="*")
    parser.add_argument("--archive-cache", type=Path, help="directory with the pinned archives and artwork licences")
    parser.add_argument("--check", action="store_true", help="compare generated files without writing")
    args = parser.parse_args()
    config = tomllib.loads((ROOT / "sets.toml").read_text())
    selected = args.sets or list(config)
    unknown = set(selected) - set(config)
    if unknown:
        parser.error(f"unknown sets: {', '.join(sorted(unknown))}")
    # Resolve and validate all selected inputs before writing any crate.
    outputs = [generate(name, config[name], args.archive_cache) for name in selected]
    for dest, files in outputs:
        dirs = tuple(output_path(dest, rel) for rel in ("src", "svg", "LICENSES"))
        extra = {path for base in dirs for path in base.rglob("*")
                 if path.is_file() and path.relative_to(dest).as_posix() not in files}
        paths = {rel: output_path(dest, rel) for rel in files}
        changed = [rel for rel, data in files.items() if not paths[rel].is_file() or paths[rel].read_bytes() != data]
        if args.check:
            if extra or changed:
                raise SystemExit(f"{dest.name}: {len(changed)} missing or changed and {len(extra)} obsolete files")
        else:
            for path in extra:
                path.unlink()
            for rel in changed:
                path = paths[rel]
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(files[rel])
        print(f"{dest.name}: verified {sum(p.endswith('.svg') for p in files)} SVGs")


if __name__ == "__main__":
    main()
