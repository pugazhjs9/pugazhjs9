<h1 align="center">Pugazhendhi J</h1>

<p align="center">
  <b>Backend Engineer · Python, FastAPI, Node.js · Distributed Systems, AWS</b><br/>
  I build backends that keep working when things fail: retries, crashes, bad networks and duplicate requests.
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/pugazhendhijs9/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="mailto:pugazhendhi.j23csai@nst.rishihood.edu.in"><img src="https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white" alt="Email"/></a>
  <a href="https://codeforces.com/profile/pugazhendhinj"><img src="https://img.shields.io/badge/Codeforces-Pupil_1252-1F8ACB?style=flat-square&logo=codeforces&logoColor=white" alt="Codeforces"/></a>
  <a href="https://leetcode.com/u/voidparadox/"><img src="https://img.shields.io/badge/LeetCode-FFA116?style=flat-square&logo=leetcode&logoColor=black" alt="LeetCode"/></a>
  <a href="https://cpu-scheduling-visualizer-joly.vercel.app/"><img src="https://img.shields.io/badge/Kernel_Monitor_Demo-000000?style=flat-square&logo=vercel&logoColor=white" alt="Kernel Monitor demo"/></a>
  <img src="https://img.shields.io/badge/Open_to-SDE_Internships-57606a?style=flat-square" alt="Open to SDE internships"/>
</p>

---

### About

