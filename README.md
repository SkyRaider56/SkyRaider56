<h1 align="center">Hi, I'm Ilya 👋</h1>
<p align="center">
  <b>SDET → Application Security</b><br/>
  I turn vulnerabilities into security regression tests that run in CI:<br/>
  red on the vulnerable build, green after the fix, and the bug never comes back.
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/ilya-kolotovkin/"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="mailto:kolotovkin.dev@pm.me"><img src="https://img.shields.io/badge/Email-6D4AFF?style=for-the-badge&logo=protonmail&logoColor=white" alt="Email"/></a>
  <a href="https://www.credly.com/users/ilya-kolotovkin-tech"><img src="https://img.shields.io/badge/Credly-FF6B00?style=for-the-badge&logo=credly&logoColor=white" alt="Credly"/></a>
</p>

## 👨‍💻 Background

- **SDET / AQA Lead at Lenta Tech** (2023 – now): lead 8 automation engineers covering ~40 microservices; ~1,500 automated tests run in 18 minutes in GitLab CI/CD
- Built a Java 21 framework for REST and gRPC API testing, with gRPC/REST → Kafka data-flow validation across services
- 10 years in test automation, earlier at FG BCS (Java, BDD, SQL)

## 🎯 Focus

- **Web & API security testing:** access control (BOLA / BFLA / IDOR), auth & JWT, injection, SSRF
- **Security as code:** authorization matrices → generated tests, custom Semgrep rules with fixtures
- **DevSecOps & supply chain:** testing that CI security controls actually catch attacks
- **AI / LLM application security:** measuring how classic bugs leak through LLM output
- 🚀 **Goal:** Application / Product Security Engineer

## 🔭 Working on now

