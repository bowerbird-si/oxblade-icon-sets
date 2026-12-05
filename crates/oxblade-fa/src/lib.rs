//! Font Awesome Free icons for oxblade.
//!
//! SVG data from owenvoke/blade-fontawesome v3.3.1 (Font Awesome Free 7.3.1). Register styles independently.
#![no_std]
#![forbid(unsafe_code)]

/// Version of the generated icon data format.
///
/// ```
/// assert_eq!(oxblade_fa::FORMAT, 1);
/// ```
pub const FORMAT: u32 = 1;
/// Pinned PHP package and artwork versions.
///
/// ```
/// assert!(oxblade_fa::SOURCE.contains("owenvoke/blade-fontawesome"));
/// ```
pub const SOURCE: &str = "owenvoke/blade-fontawesome v3.3.1 (Font Awesome Free 7.3.1)";
/// SPDX terms applying to this crate.
///
/// ```
/// assert_eq!(oxblade_fa::LICENSE, "MIT AND CC-BY-4.0");
/// ```
pub const LICENSE: &str = "MIT AND CC-BY-4.0";
/// Combined upstream notices, shared by every style.
///
/// ```
/// assert!(oxblade_fa::NOTICE.contains("Original artwork notice:"));
/// ```
pub const NOTICE: &str = include_str!("../NOTICE");

/// The solid icons, with the `fas-` prefix.
///
/// ```
/// assert_eq!(oxblade_fa::solid::PREFIX, "fas");
/// ```
pub mod solid;

/// The regular icons, with the `far-` prefix.
///
/// ```
/// assert_eq!(oxblade_fa::regular::PREFIX, "far");
/// ```
pub mod regular;

/// The brands icons, with the `fab-` prefix.
///
/// ```
/// assert_eq!(oxblade_fa::brands::PREFIX, "fab");
/// ```
pub mod brands;
