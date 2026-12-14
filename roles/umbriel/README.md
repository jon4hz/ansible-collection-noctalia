# umbriel

Install and configure the Umbriel Wayland compositor.

Installs the `umbriel` package and renders `umbriel_config` as TOML to
`~/.config/umbriel/config.toml` of every user in `umbriel_users`. The config
is checked with `umbriel config validate` before it is written. See the
[Umbriel docs](https://docs.noctalia.dev/umbriel/configuration/) for the
available settings.

A user config replaces the packaged default config
(`/usr/share/umbriel/config.toml`) completely, it is not merged with it.
Use absolute paths in `[include]`, relative ones cannot be resolved during
validation.

On Fedora the package comes from the Terra repository, which the role adds
through the [terra](../terra/README.md) role.

The role is idempotent.

## Example Playbook

As this role is tested via Molecule one can use [that
playbook](../../extensions/molecule/umbriel/converge.yml) as a starting
point:

```yaml
---
- name: Converge
  hosts: all
  become: true
  gather_facts: true
  vars:
    umbriel_users:
      - cyclops
      - storm
    umbriel_config:
      input:
        touchpad:
          enabled: false
  tasks:
    - name: Run the umbriel role
      ansible.builtin.include_role:
        name: jon4hz.noctalia.umbriel
```

## Role Variables

The default variables are defined in [defaults/main.yml](./defaults/main.yml):

```yaml
# Packages to install
umbriel_packages:
  - umbriel

# Users to configure umbriel for, they must already exist
umbriel_users: []

# Settings written to ~/.config/umbriel/config.toml of every user, see
# https://docs.noctalia.dev/umbriel/configuration/
# Nothing is written when empty, umbriel then uses its packaged config.
umbriel_config: {}
```

Another option is to use `ansible-doc` to read the argument specification:

```sh
ansible-doc --type role jon4hz.noctalia.umbriel
```

## Requirements

The users in `umbriel_users` must exist. Arch Linux or Fedora 45.
