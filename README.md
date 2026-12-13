<p align="center">
  <img src="https://raw.githubusercontent.com/wbizmo/toolip/v3.2.1/docs/assets/toolip-logo.png" alt="Toolip" width="144">
</p>

<h1 align="center">Toolip for Homebrew</h1>

<p align="center"><strong>Security for every stage of software development.</strong></p>

<p align="center">
  <a href="https://github.com/wbizmo/toolip/releases"><img src="https://img.shields.io/github/v/release/wbizmo/toolip" alt="Toolip release"></a>
  <a href="https://github.com/wbizmo/homebrew-tap/actions/workflows/propose-formula.yml"><img src="https://github.com/wbizmo/homebrew-tap/actions/workflows/propose-formula.yml/badge.svg" alt="Homebrew qualification"></a>
</p>

<p align="center"><a href="https://www.zivoralabs.xyz/open-source/toolip/">Website</a> · <a href="https://github.com/wbizmo/toolip">Toolip</a> · <a href="https://github.com/wbizmo/toolip/blob/v3.2.1/docs/INDEX.md">Documentation</a> · <a href="https://github.com/wbizmo/toolip/issues">Support</a></p>

Install Toolip on macOS or Linux with Homebrew. Toolip helps developers find security issues in source code, dependencies, secrets and software supply chains directly from the terminal.

## Installation

The Homebrew formula for Toolip 3.2.1 is undergoing native platform qualification. Once published, install it with:

```sh
brew install wbizmo/tap/toolip
toolip --version
toolip self-test
```

For immediate access, download a [standalone release](https://github.com/wbizmo/toolip/releases/tag/v3.2.1).

## Supported platforms

| Platform | Architecture |
| --- | --- |
| macOS | Apple Silicon and Intel |
| Linux | ARM64 and x86-64 |

Toolip includes its own Node.js runtime. A separate Node.js installation is not required for the Homebrew distribution.

## Quick start

From your project directory:

```sh
toolip scan --offline --fail-on-incomplete
toolip doctor
toolip vulnerabilities --offline
toolip sbom --format cyclonedx -o sbom.json
```

Use [signed advisory snapshots](https://github.com/wbizmo/toolip/blob/v3.2.1/docs/ADVISORY-SNAPSHOTS.md) for offline vulnerability coverage.

## Upgrade and uninstall

```sh
brew update
brew upgrade toolip
```

To remove Toolip:

```sh
brew uninstall toolip
```

## Release integrity

The tap uses official immutable GitHub release archives, SHA-256 checksums and verified build attestations. Each supported platform is tested for installation, scanning, reinstall and removal before publication.

## License

The tap tooling is licensed under [MIT](LICENSE). Toolip itself is distributed under the [PolyForm Noncommercial License 1.0.0](https://github.com/wbizmo/toolip/blob/v3.2.1/LICENSE).

Built and maintained by [Zivora Labs](https://www.zivoralabs.xyz/).
