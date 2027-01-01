# Dwork for Noctalia

Your containers, host services and project workflows belong together. When
you switch projects, it helps to see what is already running and choose
what should happen next without rummaging through separate terminals.

Dwork puts your registered development workspaces in a single Noctalia panel.

![Glass Noctalia panel with InShopa, Ekipma, Social Puppy and Tactic logos](screenshots/overview.webp)

*Native Noctalia rendering with the four project brand marks; all paths, statuses and metrics are synthetic, and actions are disabled.*

All screenshots below were captured from the native panel with illustrative branding and sanitized sample
projects. No private workspace data or active workloads are shown. The read-only
preview lets you explore the layout without acting on your own workspaces.

## Usage

Open the panel from your bar, control center or the panel command.

### Find your workspace

Search the registered workspace list by name or path. Each project has its
own card, with a running or stopped state, container counts, host-service
counts, and tracked tasks when applicable. Active containers can show sampled
CPU and RAM usage. Resource observations are not an application-readiness
guarantee.

The panel uses Dwork's registry, not a second project list.

### Discover a new project

Choose **Scan** to find existing `dwork.yml` configurations and Compose
projects. Scan only discovers candidates. Choose **Add** on a particular
directory to register it; nothing is started or stopped by scanning or
registration.

By default the scan root is `~/projects`. Enter a different directory in the
panel or change **Workspace scan folders** in the plugin settings.

![Native scan panel listing InShopa, Ekipma, Social Puppy and Tactic candidates with disabled Add controls](screenshots/scan.webp)

*Discovery preview: sample candidates are listed without registering or starting them.*

### Start, switch, stop and protect

Use the play button to start a selected workspace, the switch button to
transition with Dwork's normal outgoing-workspace policy, or the stop button
to stop eligible workloads. The lock control protects or unlocks a registered
workspace according to Dwork's normal rules.

The panel confirms your chosen action, then relays Dwork's actual operation
output and live confirmation prompts. Answer those prompts yourself. It
does not silently apply a plan or stop unrelated registered or unregistered
workloads. Dwork's ownership, protection, and dependency rules remain in
charge.

![Native switch panel displaying the CLI dry-run plan for the sample Tactic project and its confirmation prompt](screenshots/plan.webp)

*Review before applying: actual Dwork CLI dry-run output from a synthetic project,
shown in the native preview with actions disabled.*

![Native switch panel displaying the declined confirmation and Cancelled; nothing changed output](screenshots/cancel.webp)

*Decline safely: actual CLI output after rejecting the confirmation. Nothing changed.*

### Make it yours

Dwork uses Noctalia's own colors, typography and controls. Add its bar widget
or control-center shortcut, or bind a key to the panel-toggle command.

If your CLI version reports a workspace's optional `display.icon`, the panel
can use that artwork; otherwise it uses the default icon.

## Settings

| Setting | Default | What it changes |
| --- | --- | --- |
| Workspace scan folders (`scan_dirs`) | `["~/projects"]` | Folders to scan when no path is entered |
| External plugin integration (`external_ipc`) | Off | Opt-in local IPC for trusted Noctalia plugins |

## Getting it

This is an independent custom Git plugin source, not the built-in community
catalog.

```sh
noctalia msg plugins source add hayyaun git https://github.com/hayyaun/noctalia-plugins
noctalia msg plugins enable hayyaun/dwork
```

Then add **Dwork** to a bar in the layout settings or to Settings → Control
Center → Shortcuts. You can open or toggle the panel directly:

```sh
noctalia msg panel-toggle hayyaun/dwork:manager
```

Try the synthetic preview (read-only; all actions disabled):

```sh
noctalia msg panel-open hayyaun/dwork:manager sample
```

Enabling the plugin does not add its widget, start a workspace, or change your
project configuration.

To update, run `noctalia msg plugins update hayyaun`. To remove it:

```sh
noctalia msg plugins disable hayyaun/dwork
noctalia msg plugins source remove hayyaun
```

## Requirements

- Noctalia 5.8.0 or newer (plugin API 63).
- `dwork` — [Dwork CLI 0.7.0 or newer](https://dwork.hayyaun.ir/#get-started)
  installed locally (including the default `~/.local/bin/dwork`).
- `python3` — Python 3 for the bundled bridge.
- Your existing Dwork dependencies; Docker and Compose only for container
  workspaces.

## The details

- The panel invokes the installed Dwork CLI for explicit operations or inventory
  queries; the plugin does not run a new idle polling daemon or network service.
- It reads small, local workspace icon assets reported by the CLI. Workspace paths
  and bounded operation output are local, not sent to a plugin-hosted service.
- Dwork starts existing containers. It never creates, rebuilds, or removes them.
  Complete your project's initial setup and migrations first.
- External plugin IPC is **off by default**. Only enable it for trusted local
  plugins. See the full [v1 IPC contract](IPC.md) and its
  [reference Luau client](examples/client.luau).

## Plugin

| Entry | ID |
| --- | --- |
| Plugin | `hayyaun/dwork` |
| Panel | `manager` (full ID `hayyaun/dwork:manager`) |
| Bar widget | `dwork` |
| Shortcut | `toggle` |
| Service | `service` (full ID `hayyaun/dwork:service`) |

The independent companion evolved from the
[MIT Shipyard Workspaces prototype](https://github.com/hayyaun/shipyard).
Thanks to [Ishan0121](https://github.com/Ishan0121), original Shipyard author,
for reviewing the prototype and proposing the independent IPC design in
[discussion #2011](https://github.com/noctalia-dev/community-plugins/issues/2011).

[Canonical source](https://github.com/hayyaun/dwork/tree/main/integrations/noctalia/dwork)
· [MIT License](LICENSE).