| Project | What it is | Status |
| --- | --- | --- |
| [appsec-journey](https://github.com/SkyRaider56/appsec-journey) | PortSwigger Academy notes in a *vuln → test → rule → fix* format | 🟡 started |
| [authz-matrix](https://github.com/SkyRaider56/authz-matrix) | YAML matrix of roles × endpoints × owners → pytest/Playwright BOLA/BFLA tests against crAPI and Juice Shop | 🟡 scaffolding |

**Next:** Semgrep rule pack with `ruleid`/`ok` fixtures · `ci-controls-under-test` (supply-chain controls under test) · LLM output → XSS/SSRF/SQLi harness

## 🏆 Certifications & badges

- 📚 **In progress:** Burp Suite Certified Practitioner (BSCP), target mid-2027
- ✅ **Earned** ([all on Credly](https://www.credly.com/users/ilya-kolotovkin-tech)):

<p>
  <a href="https://www.credly.com/badges/f64c10dd-98c0-4cb3-8649-ec53b5ffa93d/public_url"><img src="https://images.credly.com/images/d7840f4d-0217-4aa4-8cf4-e8bea30aef52/blob" alt="API Security Fundamentals (APIsec University)" title="API Security Fundamentals (APIsec University)" width="90"/></a>
  <a href="https://www.credly.com/badges/33964b80-42f7-41d2-9516-7cac061bc65e/public_url"><img src="https://images.credly.com/images/a8d6cb9c-e0e3-4705-aab0-160cc9d10a11/blob" alt="Cybersecurity Defense Analyst Career Path (Cisco)" title="Cybersecurity Defense Analyst Career Path (Cisco)" width="90"/></a>
  <a href="https://www.credly.com/badges/4109063c-ab9e-4328-bcf9-34ee64fc71ec/public_url"><img src="https://images.credly.com/images/e79f9317-b3f7-4b57-a859-f24d5f25fe36/blob" alt="LFC108: Cybersecurity Essentials (The Linux Foundation)" title="LFC108: Cybersecurity Essentials (The Linux Foundation)" width="90"/></a>
  <a href="https://www.credly.com/badges/ae52b532-2a1f-4dff-bd63-ed9fd2932f5b/public_url"><img src="https://images.credly.com/images/af8c6b4e-fc31-47c4-8dcb-eb7a2065dc5b/I2CS__1_.png" alt="Introduction to Cybersecurity (Cisco)" title="Introduction to Cybersecurity (Cisco)" width="90"/></a>
  <a href="https://www.credly.com/badges/a6481d4d-7901-4b19-a573-2fa3986d5bcb/public_url"><img src="https://images.credly.com/images/f25ec9d4-c59d-49b9-944a-f160012e81cd/image.png" alt="Linux Unhatched (Cisco)" title="Linux Unhatched (Cisco)" width="90"/></a>
  <a href="https://www.credly.com/badges/aeb7c86f-5b13-4839-9562-da47873f7a7c/public_url"><img src="https://images.credly.com/images/7cf036b0-c609-4378-a7be-9969e1dea7ab/blob" alt="AWS Knowledge: Cloud Essentials (AWS)" title="AWS Knowledge: Cloud Essentials (AWS)" width="90"/></a>
</p>

<!-- PORTSWIGGER:START -->
## 🧪 PortSwigger Web Security Academy

Road to **Burp Suite Certified Practitioner**. Level: **Newbie**, updated 2026-12-19.

| Level | Progress | Labs |
| --- | --- | --- |
| 🟢 Apprentice | `███░░░░░░░░░░░░░░░░░` 14% | 9 / 64 |
| 🔵 Practitioner | `░░░░░░░░░░░░░░░░░░░░` 0% | 0 / 174 |
| 🟣 Expert | `░░░░░░░░░░░░░░░░░░░░` 0% | 0 / 41 |
| **Total** | `█░░░░░░░░░░░░░░░░░░░` 3% | **9 / 279** |

**BSCP exam readiness:** not ready yet

| Mystery labs | Practice exam | Practitioner labs (all topics) | Specific labs |
| --- | --- | --- | --- |
| 0 / 5 | 0 / 1 | 0 / 23 | 0 / 8 |
<!-- PORTSWIGGER:END -->

## 🧰 Tech stack & arsenal

### ⚔️ Security
![Burp Suite](https://img.shields.io/badge/Burp_Suite-FF6633?style=for-the-badge&logo=burpsuite&logoColor=white)
![ZAP](https://img.shields.io/badge/ZAP-00549E?style=for-the-badge)
![Semgrep](https://img.shields.io/badge/Semgrep-2F7D4F?style=for-the-badge&logo=semgrep&logoColor=white)
![Trivy](https://img.shields.io/badge/Trivy-1904DA?style=for-the-badge&logo=trivy&logoColor=white)
![gitleaks](https://img.shields.io/badge/gitleaks-E34234?style=for-the-badge)
![nuclei](https://img.shields.io/badge/nuclei-4B0082?style=for-the-badge)
![ffuf](https://img.shields.io/badge/ffuf-333333?style=for-the-badge)
![sqlmap](https://img.shields.io/badge/sqlmap-1F6E43?style=for-the-badge)
![jwt_tool](https://img.shields.io/badge/jwt_tool-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)

### 🧪 Backend testing
![Java 21](https://img.shields.io/badge/Java_21-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![REST](https://img.shields.io/badge/REST-005571?style=for-the-badge)
![gRPC](https://img.shields.io/badge/gRPC-244C5A?style=for-the-badge)
![Apache Kafka](https://img.shields.io/badge/Apache_Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)
![Postman](https://img.shields.io/badge/Postman-FF6C37?style=for-the-badge&logo=postman&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-336791?style=for-the-badge&logo=postgresql&logoColor=white)

### ⚙️ Platform & CI
![GitLab CI/CD](https://img.shields.io/badge/GitLab_CI%2FCD-FC6D26?style=for-the-badge&logo=gitlab&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Gradle](https://img.shields.io/badge/Gradle-02303A?style=for-the-badge&logo=gradle&logoColor=white)
![Nexus](https://img.shields.io/badge/Nexus-1B1C30?style=for-the-badge&logo=sonatype&logoColor=white)
![Jenkins](https://img.shields.io/badge/Jenkins-D24939?style=for-the-badge&logo=jenkins&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)

<!--
## 🤝 Contributions   (add once there are merged upstream PRs: semgrep-rules, garak/PyRIT, Juice Shop)
## ✍️ Writing         (add links to write-ups: "BOLA → regression test", etc.)
-->
