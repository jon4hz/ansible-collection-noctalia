# Noctalia Collection

[![CI](https://github.com/jon4hz/ansible-collection-noctalia/actions/workflows/tests.yml/badge.svg)](https://github.com/jon4hz/ansible-collection-noctalia/actions/workflows/tests.yml)
[![Release jon4hz.noctalia](https://github.com/jon4hz/ansible-collection-noctalia/actions/workflows/release.yml/badge.svg)](https://github.com/jon4hz/ansible-collection-noctalia/actions/workflows/release.yml)


This repository contains the `jon4hz.noctalia` Ansible Collection. It installs and configures the [Noctalia](https://noctalia.dev) desktop shell and its sibling projects on Arch Linux and Fedora 45.

<!--start requires_ansible-->
## Ansible version compatibility

This collection has been tested against the following Ansible versions: **>=2.15.0**.

Plugins and modules within a collection may be tested with only specific Ansible versions.
A collection may contain metadata that identifies these versions.
PEP440 is the schema used to describe the versions of Ansible.
<!--end requires_ansible-->

## External requirements

Some modules and plugins require external libraries. Please check the
requirements for each plugin or module you use in the documentation to find out
which requirements are needed.

## Included content

<!--start collection content-->
<!--end collection content-->

### Roles

| Role | Description |
|------|-------------|
| [jon4hz.noctalia.noctalia](roles/noctalia/README.md) | Install and configure the Noctalia desktop shell. |
| [jon4hz.noctalia.greeter](roles/greeter/README.md) | Install and configure the Noctalia Greeter for greetd. |
| [jon4hz.noctalia.umbriel](roles/umbriel/README.md) | Install and configure the Umbriel Wayland compositor. |
| [jon4hz.noctalia.luciole](roles/luciole/README.md) | Install and configure the Luciole file manager. |
| [jon4hz.noctalia.terra](roles/terra/README.md) | Add the Terra package repository on Fedora. |

### Filters

| Filter | Description |
|--------|-------------|
| `jon4hz.noctalia.to_toml` | Convert a dictionary to a TOML document. |

### Supported platforms

| Project | Arch Linux | Fedora 45 |
|---------|------------|-----------|
| Noctalia | `extra` | Fedora repositories |
| Noctalia Greeter | `extra` | [Terra](https://terrapkg.com) |
| Umbriel | `extra` | Terra |
| Luciole | `extra` | Terra, nightly builds only |

The roles add the Terra repository on Fedora themselves.

### Example

```yaml
- name: Set up the desktop
  hosts: workstations
  become: true
  roles:
    - role: jon4hz.noctalia.umbriel
    - role: jon4hz.noctalia.noctalia
      vars:
        noctalia_users:
          - cyclops
        noctalia_config:
          theme:
            mode: dark
          bar:
            default:
              position: top
        noctalia_service_wanted_by: umbriel-session.target
    - role: jon4hz.noctalia.greeter
```

## Using this collection

```bash
    ansible-galaxy collection install jon4hz.noctalia
```

You can also include it in a `requirements.yml` file and install it via
`ansible-galaxy collection install -r requirements.yml` using the format:

```yaml
collections:
  - name: jon4hz.noctalia
```

To upgrade the collection to the latest available version, run the following
command:

```bash
ansible-galaxy collection install jon4hz.noctalia --upgrade
```

You can also install a specific version of the collection, for example, if you
need to downgrade when something is broken in the latest version (please report
an issue in this repository). Use the following syntax where `X.Y.Z` can be any
[available version](https://galaxy.ansible.com/jon4hz/noctalia):

```bash
ansible-galaxy collection install jon4hz.noctalia:==X.Y.Z
```

See
[Ansible Using Collections](https://docs.ansible.com/ansible/latest/user_guide/collections_using.html)
for more details.

## Release notes

See the
[changelog](https://github.com/jon4hz/ansible-collection-noctalia/blob/main/CHANGELOG.rst).

## Roadmap

<!-- Optional. Include the roadmap for this collection, and the proposed release/versioning strategy so users can anticipate the upgrade/update cycle. -->

## More information

<!-- List out where the user can find additional information, such as working group meeting times, slack/matrix channels, or documentation for the product this collection automates. At a minimum, link to: -->

- [Ansible collection development forum](https://forum.ansible.com/c/project/collection-development/27)
- [Ansible User guide](https://docs.ansible.com/ansible/devel/user_guide/index.html)
- [Ansible Developer guide](https://docs.ansible.com/ansible/devel/dev_guide/index.html)
- [Ansible Collections Checklist](https://docs.ansible.com/ansible/devel/community/collection_contributors/collection_requirements.html)
- [Ansible Community code of conduct](https://docs.ansible.com/ansible/devel/community/code_of_conduct.html)
- [The Bullhorn (the Ansible Contributor newsletter)](https://docs.ansible.com/ansible/devel/community/communication.html#the-bullhorn)
- [News for Maintainers](https://forum.ansible.com/tag/news-for-maintainers)

## Licensing

GNU General Public License v3.0 or later.

See [LICENSE](https://www.gnu.org/licenses/gpl-3.0.txt) to see the full text.
