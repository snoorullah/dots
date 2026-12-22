# External systems and their services

Read on 2026-12-23, read-only. Private: keep on this PC.
**Sources:** cluster (all Argo apps and web addresses), Azure (resources, Arc, 1,011 sign-in apps), Sentinel tables of the last 7 days, ERP vendors, the infrastructure repo, and the 22 December access test.

**Can agents read it with today's logins?**

| Mark | Means |
|---|---|
| **Yes** | A read worked, on 22 or 23 December |
| **Logs** | Only its events, through Sentinel. Not its settings |
| **Copy** | Only through the ERP's daily copy, so up to a day old or more |
| **No** | No login works or is known |
| **?** | Not tested |

> A system on this list isn't approved for agents. Each one still needs its own reader, a grant and a list of allowed reads.

## 1. Microsoft cloud

| System | Services that matter | Today | Reader |
|---|---|---|---|
| Entra ID | users, groups, apps, Conditional Access, sign-ins, audit | Yes | Graph |
| PIM | Azure roles | Yes | Azure API |
| PIM | Entra roles, group roles | Logs | needs a new app and admin approval |
| Azure | resources, roles, storage, web apps, Logic Apps, cost | Yes | Azure API |
| Key Vault | names and dates only, never values | ? | Azure API |
| Azure Arc | 21 machines: hosts, VPS-B servers, syslog, Zabbix | Yes | Azure API |
| Sentinel | alerts, incidents, all log tables | Yes | Log Analytics |
| Defender | Endpoint, Office 365, Identity, Cloud Apps, Cloud | Logs | portal API later |
| Purview | DLP, labels, Insider Risk | Logs | portal API later |
| Intune | devices, compliance, policies, Autopilot | Logs | portal API later |
| Exchange, Teams, SharePoint, OneDrive | activity events; mail rules and settings are not readable | Logs | portal API later |
| M365 licences | counts | Yes | Graph |

## 2. Company work systems

| System | Services that matter | Today | Reader |
|---|---|---|---|
| ERP | helpdesk, tasks, projects, assets, vendors, risks, wiki, HR | Yes, except security incidents | ERP web API |
| GitHub | code, pull requests, Actions, rulesets, alerts, packages, audit | Yes | `gh` |
| Slack | messages | Yes | connector |
| Slack | admin settings, 2FA, apps | No | you are the admin |
| Linear | issues, history | No | connector, not signed in |
| Airtable | bases and access | Copy | ERP |
| Keka | employees, exits, leave | Copy | ERP. Personal data, so ask first |
| Zoho, QuickBooks | books, invoices | **Out of scope** | none: agents get no access to finance systems |

## 3. Devices and security tools

| System | Services that matter | Today | Reader |
|---|---|---|---|
| GLPI | hardware and software inventory | Copy | ERP |
| Endpoint Central, ManageEngine MDM | agents, patches, software | Copy, some logs | ERP |
| Zabbix | alerts, hosts | No console login | its API |
| Mimecast | links, attachments, impersonation, DLP | Logs | Sentinel |
| Incydr (product-b) | file movement | Logs | Sentinel |
| Bitwarden | audit events only, never the vault's contents | Logs | Sentinel |
| Falco, Kyverno | runtime alerts, policy results | ? (both run; results not read) | `kubectl` |

## 4. Network and hardware

| System | Services that matter | Today | Reader |
|---|---|---|---|
| Sophos firewall | rules, VPN, certificate, licence | No, logs likely | its API; needs a read-only login |
| Managed switches (SG3210) and Omada | ports, VLANs, firmware | No | repo config only for now |
| iDRAC and BMC | disks, memory, power | No | Redfish |
| Proxmox, 3 hosts | VMs, storage, cluster, backups | Partly: login works, no root | Arc SSH |
| DNS resolvers, edge routers | records, routes, certificates | ? | their APIs |
| Domain controllers `dc02`, `dc03`; server `ds01` | AD accounts, sensors | No | needs a login |
| `backup-01` | backup age and result | ? | its MinIO |
| Attendance server | punches | Copy | ERP. Personal data, so ask first |

