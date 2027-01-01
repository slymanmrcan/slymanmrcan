<a href="https://slymanmrcan.github.io/slymanmrcan/">
  <img src="./assets/profile.svg" width="100%" alt="Süleyman Mercan · Backend Developer · C# / .NET, Go and Linux">
</a>

<p align="center">
  <a href="https://slymanmrcan.github.io/slymanmrcan/"><strong>Project index</strong></a> &nbsp;·&nbsp;
  <a href="https://suleymanmercan.is-a.dev/">Portfolio</a> &nbsp;·&nbsp;
  <a href="https://suleymanmercan.is-a.dev/cv/">CV (TR)</a> &nbsp;·&nbsp;
  <a href="https://linkedin.com/in/slymanmrcan">LinkedIn</a> &nbsp;·&nbsp;
  <a href="mailto:slymanmrcan@gmail.com">Email</a>
</p>

I'm **Süleyman Mercan**, an independent backend developer in Konya, Türkiye. I build **ASP.NET Core** APIs for small businesses and schools, and write **Go** tools for the Linux servers they run on.

## Tools you can run

| Project | What it does |
| :--- | :--- |
| [**Sentinel**](https://github.com/slymanmrcan/sentinel) | Monitor Linux hosts, Docker containers and systemd services. One Go binary serves the dashboard and API, stores metrics in DuckDB and sends Telegram alerts. |
| [**shmate**](https://github.com/slymanmrcan/shmate) | Check files, listening ports and memory over SSH without losing the command you're typing. [Try the interactive demo →](https://slymanmrcan.github.io/shmate/) |
| [**HomeSense**](https://github.com/slymanmrcan/homesense-iot) | An ESP32 reports temperature, humidity and pressure. The [.NET backend](https://github.com/slymanmrcan/homesense-backend) filters out duplicate readings and sends alerts when values cross a threshold. |

## When requests overlap

**Stokio** · With one unit left in stock, I sent **50 simultaneous requests** to ship it. My integration test confirmed that exactly one succeeded.

[**TahsilEt**](https://tahsilet.is-app.com/) · When I retried the same payment request concurrently, the ledger recorded a single payment.

**eduCenter** · I used PostgreSQL transaction locks to prevent two lessons from booking the same teacher or student at the same time.

[More projects](https://suleymanmercan.is-a.dev/#projects) &nbsp;·&nbsp; [TechFeed](https://techfeed.is-app.com/) &nbsp;·&nbsp; [QR Menu](https://romeovejuliet.cafe/menu) &nbsp;·&nbsp; [Bi’Tur](https://bitur-app.is-app.com/)

## Open source

- [Terraform GitHub Provider · #3347](https://github.com/integrations/terraform-provider-github/pull/3347) — Migrated several data sources to structured logging with `tflog`. Merged in June 2026.
- [Go · #78824](https://github.com/golang/go/pull/78824) — Proposed links to `UnixConn`, `io.EOF` and `net.OpError` in the release notes for the `net` package.
- [github-infra](https://github.com/Bilgisayar-Kavramlari-Toplulugu/github-infra) — Terraform configuration for repositories, teams and permissions in the Bilgisayar Kavramları community.

## Deployment and monitoring

I test APIs with **xUnit** and **WebApplicationFactory**, deploy with **GitHub Actions** and **Docker Compose**, and run services behind **Nginx**. When an alert fires, I use **Prometheus** metrics, **Grafana** dashboards and **Loki** logs to trace the problem.

[Download my CV (PDF, Turkish)](https://suleymanmercan.is-a.dev/cv/public/cv.pdf) &nbsp;·&nbsp; [slymanmrcan@gmail.com](mailto:slymanmrcan@gmail.com)
