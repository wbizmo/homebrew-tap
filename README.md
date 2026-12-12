# Toolip Homebrew tap

Maintained by Zivora Labs, copyright Zivora Logic Ventures, MIT.

The formula generator in this branch creates `Formula/toolip.rb` only from the four platform-specific archives of an immutable approved stable release of `wbizmo/toolip`. It verifies release/tag identity, per-asset SHA-256, exact source commit and GitHub artifact attestations against the independently selected release workflow. It does not fabricate checksums or publish a candidate.

After the Toolip release gate is approved, dispatch **Propose verified Toolip formula** on the reviewed tap branch, with the exact approved version, commit and signing workflow. The workflow generates the verified formula artifact and runs native macOS/Linux x64 and ARM64 qualification: style, audit, install, self-test, offline scan, reinstall and uninstall. After all four jobs pass, add the verified `Formula/toolip.rb` to a separate PR. Exercise upgrades from a previously published formula when one exists. Review and approve the PR separately. The workflow deliberately does not write to the tap or publish anything, and requires no maintainer-owned central service/API key.

After the formula is approved and merged, install via `brew install wbizmo/tap/toolip`. Uninstall via `brew uninstall toolip`. Until then this command is not advertised as available. The bundle uses its own verified Node runtime rather than a second implementation.