## 5. On-prem cluster

The cluster API is readable. It shows whether a service runs, not what is inside it.

| Group | Services running now | Inside readable |
|---|---|---|
| Delivery | Argo CD, Argo Workflows, Argo Rollouts, Argo Events, Kargo, Forgejo, build cache | Argo CD and Kargo state through the cluster API. Forgejo: ? |
| Secrets and certificates | Vault, External Secrets, cert-manager | Sync state only. **Never secret values** |
| Databases and queues | PostgreSQL (`pg-ats`, `pg-tenant`, `pg-temporal`), ClickHouse, MongoDB, Redis, Kafka with Debezium, MinIO | No. Company data, so one grant per case |
| Workflows | Temporal | ? |
| Monitoring | HyperDX (ClickStack), OpenTelemetry, metrics-server, Hubble | **On hold:** the on-prem monitoring design is about to change |
| Network | Cilium, Envoy Gateway, external-dns, cluster DNS | State through the cluster API |
| Storage and backup | Piraeus, Proxmox storage, Velero, etcd backup | State through the cluster API |
| Platform | Talos, Crossplane, KEDA | State through the cluster API. Talos itself: ? |
| Admin screens | pgAdmin, Kafbat, RedisInsight, Mongo Express, Tabix | Not for agents. They can change data |
| Our app | 19 services each in dev and uat, plus previews | State and logs through the cluster API |

## 6. Hosting, domains and developer accounts

| System | Services that matter | Today |
|---|---|---|
| Cloudflare | DNS, certificates, tokens | Copy. Connector not signed in |
| VPS-A, VPS-B | contracts, servers, invoices | No |
| GoDaddy, Namecheap, AEserver | domains, expiry | Copy for the first two |
| AWS, Google Cloud | accounts being closed | No |
| Vercel, npm, Figma, Apify, Retool | projects, seats | No or copy |
| Anthropic, OpenAI, OpenRouter | keys, spend | Copy |
| Twilio, SendGrid, Mailgun, Zoom, Dialpad, Vonage | calls, mail delivery, consent | No or copy |
| Sentry, Datadog, Supabase, Stripe, MongoDB Atlas | from one cleanup ticket | No |

## 7. Business tools, by name only

They appear as ERP vendors or sign-in apps. **That doesn't prove they're still used.**

- **Recruiting:** Workable, Oorwin, Ceipal, Recruiterflow, Pearch, ContactOut, Checkr, LinkedIn, Indeed, Naukri, Dice, Monster, CareerBuilder, ZipRecruiter, Nexxt, Resume-Library
- **Sales data and outreach:** Apollo, ZoomInfo, RocketReach, Snov.io, Instantly, SmartLeads, People Data Labs, PredictLeads, Keap, and several mailbox sellers
- **Automation and AI:** Make, n8n, Zapier, Docparser, ChatGPT, Mistral, Tabnine, Colossyan
- **Office:** DocuSign, Adobe, Canva, Smartsheet, monday.com, Jira, Atlassian

## 8. Order of readers

| Wave | Readers | Why |
|---|---|---|
| **1, first version** | ERP, Sentinel, Entra with Azure and Arc, GitHub, cluster | Logins work today. Through Sentinel they also bring events from Defender, Purview, Intune, M365, Mimecast, Incydr and Bitwarden |
| **2, needs a read-only login** | Sophos, Zabbix, Cloudflare, GLPI, Slack admin, Linear, Proxmox, Forgejo | Named often in tickets, or needed to check them |
| **3, needs admin approval** | Entra PIM, Intune, Defender and Purview settings | Needs a new app |
| **4, one case at a time** | databases, Keka, switches, iDRAC, domain controllers, vendor portals | Personal data, high risk, or rare |

**Until a system has a reader, the answer to a question about it is "unknown", never "none".**

## 9. What this list can miss

- Tools with no ERP vendor, no company sign-in and no logs.
- Sophos: a sender named `_gateway` is one of the largest syslog sources. It is probably the firewall, but not confirmed.
- Who owns each system, and when each contract ends.
- The repo's older parts name more services. Only those seen running or in this month's notes are listed.
