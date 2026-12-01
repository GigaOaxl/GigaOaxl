<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img src="assets/hero-dark.svg" alt="Alex. Entwickler zwischen Software, Server und Hardware." width="100%">
</picture>

<a href="https://github.com/GigaOaxl/better-overview">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/GigaOaxl/GigaOaxl/output/bov-status-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/GigaOaxl/GigaOaxl/output/bov-status-light.svg">
  <img src="https://raw.githubusercontent.com/GigaOaxl/GigaOaxl/output/bov-status-dark.svg" alt="bov Live-Statusleiste" width="100%">
</picture>
</a>

</div>

Ich baue meistens Backend- und Web-Sachen mit Laravel, schreibe mir kleine Linux- und Python-Tools für den Alltag und betreibe meinen eigenen Homeserver, weil ich meine Daten lieber bei mir habe. Wenn ich etwas nicht verstehe, baue ich es mir meistens selbst nach, bis es irgendwann stabil läuft.

## Projekte

<div align="center">

<a href="https://github.com/GigaOaxl/better-overview">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-bov-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/card-bov-light.svg">
  <img src="assets/card-bov-dark.svg" alt="better-overview (bov): tmux Workspace Launcher für parallele KI-CLI-Sessions" width="100%">
</picture>
</a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects-light.svg">
  <img src="assets/projects-dark.svg" alt="Weitere private Projekte: Homeserver-Dashboard, Agenten und Pipeline, Auto-Wartungs-Tracker" width="100%">
</picture>

</div>

## Wie das im Hintergrund läuft

Damit auf dem eigenen Server nicht dauernd irgendwas kaputtgeht, habe ich über die Zeit ein paar Schutz- und Prüfmechanismen drumherum gebaut.

<details>
<summary><b>Pipeline & Code-Qualität</b></summary>

<br>

- Auf `main` wird nicht direkt gepusht; Merges laufen auf dem Server über eine eigene Schleuse (`hs merge`) mit `flock`-Sperre und Staging-Smoke-Tests.
- Bei Rot wird auf `last-known-good` zurückgerollt und der Deploy blockiert, bis der Fehler behoben ist.
- Qualitätschecks vor dem Merge: Larastan Level 8, Deptrac für Modulgrenzen, Infection Mutation-Testing (90% MSI auf geänderte Zeilen) und ein 3-Run Flake-Isolator.
- Releases gehen über atomare Symlinks mit Shared-Asset-Pool, damit laufende Browser-Sessions keine fehlenden Chunks bekommen.

</details>

<details>
<summary><b>Sicherheit & Agenten-Isolation</b></summary>

<br>

- Ein lokaler PreToolUse-Hook (Codeguard) fängt riskante Befehle wie `reset --hard`, Force-Push, `db:wipe` oder Secret-Leaks ab, bevor sie überhaupt laufen, inklusive eigener Testsuite.
- Autonome Agenten laufen getrennt in einer eigenen Linux-Umgebung mit `nftables`-Netzwerksperre, Proxy-Allowlist, Symlink-Prüfung und fester Zustandsmaschine.
- Täglich läuft ein eigener Security-Sweep (20 Kategorien) report-only gegen den aktuellen Stand und meldet offene Funde weiter.

</details>

<details>
<summary><b>Monitoring & Serverbetrieb</b></summary>

<br>

- Geräte-Healthchecks alle 5 Minuten (TV per ADB mit Auto-Reconnect, Lüfter per miio, Rest per Ping) plus automatische Netzwerk-Discovery mit Bestätigung über Discord.
- Redis-Cache-Sync zwischen Containern mit eigenem Monitor, der hängende Consumer selbst repariert.
- Read-only Docker-Socket-Proxy statt direktem `docker.sock`-Zugriff, Backup-Watchdog von außen, PAM-Hook für SSH-Login-Alerts und Tageslimits pro LLM-Anbieter.

</details>

## Werkzeug

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stack-light.svg">
  <img src="assets/stack-dark.svg" alt="Werkzeug: PHP 8.4, Laravel, Livewire, Python, Linux, Docker, tmux, Redis, Caddy, Ansible, ESP32" width="100%">
</picture>

</div>

## Kleinigkeiten

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/ram-slots-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/ram-slots-light.svg">
    <img src="assets/ram-slots-dark.svg" alt="4 RAM-Slots: 3 aktiv, Slot 3 streikt" width="49%">
  </picture>
  <a href="https://github.com/GigaOaxl/GigaOaxl/issues/new?title=feed-cats&body=Einfach+auf+Create+klicken,+um+den+zwei+Katzen+ein+Leckerli+zu+geben!">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/GigaOaxl/GigaOaxl/main/assets/cats-dark.svg?v=4">
      <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/GigaOaxl/GigaOaxl/main/assets/cats-light.svg?v=4">
      <img src="https://raw.githubusercontent.com/GigaOaxl/GigaOaxl/main/assets/cats-dark.svg?v=4" alt="Zwei Katzen füttern" width="49%">
    </picture>
  </a>
</p>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/orbit-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/orbit-light.svg">
  <img src="assets/orbit-dark.svg" alt="Alex in der Mitte, drumherum Homeserver, ESP32, zwei Katzen, Mini-PC, Tastatur und Docker-Wal." width="520">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/GigaOaxl/GigaOaxl/output/github-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/GigaOaxl/GigaOaxl/output/github-snake.svg">
  <img alt="Contribution-Snake" src="https://raw.githubusercontent.com/GigaOaxl/GigaOaxl/output/github-snake.svg">
</picture>

<sub>Erreichbar über GitHub.</sub>

</div>
