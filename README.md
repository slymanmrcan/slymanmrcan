<a href="https://slymanmrcan.github.io/slymanmrcan/">
  <img src="./assets/profile.svg" width="100%" alt="Süleyman Mercan · Backend Developer · C# / .NET, Go and Linux">
</a>

<p align="center">
  <a href="https://slymanmrcan.github.io/slymanmrcan/"><strong>Projects</strong></a> ·
  <a href="https://suleymanmercan.is-a.dev/">Portfolio</a> ·
  <a href="https://suleymanmercan.is-a.dev/cv/">CV (TR)</a> ·
  <a href="https://linkedin.com/in/slymanmrcan">LinkedIn</a>
</p>

I'm **Süleyman Mercan**, an independent backend developer in Konya, Türkiye. I build **ASP.NET Core** APIs for small businesses and schools, and write **Go** tools for the Linux servers they run on.

## Cloud & servers

<p>
<picture>
  <source media="(max-width: 680px)" srcset="./assets/cloud-compact.svg">
  <img src="./assets/cloud.svg" width="100%" alt="Oracle Cloud, AWS, Google Cloud and Cloudflare. Server tools include Ubuntu, Docker, Nginx, Terraform, Ansible, GitHub Actions, Prometheus and Grafana.">
</picture>
</p>

I deployed [TechFeed](https://techfeed.is-app.com/) on an **Oracle Cloud** Linux VPS with Docker Compose and Nginx. For **AWS**, I built a Terraform example with an EC2 web server, a VPC and a versioned S3 bucket.

<details>
<summary><strong>Cloud projects and labs</strong></summary>

- **AWS** · I built [AWS Quiz](https://slymanmrcan.github.io/Aws-Quiz/) to practice with timed questions and instant feedback. [Source code](https://github.com/slymanmrcan/Aws-Quiz)
- **Google Cloud** · I contributed [the completed-course card](https://github.com/Bilgisayar-Kavramlari-Toplulugu/project-learnops/pull/325) to the LearnOps dashboard. The team's staging environment uses Cloud Run and Cloud SQL.
- **Cloudflare** · I built a serverless version of QR Menu with Pages Functions for the API, D1 for menu data and R2 for product photos.
- **Linux** · I use Ansible roles to set up users, harden Linux servers and deploy a containerized website.

</details>

## Tools you can run

| Project | What it does |
| :--- | :--- |
| [**Sentinel**](https://github.com/slymanmrcan/sentinel) | Monitor Linux hosts, Docker containers and systemd services. One Go binary serves the dashboard and API, stores metrics in DuckDB and sends Telegram alerts. |
| [**shmate**](https://github.com/slymanmrcan/shmate) | Check files, listening ports and memory over SSH without losing the command you're typing. [Try the interactive demo →](https://slymanmrcan.github.io/shmate/) |
| [**HomeSense**](https://github.com/slymanmrcan/homesense-iot) | An ESP32 reports temperature, humidity and pressure. The [.NET backend](https://github.com/slymanmrcan/homesense-backend) filters out duplicate readings and sends alerts when values cross a threshold. |

<details>
<summary><strong>Watch shmate in an SSH session</strong></summary>

The file panel follows the working directory. Switch panels to check ports, memory and disk space while keeping the current command intact.

[![A recorded shmate demo with sample Linux data](https://raw.githubusercontent.com/slymanmrcan/shmate/7634cda7512477774a29f74a74a68df5d789cb04/docs/references/shmate.gif)](https://slymanmrcan.github.io/shmate/)

</details>

## When requests overlap

**Stokio** · With one unit left in stock, I sent **50 simultaneous requests** to ship it. My integration test confirmed that exactly one succeeded.

[**TahsilEt**](https://tahsilet.is-app.com/) · When I retried the same payment request concurrently, the ledger recorded a single payment.

**eduCenter** · I used PostgreSQL transaction locks to prevent two lessons from booking the same teacher or student at the same time.

[More projects](https://suleymanmercan.is-a.dev/#projects) &nbsp;·&nbsp; [QR Menu](https://romeovejuliet.cafe/menu) &nbsp;·&nbsp; [Bi’Tur](https://bitur-app.is-app.com/)

## Open source

- [Terraform GitHub Provider · #3347](https://github.com/integrations/terraform-provider-github/pull/3347) — Migrated several data sources to structured logging with `tflog`. Merged in June 2026.
- [Go · #78824](https://github.com/golang/go/pull/78824) — Proposed links to `UnixConn`, `io.EOF` and `net.OpError` in the release notes for the `net` package.
- [github-infra](https://github.com/Bilgisayar-Kavramlari-Toplulugu/github-infra) — Terraform configuration for repositories, teams and permissions in the Bilgisayar Kavramları community.

## From tests to production

I run **xUnit** integration tests against ASP.NET Core APIs with **WebApplicationFactory**. I use **GitHub Actions** to deploy services and check their health. When an alert fires, I compare **Prometheus** metrics in **Grafana** with application logs in **Loki**.

[Download my CV (PDF, Turkish)](https://suleymanmercan.is-a.dev/cv/public/cv.pdf) &nbsp;·&nbsp; [slymanmrcan@gmail.com](mailto:slymanmrcan@gmail.com)
