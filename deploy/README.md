# Deploy: the web container

The site is published by the web container itself. A timer runs `gdd-deploy` every five minutes
as the `gdd` user. When `main` has moved, `gdd-deploy` builds that commit and checks it. If every
check passes, it swaps `/srv/gdd/current` to the new release. GitHub never connects to the
homelab, and nothing in this folder is installed by a merge. The owner installs it by hand, with
the steps below.

| File | Installed as |
|---|---|
| `Caddyfile` | `/etc/caddy/Caddyfile` |
| `gdd-deploy` | `/usr/local/bin/gdd-deploy` (mode 0755) |
| `gdd-deploy.service`, `gdd-deploy.timer` | `/etc/systemd/system/` |

The layout comes from the S0 runbook:

| Path | What it holds |
|---|---|
| `/srv/gdd/releases/<commit>/` | the builds; the newest five are kept |
| `/srv/gdd/current` | a symlink to one release; Caddy serves it |
| `/var/lib/gdd` | the bare mirror of the repository, and the last failed commit |
| `/var/cache/gdd` | the pinned downloads, kept by sha256 |
| `/etc/gdd/patterns.local` | the owner's patterns, `root:gdd 0640` |
| `/etc/cloudflared/` | the site's own tunnel: its config and credentials, root only (below) |

If S0 used other paths, change the `Environment=` lines in the unit to match before installing it.

## ⏸ Install (run as root in the web container)

Each block ends with a check. Paste its output back to the session.

**1. Packages.** Python 3.13 (for `tomllib`), git, `woff2` (to convert the pinned fonts), and Caddy
from trixie-backports. Trixie's own Caddy is 2.6.2, which has open issues on Debian's tracker. Check
what backports offers before installing it:

```sh
cat > /etc/apt/sources.list.d/trixie-backports.sources <<'SRC'
Types: deb
URIs: http://deb.debian.org/debian
Suites: trixie-backports
Components: main
Signed-By: /usr/share/keyrings/debian-archive-keyring.gpg
SRC
apt-get update
apt-cache policy caddy                 # the candidate from trixie-backports, and trixie's own
apt-get install --no-install-recommends -y python3 git woff2 ca-certificates
apt-get install --no-install-recommends -y -t trixie-backports caddy
python3 --version; git --version; command -v woff2_compress; caddy version
```

If backports has no newer Caddy than trixie, keep trixie's and say so in the paste.

**2. The files, from one commit of main.** Note the commit, so it's clear what was installed:

```sh
git clone --depth 1 https://github.com/digitalunconciousness/gdd-site.git /root/gdd-site-install
cd /root/gdd-site-install && git log -1 --format='%H %s'
diff -u /etc/caddy/Caddyfile deploy/Caddyfile        # read it before replacing anything
install -m 0644 deploy/Caddyfile /etc/caddy/Caddyfile
caddy validate --config /etc/caddy/Caddyfile && systemctl restart caddy   # not reload: see below
install -m 0755 deploy/gdd-deploy /usr/local/bin/gdd-deploy
install -m 0644 deploy/gdd-deploy.service deploy/gdd-deploy.timer /etc/systemd/system/
systemctl daemon-reload
```

**3. Ownership.** The deploy writes `/srv/gdd` (the releases and the symlink); Caddy only reads it:

```sh
install -d -o gdd -g gdd -m 0755 /srv/gdd/releases
chown gdd:gdd /srv/gdd
ls -la /srv/gdd; ls -l /etc/gdd/patterns.local
```

**4. One pass by hand, then the timer.** `git ls-remote` as gdd runs from `/`, since gdd can't
read `/root`:

```sh
cd / && sudo -u gdd git ls-remote https://github.com/digitalunconciousness/gdd-site.git refs/heads/main
```

Then:

