<a href="https://slymanmrcan.github.io/slymanmrcan/">
  <img src="./assets/skyline.svg" width="100%" alt="Süleyman Mercan · Backend Developer · Konya, Türkiye">
</a>

<p align="center">
  <a href="https://slymanmrcan.github.io/slymanmrcan/"><strong>Projects</strong></a> ·
  <a href="https://suleymanmercan.is-a.dev/"><strong>Portfolio</strong></a> ·
  <a href="https://suleymanmercan.is-a.dev/cv/"><strong>CV</strong></a> ·
  <a href="https://linkedin.com/in/slymanmrcan"><strong>LinkedIn</strong></a>
</p>

I'm **Süleyman Mercan**, an independent backend developer in Konya, Türkiye. I build **ASP.NET Core** APIs for businesses and schools. I also write **Go** tools to monitor the Linux servers that run them.

<p>
  <a href="https://github.com/slymanmrcan/slymanmrcan/actions/workflows/activity.yml">
    <picture>
      <source media="(max-width: 980px)" srcset="https://raw.githubusercontent.com/slymanmrcan/slymanmrcan/profile-stats/activity-compact.svg">
      <img src="https://raw.githubusercontent.com/slymanmrcan/slymanmrcan/profile-stats/activity.svg" width="100%" alt="GitHub activity over the last 52 weeks, longest streak, active days, public non-fork repositories and stars. Refreshed daily.">
    </picture>
  </a>
</p>

## Tools you can run

<p>
  <a href="https://github.com/slymanmrcan/sentinel"><img align="left" src="./assets/sentinel.svg" width="64" alt="Sentinel repository"></a>
  <a href="https://github.com/slymanmrcan/sentinel"><strong>Sentinel</strong></a> · Go + DuckDB<br>
  Monitor Linux hosts, Docker containers and systemd services. A single binary serves the dashboard and API, stores metrics and sends Telegram alerts.
</p>

<p>
  <a href="https://github.com/slymanmrcan/shmate"><img align="left" src="./assets/shmate.svg" width="64" alt="shmate repository"></a>
  <a href="https://github.com/slymanmrcan/shmate"><strong>shmate</strong></a> · <a href="https://slymanmrcan.github.io/shmate/">Live demo ↗</a><br>
  Check files, listening ports and memory in a side panel over SSH. Close the panel and finish the command you were typing.
</p>

<p>
  <a href="https://github.com/slymanmrcan/homesense-iot"><img align="left" src="./assets/homesense.svg" width="64" alt="HomeSense firmware"></a>
  <a href="https://github.com/slymanmrcan/homesense-iot"><strong>HomeSense</strong></a> · ESP32 + <a href="https://github.com/slymanmrcan/homesense-backend">.NET</a><br>
  Track temperature, humidity and pressure. The API filters out duplicate readings and sends an alert when a value crosses a threshold.
</p>

<details>
<summary><strong>Watch shmate in an SSH session</strong></summary>

The file panel follows the working directory as you move between folders.

[![A recorded shmate demo with sample Linux data](https://raw.githubusercontent.com/slymanmrcan/shmate/7634cda7512477774a29f74a74a68df5d789cb04/docs/references/shmate.gif)](https://slymanmrcan.github.io/shmate/)

</details>

## Cloud & tech stack

<p>
<picture>
  <source media="(max-width: 980px)" srcset="./assets/cloud-compact.svg">
  <img src="./assets/cloud.svg" width="100%" alt="Oracle Cloud, AWS, Google Cloud, Cloudflare, Ubuntu, Docker, Nginx, Terraform, Ansible, GitHub Actions, Prometheus, Grafana, C#, .NET Core, Go, PostgreSQL, Redis, DuckDB, TypeScript and React.">
</picture>
</p>

I deployed [TechFeed](https://techfeed.is-app.com/) on an **Oracle Cloud** Linux VPS with Docker Compose and Nginx. For my **AWS** lab, I wrote a Terraform configuration for an EC2 web server, a VPC and a versioned S3 bucket.

<details>
<summary><strong>Cloud projects and deployment notes</strong></summary>

- **AWS** · I built [AWS Quiz](https://slymanmrcan.github.io/Aws-Quiz/) for timed practice with instant feedback. [Source code](https://github.com/slymanmrcan/Aws-Quiz)
- **Google Cloud** · I contributed [the completed-course card](https://github.com/Bilgisayar-Kavramlari-Toplulugu/project-learnops/pull/325) to LearnOps. The team runs staging on Cloud Run and Cloud SQL.
- **Cloudflare** · I built a serverless version of QR Menu with Pages Functions for the API, D1 for menu data and R2 for product photos.
- **Linux** · I use Ansible roles to set up users, harden servers and deploy a containerized website.
- **Monitoring** · GitHub Actions checks service health after deployment. When an alert fires, I compare Prometheus metrics in Grafana with logs in Loki.

</details>

## When requests overlap

I test ASP.NET Core APIs with **xUnit** and `WebApplicationFactory`.

**Stokio** · With one unit left in stock, I sent **50 simultaneous requests** to ship it. My integration test confirmed that exactly one succeeded.

[**TahsilEt**](https://tahsilet.is-app.com/) · I sent concurrent retries of the same payment request and verified that the ledger recorded it once.

**eduCenter** · I used PostgreSQL transaction locks to prevent two lessons from booking the same teacher or student at the same time.

[More projects ↗](https://suleymanmercan.is-a.dev/#projects) · [QR Menu](https://romeovejuliet.cafe/menu) · [Bi’Tur](https://bitur-app.is-app.com/)

## Open source

- [Terraform GitHub Provider · #3347](https://github.com/integrations/terraform-provider-github/pull/3347) — Migrated several data sources to structured logging with `tflog`. Merged in June 2026.
- [Go · #78824](https://github.com/golang/go/pull/78824) — Proposed links to `UnixConn`, `io.EOF` and `net.OpError` in the release notes for the `net` package.
- [github-infra](https://github.com/Bilgisayar-Kavramlari-Toplulugu/github-infra) — Terraform configuration for repositories, teams and permissions in the Bilgisayar Kavramları community.

---

[Download my CV (PDF, Turkish)](https://suleymanmercan.is-a.dev/cv/public/cv.pdf) &nbsp;·&nbsp; [slymanmrcan@gmail.com](mailto:slymanmrcan@gmail.com)
