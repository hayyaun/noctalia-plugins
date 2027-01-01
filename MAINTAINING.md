# Keeping this source in sync

This repository is a **distribution source** for one Noctalia plugin; Dwork
remains the authoritative source for its runtime. Do not develop a separate
bridge or panel here.

Runtime source: [hayyaun/dwork at ae63de54134800b2f3b451c4bbd79bc1992fbb7d](https://github.com/hayyaun/dwork/tree/ae63de54134800b2f3b451c4bbd79bc1992fbb7d/integrations/noctalia/dwork).

The files under `dwork/` come from
`integrations/noctalia/dwork/` in the canonical repository. The only
distribution-specific changes are the friendly plugin README, the extracted
IPC contract, and screenshots added for this catalog. The manifest, runtime
scripts, original logo, thumbnail, sample preview, translations, reference
client and license are copied unchanged.

For a future update:

1. Fix or extend the plugin in [hayyaun/dwork](https://github.com/hayyaun/dwork)
   first. Run its tests and review the new version there.
2. Select its exact verified commit, copy the plugin files into this source, and
   keep distribution-only documentation and genuine sample screenshots. Review
   the diff instead of blindly copying or downloading code during installation.
3. Sync the IPC contract and bridge tests from that commit. The local bridge
   test is the canonical test with only its `BRIDGE` path adjusted to the
   standalone layout.
4. Update `catalog.toml` to match `dwork/plugin.toml` metadata, update this
   provenance link, and run the checks below. Bump the plugin version in the
   canonical manifest for a release; do not publish a changed runtime under
   an old version.
5. Test the updated plugin in a real supported Noctalia session before
   publishing a new version.

```sh
python3 -B -m unittest discover -s tests -v
noctalia plugins lint dwork
```

Install LuaJIT for the full regression suite; otherwise the two LuaJIT-based
panel/client tests are skipped. The CI workflow installs LuaJIT and runs these regression tests and the official shared validator
pinned by the Noctalia community workflow. The validator pin is reviewed rather
than updated blindly. The validator is not a substitute for native UI testing.

The canonical plugin ID is always `hayyaun/dwork`. A custom Git source can
overlap a local development source or the community source once it is accepted;
Noctalia loads only one copy per ID and applies its documented source
precedence. See [Noctalia publishing documentation](https://docs.noctalia.dev/noctalia/v5.8.0/plugins/development/workflow/).