```sh
systemctl start gdd-deploy.service
journalctl -u gdd-deploy.service -n 80 --no-pager
/usr/local/bin/gdd-deploy --status   # full path: pct exec's PATH has no /usr/local/bin
curl -sI http://127.0.0.1/ | head -12
systemctl enable --now gdd-deploy.timer
systemctl list-timers gdd-deploy.timer --no-pager
systemd-analyze security gdd-deploy.service | tail -1
```

From another machine, check the public side:

```sh
curl -sI https://gdd.greybardserver.com/ | grep -iE '^(HTTP|content-security-policy|x-content-type-options|referrer-policy|permissions-policy)'
```

## The tunnel

The site has a locally managed cloudflared tunnel of its own, running in this container. The
homelab's existing tunnel is managed from Cloudflare's dashboard, which ignores an ingress rule in a
local config, so the site doesn't use it. The tunnel publishes the site with no Access policy in
front, and Caddy only listens for it on the container's own :80.

⏸ To set it up again (as root in the container; install cloudflared as Cloudflare's docs say, and
note the version):

```sh
cloudflared --version
cloudflared tunnel login                  # writes an account certificate, /root/.cloudflared/cert.pem
cloudflared tunnel create gdd             # writes /root/.cloudflared/‹tunnel-id›.json
cloudflared tunnel route dns gdd gdd.greybardserver.com
install -d -m 0700 /etc/cloudflared
install -m 0600 /root/.cloudflared/‹tunnel-id›.json /etc/cloudflared/
cat > /etc/cloudflared/config.yml <<'CFG'
tunnel: ‹tunnel-id›
credentials-file: /etc/cloudflared/‹tunnel-id›.json
ingress:
  - hostname: gdd.greybardserver.com
    service: http://127.0.0.1:80
  - service: http_status:404
CFG
chmod 0600 /etc/cloudflared/config.yml
cloudflared tunnel ingress validate --config /etc/cloudflared/config.yml
cloudflared service install
rm -rf /root/.cloudflared                 # the account certificate can create or delete any tunnel
ls -la /etc/cloudflared /root/.cloudflared 2>&1
```

Keep it that way: the credentials file root-only, and no `cert.pem` left anywhere on the container.
`gdd-deploy.service` can't see `/etc/cloudflared` (`InaccessiblePaths=`), and `ProtectHome=` hides
`/root`. The tunnel ID is site data: it stays out of the repository and out of pastes.

## Caddy: restart, not reload

The Caddyfile turns Caddy's admin API off (`admin off`). Debian's `caddy.service` reloads through
that API, so `systemctl reload caddy` fails once this Caddyfile is running. Use
`systemctl restart caddy`: the site is static, so the second or so it takes is the only cost.

## If the unit won't start

`status=226/NAMESPACE` in `systemctl status gdd-deploy` means the container can't make the
namespaces the sandbox asks for. Proxmox's `nesting` feature on the container usually allows it.
Turn that on, or ask the session for a smaller sandbox. Don't delete lines by hand: the PR shows
the `systemd-analyze security` score, and a changed unit should show it again.

## Day to day

- **What's published:** `/usr/local/bin/gdd-deploy --status`, or `journalctl -u gdd-deploy.service --since today`.
- **A failed commit** is logged, then skipped until `main` moves again. To retry the same commit
  (after a network failure, say), delete the record of it and run one pass:
  `rm /var/lib/gdd/failed && systemctl start gdd-deploy.service`.
- **Roll back:** the deploy republishes `main` whenever `current` isn't `main`, so the lasting
  rollback is a revert on `main` (a PR). For a fast rollback while that PR is merged, stop the
  timer and swap by hand:

  ```sh
  systemctl stop gdd-deploy.timer
  ls -t /srv/gdd/releases/
  sudo -u gdd ln -s releases/‹commit› /srv/gdd/.current.tmp && sudo -u gdd mv -T /srv/gdd/.current.tmp /srv/gdd/current
  # once the revert is on main:
  systemctl start gdd-deploy.timer
  ```

- **Back to the placeholder:** the same swap, with S0's placeholder release in place of `‹commit›`.
