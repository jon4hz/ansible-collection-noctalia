# terra

Add the Terra package repository on Fedora.

Adds the [Terra](https://terrapkg.com) repository on Fedora and does nothing
on other distributions. The `greeter`, `umbriel` and `luciole` roles include
it, because Fedora does not package those projects itself.

The role is idempotent.

## Role Variables

This role has no variables.

Another option is to use `ansible-doc` to read the argument specification:

```sh
ansible-doc --type role jon4hz.noctalia.terra
```

## Requirements

None.
