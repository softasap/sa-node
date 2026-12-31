sa-node
=======

[![CI](https://github.com/softasap/sa-node/actions/workflows/ci.yml/badge.svg)](https://github.com/softasap/sa-node/actions/workflows/ci.yml)

Installs Node.js runtime (with npm) from NodeSource major-family
repositories (Debian, Ubuntu, Enterprise Linux) or Alpine main packages,
as specified by `nodejs_version`.

The default follows the current NodeSource recommended LTS:
`nodejs_version: "26.x"` (Node.js 26 "Lithium", the line `setup_lts.x`
resolves to as of late 2026; bumped from the legacy default 6.x, EOL
since 2019).

Version families
----------------

`nodejs_version` accepts a **major family** or an **exact version**:

```YAML
     - {
         role: "sa-node",
         nodejs_version: "26.x"
       }
```

Supported majors (see `nodejs_supported_majors` in defaults): 18, 20,
22, 24, 26 — the NodeSource-distributed Node.js lines. Facts built from
the version string (kept for consumers):

- `nodejs_family_major` — leading major, e.g. `"26"`
- `nodejs_family` — `"26.x"`
- `nodejs_exact_version` — true when `nodejs_version` is an exact
  `M.m.p` release (e.g. `"26.15.1"`), false for family pins

Exact pins install `nodejs={{ nodejs_version }}-1nodesource1` and are
supported on the Debian family (NodeSource deb packages). Family pins
track the NodeSource repo — packages float with NodeSource point
releases, the repo fixes the major.

Platforms and sources
---------------------

| Family         | Source                                                        |
|----------------|---------------------------------------------------------------|
| Debian/Ubuntu  | NodeSource apt repo (`deb.nodesource.com/node_<major>.x`, nodistro suite, signed-by keyring) |
| EL (RHEL/Rocky/Alma 9) | NodeSource rpm repo (`rpm.nodesource.com/pub_<major>.x/nodistro/nodejs`, same block the official `setup_<major>.x` script writes) |
| Alpine         | Alpine **main** repo `nodejs` + `npm` packages (distro-tracked; version = what your Alpine release ships, e.g. Alpine 3.19 has Node 20.x — report per release, no repo redesign) |

`npm` is bundled in the NodeSource `nodejs` package on Debian/EL; on
Alpine it is installed explicitly (separate package there). The legacy
separate distro-`npm` install is gone — installing distro `npm` next to
NodeSource `nodejs` conflicts.

Global npm tools
----------------

```YAML
     - {
         role: "sa-node",
         option_install_default_packages: True
       }
```

When enabled, installs the global npm packages listed in
`nodejs_global_packages` (idempotent `community.general.npm`):

```
      - gulp
      - grunt-cli
      - yarn
```

Legacy note: the hardcoded legacy list was `gulp, bower, grunt,
grunt-cli, david` plus an npm self-update. **bower** (archived
upstream) and **david** (service shut down) are dead and dropped; the
npm self-update is dropped too — NodeSource ships a current npm bundled
with `nodejs`, self-updating into the system prefix is redundant. Pass
your own `nodejs_global_packages` list to get different tools.

What was dropped in the boilerplate migration
---------------------------------------------

- **chris-lea PPA task file** (`tasks_nodejs_chris_lea.yml`) — the PPA
  was superseded by NodeSource in 2016
  (https://nodesource.com/blog/chris-lea-joins-forces-with-nodesource/)
  and the file was never wired into `tasks/main.yml`. The role uses the
  NodeSource repo exclusively.
- **upstart templates** (`templates/upstart/*`,
  `templates/monit/monit_node_upstart.j2`) — orphaned helpers for the
  dead upstart init system, unreferenced by any task. No replacement:
  the role installs a runtime, not a daemon/service.
- **legacy presence-gate** — the role no longer skips itself when any
  `node` binary exists; it now ensures the *requested* version family
  is installed (idempotently).

Usage with ansible galaxy workflow
----------------------------------

If you installed the `sa-node` role using the command

`
   ansible-galaxy install softasap.sa-node
`

the role will be available in the folder `library/softasap.sa-node`
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa-node"
       }

```


Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)