- **B.Tech in Computer Science and AI** at Newton School of Technology, Rishihood University (2023–2027), **8.8 CGPA**.
- **API Engineer Intern at 30 Sundays** (Jan–Jun 2025): third-party API integrations that cut manual itinerary creation time by **60%**, a monitoring service, and 35 Looker Studio dashboards on BigQuery that save **10+ hrs/week**.
- **[PayForge](https://github.com/pugazhjs9/payforge)**: a payment gateway API where 50 parallel duplicate requests still create **exactly 1 payment**. **288 tests** in CI.
- **[ReplicaFS](https://github.com/pugazhjs9/replicafs)**: a distributed file store that survives **2 node failures at once** and repairs itself in **~13 seconds**. **333 tests, 97.9% coverage**.
- **Competitive programming:** Codeforces **Pupil (max 1252)**, **275+ problems** solved, including **22 LeetCode Hards**.

### Experience

| Role | Where | When |
|---|---|---|
| API Engineer Intern: integrated RateMetrics (hotels) and SerpAPI (flights) into the Node.js itinerary backend and moved booking updates from polling to webhooks, cutting manual itinerary creation time by 60%; built an hourly monitoring service with WhatsApp alerts and BigQuery logs; wrote SQL for 35 Looker Studio dashboards with automated daily email reports, saving 10+ hrs/week; built a WhatsApp on-trip bot and Python + MoviePy video automation that cut video turnaround from days to minutes | 30 Sundays, Gurugram | Jan 2025 – Jun 2025 |

### Projects

| Project | What it does | Stack |
|---|---|---|
| **[PayForge](https://github.com/pugazhjs9/payforge)**: Payment Gateway API | Multi-merchant gateway with idempotency keys and a double-entry ledger enforced by MySQL constraints. Transactional outbox + RabbitMQ for HMAC-signed webhooks (6 attempts over ~7 hours, dead-letter queue, SSRF guard). OAuth 2.0 + JWT, Redis token-bucket rate limiter, async UPI payments, S3 presigned uploads. | Python, FastAPI, MySQL, Redis, RabbitMQ, S3, Docker |
| **[ReplicaFS](https://github.com/pugazhjs9/replicafs)**: Distributed File Storage | 1 metadata server + 4 storage nodes. Files split into 4 MB chunks, each stored on 3 nodes. Heartbeats every 3 s: a crashed node is detected in ~9 s and data is back to 3 copies in ~13 s. SHA-256 checks on every chunk, file versions, delete and restore. 20 end-to-end tests kill nodes and damage data. | Python, FastAPI, SQLAlchemy, Docker, GitHub Actions |
| **[Kernel Monitor](https://github.com/pugazhjs9/CPU_SCHEDULING_VISUALIZER)** ([demo](https://cpu-scheduling-visualizer-joly.vercel.app/)): team of 3 | My part: the tick-by-tick simulation engine for 8 CPU scheduling algorithms (FCFS, SJF, SRTF, Priority, RR, LJF, LRTF, MLFQ) as plug-in classes, driving a live Gantt chart; the first Flask REST API (9 endpoints) and a terminal mode. My engine generated the training data for the team's ML recommender. | React, Flask, Scikit-learn |
| **[ShopSmart](https://github.com/pugazhjs9/FullStack-E-Commerce)**: E-Commerce | React + Node.js app with 18 REST endpoints and 200+ tests (Jest, Supertest, Playwright). CI/CD in GitHub Actions: test → Terraform → build and push Docker images → zero-downtime deploy to AWS ECS Fargate behind a load balancer. | React, Node.js, AWS, Terraform, Docker |

### Tech stack

**Languages:**<br/>
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) ![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)

**Backend:**<br/>
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white) ![Express](https://img.shields.io/badge/Express-000000?style=flat-square&logo=express&logoColor=white) ![Django](https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white) ![RabbitMQ](https://img.shields.io/badge/RabbitMQ-FF6600?style=flat-square&logo=rabbitmq&logoColor=white) ![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)

**Databases & data:**<br/>
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white) ![BigQuery](https://img.shields.io/badge/BigQuery-669DF6?style=flat-square&logo=googlebigquery&logoColor=white) ![Prisma](https://img.shields.io/badge/Prisma-2D3748?style=flat-square&logo=prisma&logoColor=white) ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white) ![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=flat-square&logo=powerbi&logoColor=black) ![Looker Studio](https://img.shields.io/badge/Looker_Studio-4285F4?style=flat-square&logo=looker&logoColor=white)

**Frontend:**<br/>
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB) ![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)

**Cloud & DevOps:**<br/>
![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white) ![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=googlecloud&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Terraform](https://img.shields.io/badge/Terraform-7B42BC?style=flat-square&logo=terraform&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

**AI / ML:**<br/>
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)

**Testing:**<br/>
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white) ![Jest](https://img.shields.io/badge/Jest-C21325?style=flat-square&logo=jest&logoColor=white) ![Vitest](https://img.shields.io/badge/Vitest-6E9F18?style=flat-square&logo=vitest&logoColor=white) ![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white)

**Core CS:**<br/>
![DSA](https://img.shields.io/badge/Data_Structures_&_Algorithms-4B5563?style=flat-square) ![DBMS](https://img.shields.io/badge/DBMS-4B5563?style=flat-square) ![Computer Networks](https://img.shields.io/badge/Computer_Networks-4B5563?style=flat-square) ![Distributed Systems](https://img.shields.io/badge/Distributed_Systems-4B5563?style=flat-square)

### GitHub stats

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=pugazhjs9&show_icons=true&hide_border=true&theme=github_dark"/>
    <img src="https://github-readme-stats.vercel.app/api?username=pugazhjs9&show_icons=true&hide_border=true" alt="GitHub at a glance" width="49%"/>
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=pugazhjs9&layout=compact&hide_border=true&theme=github_dark"/>
    <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=pugazhjs9&layout=compact&hide_border=true" alt="Languages by repository" width="49%"/>
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-activity-graph.vercel.app/graph?username=pugazhjs9&hide_border=true&theme=github-compact"/>
    <img src="https://github-readme-activity-graph.vercel.app/graph?username=pugazhjs9&hide_border=true&theme=minimal" alt="Contribution activity" width="100%"/>
  </picture>
</p>

### Achievements

<table>
  <tr>
    <td width="50%" valign="top"><b>Codeforces Pupil: max rating 1252</b><br/><sub>Ranked 1685 of 13,000+ participants (top 13%) in Educational Round 189, Div. 2.</sub></td>
    <td width="50%" valign="top"><b>275+ problems solved</b><br/><sub>Across Codeforces and LeetCode, including 22 LeetCode Hards.</sub></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><b>Upsolved problems rated up to 2400</b><br/><sub>On Codeforces, after contests.</sub></td>
    <td width="50%" valign="top"><b>LeetCode 100 Days Badge 2026</b><br/><sub>For solving on 100 days in the year.</sub></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><b>KSCST state round cleared (2018)</b><br/><sub>Built an e-cycle from a normal bicycle for a national science exhibition.</sub></td>
    <td width="50%" valign="top"><b>State-level chess, 400m and abacus</b><br/><sub>1st in school; played Kabaddi and Kho-Kho for Bangalore division.</sub></td>
  </tr>
</table>

### Education

| Degree | Institution | Result |
|---|---|---|
| B.Tech, Computer Science and AI | Newton School of Technology, Rishihood University, 2023–2027 | 8.8 CGPA |
| Class XII | Alvas PU College, 2021–2022 | 94.3% |
| Class X | Bharath Matha School, 2019–2020 | 87.2% |

<details>
<summary><b>Deep dive: how ReplicaFS survives a crashed node</b></summary>
<br/>

Every storage node sends a heartbeat to the metadata server every 3 seconds. When the heartbeats stop, the node is marked dead in about 9 seconds. A background monitor then finds every chunk that now has fewer than 3 live copies and copies it from a healthy node to a new one, so all data is back to 3 copies in about 13 seconds. Each copy is checked with SHA-256 before it is used, so a damaged copy is skipped and replaced instead of being spread. When the dead node comes back, extra copies are trimmed so every chunk has exactly 3 again.

</details>
