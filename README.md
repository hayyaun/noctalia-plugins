<div align="center">
  <img src="dwork/assets/logo.svg" alt="Dwork logo" width="56" height="56">
  <h1>Noctalia plugins</h1>
  <p>A small collection of desktop tools for keeping development close at hand.</p>
  <p><a href="https://dwork.hayyaun.ir/">Dwork website</a> · <a href="https://github.com/hayyaun/dwork">Dwork source</a> · <a href="https://github.com/noctalia-dev/noctalia">Noctalia</a></p>
</div>

## Dwork

![Dwork’s native Noctalia panel with four branded sample workspaces](dwork/screenshots/overview.webp)

*Native Noctalia glass preview with InShopa, Ekipma, Social Puppy and Tactic brand marks and synthetic data; workspace actions are disabled.*

When you work on several projects, you want to see which development
environments are still running, how much memory their containers use, and which
one you can switch to next. Dwork brings that view into your Noctalia desktop.

[See the features, screenshots and setup guide](dwork/README.md).

## Getting it

Install [Dwork 0.7.0+](https://dwork.hayyaun.ir/#get-started) and
`python3` first. The plugin requires Noctalia 5.8.0 or newer (plugin API 63).

Add this repository as a **custom Git plugin source**, then enable Dwork:

```sh
noctalia msg plugins source add hayyaun git https://github.com/hayyaun/noctalia-plugins
noctalia msg plugins enable hayyaun/dwork
```

Add **Dwork** to your bar or to Settings → Control Center → Shortcuts. To
open the panel directly:

```sh
noctalia msg panel-toggle hayyaun/dwork:manager
```

Update this source whenever you want its latest plugin version:

```sh
noctalia msg plugins update hayyaun
```

If you're done with it:

```sh
noctalia msg plugins disable hayyaun/dwork
noctalia msg plugins source remove hayyaun
```

Disabling or removing the plugin source does not stop your existing
workloads or uninstall the Dwork CLI.

This repository distributes Dwork independently. Its
[Noctalia community catalog proposal](https://github.com/noctalia-dev/community-plugins/discussions/2017)
is still awaiting a maintainer invitation; it is not a listing in the built-in
community store.

## Contributing

The runtime is maintained in the
[canonical Dwork repository](https://github.com/hayyaun/dwork/tree/main/integrations/noctalia/dwork).
See [maintenance and source provenance](MAINTAINING.md) for the sync process,
and [open an issue](https://github.com/hayyaun/noctalia-plugins/issues) if the
plugin source or its installation gives you trouble. Please include your Noctalia
and Dwork versions, without private project paths or credentials.

[MIT License](LICENSE).
