# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

### Changed

### Deprecated

### Removed

### Fixed

### Security

## [1.1.0] - 2026-12-03

### Added

- Add `Person.full_name` to expose the family and given names, or the supplied name, as a Python property excluded from serialization and serialization schemas.



### Fixed

- Accept authors identified by `name` without requiring `givenName`, `familyName`, or `affiliation`; require either a name or both given and family names.
- Allow `SoftwareApplication` metadata to omit `softwareHelp` and `publisher`.

### Changed

- **Breaking:** Starting with version 1.1.0, Python 3.10 support has been removed because it has reached end of life (EOL). Python 3.15 is now supported.

## [1.0.1] - 2026-09-27

### Changed

- Improve type annotations and internal code quality by addressing mypy, Ruff, and Bandit findings, without changing public APIs or runtime behavior.

## [1.0.0] - 2026-09-01

### Added

- Initial release.

[Unreleased]: https://github.com/transpiler-mate/transpiler-mate-api/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/transpiler-mate/transpiler-mate-api/compare/v1.0.1...v1.1.0
[1.0.1]: https://github.com/transpiler-mate/transpiler-mate-api/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/transpiler-mate/transpiler-mate-api/releases/tag/v1.0.0
