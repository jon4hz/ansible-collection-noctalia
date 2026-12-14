# luciole

Install and configure the Luciole file manager.

Installs Luciole and renders `luciole_config` as TOML to
`~/.config/luciole/config.toml` of every user in `luciole_users`. The config
is checked with `luciole config validate` before it is written. See the
[Luciole docs](https://docs.noctalia.dev/luciole/configuration/) for the
available settings.

Settings changed in the Luciole GUI are stored in
`~/.config/luciole/settings.toml` and override the config managed by this
role.

On Fedora only nightly builds exist (`luciole-nightly`). They come from the
Terra repository, which the role adds through the
[terra](../terra/README.md) role.

The role is idempotent.

## Example Playbook

As this role is tested via Molecule one can use [that
playbook](../../extensions/molecule/luciole/converge.yml) as a starting
point:

```yaml
---
- name: Converge
  hosts: all
  become: true
  gather_facts: true
  vars:
    luciole_users:
      - cyclops
      - storm
    luciole_config:
      schema_version: 1
      browser:
        view_mode: list
        show_hidden: false
  tasks:
    - name: Run the luciole role
      ansible.builtin.include_role:
        name: jon4hz.noctalia.luciole
```

## Role Variables

The default variables are defined in [defaults/main.yml](./defaults/main.yml):

```yaml
# Packages to install in addition to luciole itself (`luciole` on Arch Linux,
# `luciole-nightly` on Fedora), e.g. `ffmpeg`, `poppler-utils` or `bat`
luciole_extra_packages: []

# Users to configure luciole for, they must already exist
luciole_users: []

# Settings written to ~/.config/luciole/config.toml of every user, see
# https://docs.noctalia.dev/luciole/configuration/
# Nothing is written when empty.
luciole_config: {}
```

Another option is to use `ansible-doc` to read the argument specification:

```sh
ansible-doc --type role jon4hz.noctalia.luciole
```

## Requirements

The users in `luciole_users` must exist. Arch Linux or Fedora 45.
