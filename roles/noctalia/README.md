# noctalia

Install and configure the Noctalia desktop shell.

Installs the `noctalia` package and, for every user in `noctalia_users`:

- renders `noctalia_config` as TOML to `~/.config/noctalia/config.toml` and
  checks it with `noctalia config validate`
- copies the files in `noctalia_palettes` to `~/.config/noctalia/palettes/`
- when `noctalia_service_wanted_by` is set, installs the packaged
  `noctalia.service` user unit and enables it for that unit or target

Bar, dock, launcher, lock screen, theming, plugins and services are all
sections of the same config, see the
[Noctalia docs](https://docs.noctalia.dev/noctalia/v5.7.0/configuration/).
Plugins are enabled through `plugins.enabled` and fetched by the shell itself.

Settings changed in the Noctalia GUI are stored in
`~/.local/state/noctalia/settings.toml` and override the config managed by
this role. Delete that file to return to the managed values.

The role is idempotent.

## Example Playbook

As this role is tested via Molecule one can use [that
playbook](../../extensions/molecule/noctalia/converge.yml) as a starting
point:

```yaml
---
- name: Converge
  hosts: all
  become: true
  gather_facts: true
  vars:
    noctalia_users:
      - cyclops
      - storm
    noctalia_config:
      theme:
        mode: dark
        source: custom
        custom_palette: Cerebro
      bar:
        default:
          position: top
      plugins:
        enabled:
          - noctalia/screen_recorder
    noctalia_palettes:
      - "{{ playbook_dir }}/files/Cerebro.json"
    noctalia_service_wanted_by: umbriel-session.target
  tasks:
    - name: Run the noctalia role
      ansible.builtin.include_role:
        name: jon4hz.noctalia.noctalia
```

## Role Variables

The default variables are defined in [defaults/main.yml](./defaults/main.yml):

```yaml
# Packages to install
noctalia_packages:
  - noctalia

# Users to configure noctalia for, they must already exist
noctalia_users: []

# Settings written to ~/.config/noctalia/config.toml of every user, see
# https://docs.noctalia.dev/noctalia/v5.7.0/configuration/
# Nothing is written when empty.
noctalia_config: {}

# Custom palette files to copy to ~/.config/noctalia/palettes/ of every user
noctalia_palettes: []

# Systemd user unit that starts noctalia, e.g. `umbriel-session.target`,
# `niri.service` or `wayland-session@hyprland.desktop.target`.
# The user unit is not installed when empty.
noctalia_service_wanted_by: ""
```

Another option is to use `ansible-doc` to read the argument specification:

```sh
ansible-doc --type role jon4hz.noctalia.noctalia
```

## Requirements

The users in `noctalia_users` must exist. Arch Linux or Fedora 45.
