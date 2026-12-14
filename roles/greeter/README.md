# greeter

Install and configure the Noctalia Greeter for greetd.

Installs the `noctalia-greeter` package, points the `[default_session]` of
`/etc/greetd/config.toml` at `noctalia-greeter-session` and renders
`greeter_config` as TOML to `/var/lib/noctalia-greeter/greeter.toml`. See the
[greeter docs](https://docs.noctalia.dev/greeter/configuration/) for the
available settings.

With `greeter_enabled` (the default) greetd becomes the display manager: the
`display-manager.service` alias is pointed at greetd, which replaces any
other display manager on the next boot. The running display manager is not
stopped, so the play does not end your session.

On Fedora the package comes from the Terra repository, which the role adds
through the [terra](../terra/README.md) role.

The role is idempotent.

## Example Playbook

As this role is tested via Molecule one can use [that
playbook](../../extensions/molecule/greeter/converge.yml) as a starting
point:

```yaml
---
- name: Converge
  hosts: all
  become: true
  gather_facts: true
  vars:
    greeter_config:
      user:
        default: cyclops
      clock:
        enabled: true
  tasks:
    - name: Run the greeter role
      ansible.builtin.include_role:
        name: jon4hz.noctalia.greeter
```

## Role Variables

The default variables are defined in [defaults/main.yml](./defaults/main.yml):

```yaml
# Packages to install
greeter_packages:
  - noctalia-greeter

# Settings written to /var/lib/noctalia-greeter/greeter.toml, see
# https://docs.noctalia.dev/greeter/configuration/
# Nothing is written when empty.
greeter_config: {}

# Make greetd the display manager. This replaces the current display manager
# on the next boot, the running one is left alone.
greeter_enabled: true
```

Another option is to use `ansible-doc` to read the argument specification:

```sh
ansible-doc --type role jon4hz.noctalia.greeter
```

## Requirements

Arch Linux or Fedora 45 with systemd.
