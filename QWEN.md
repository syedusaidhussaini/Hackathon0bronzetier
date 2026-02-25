# Personal AI Employee Hackathon - Project Context

## Project Overview

This is a **Bronze Tier** hackathon project focused on building a "Digital FTE" (Full-Time Equivalent) - an autonomous AI employee that manages personal and business affairs 24/7. The project uses **Claude Code** as the reasoning engine and **Obsidian** as the knowledge management dashboard.

**Tagline:** *Your life and business on autopilot. Local-first, agent-driven, human-in-the-loop.*

## Architecture

The system follows a **Perception → Reasoning → Action** architecture:

| Layer | Component | Purpose |
|-------|-----------|---------|
| **Perception** | Python Watcher Scripts | Monitor Gmail, WhatsApp, filesystems for new items |
| **Reasoning** | Claude Code | AI reasoning engine that processes tasks |
| **Memory/GUI** | Obsidian Vault | Local Markdown storage and dashboard |
| **Action** | MCP Servers | Model Context Protocol for external actions |

## Directory Structure

```
Hackathon0bronzetier/
├── .qwen/skills/           # Qwen skills (browsing-with-playwright)
├── .git/                   # Git repository
├── skills-lock.json        # Skills version lock file
└── Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md  # Main documentation
```

## Key Concepts

### Digital FTE vs Human FTE

| Feature | Human FTE | Digital FTE |
|---------|-----------|-------------|
| Availability | 40 hours/week | 168 hours/week (24/7) |
| Monthly Cost | $4,000–$8,000+ | $500–$2,000 |
| Ramp-up Time | 3–6 months | Instant |
| Annual Hours | ~2,000 hours | ~8,760 hours |

### Watcher Pattern

Lightweight Python scripts that continuously monitor inputs:

- **Gmail Watcher**: Monitors unread/important emails
- **WhatsApp Watcher**: Monitors messages with keywords (urgent, asap, invoice, payment)
- **Filesystem Watcher**: Monitors drop folders for new files

### Ralph Wiggum Loop

A persistence pattern that keeps Claude Code working autonomously until tasks are complete by intercepting exit attempts and re-injecting prompts.

### Human-in-the-Loop (HITL)

For sensitive actions (payments, sending messages), Claude writes approval request files to `/Pending_Approval/` instead of acting directly. User moves files to `/Approved/` to execute.

## Obsidian Vault Structure

The vault uses this folder structure:

```
Vault/
├── Inbox/              # Raw incoming items
├── Needs_Action/       # Items requiring processing
├── In_Progress/<agent>/ # Items being worked on (claim-by-move rule)
├── Pending_Approval/   # Awaiting human approval
├── Approved/           # Approved actions ready to execute
├── Rejected/           # Rejected actions
├── Done/               # Completed items
├── Plans/              # Task plans with checkboxes
├── Briefings/          # CEO briefing reports
├── Accounting/         # Bank transactions, invoices
└── Updates/ or Signals/ # Cloud-to-local sync (Platinum tier)
```

## Key Files

| File | Purpose |
|------|---------|
| `Dashboard.md` | Real-time summary of bank balance, pending messages, active projects |
| `Company_Handbook.md` | Rules of engagement (e.g., "Flag payments over $500") |
| `Business_Goals.md` | Q1 objectives, revenue targets, key metrics |
| `Plan.md` | Multi-step task plans with checkboxes |

## Hackathon Tiers

### Bronze Tier (Current Focus)
- Obsidian vault with Dashboard.md and Company_Handbook.md
- One working Watcher script (Gmail OR filesystem)
- Claude Code reading/writing to vault
- Basic folder structure: /Inbox, /Needs_Action, /Done
- All AI functionality as [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)

### Silver Tier
- 2+ Watcher scripts (Gmail + WhatsApp + LinkedIn)
- Auto-post to LinkedIn for sales generation
- Plan.md creation with reasoning loop
- One working MCP server
- Human-in-the-loop approval workflow
- Basic scheduling via cron/Task Scheduler

### Gold Tier
- Full cross-domain integration (Personal + Business)
- Odoo accounting integration via MCP
- Facebook/Instagram/Twitter integration
- Weekly Business Audit with CEO Briefing
- Error recovery and audit logging
- Ralph Wiggum loop for autonomous completion

### Platinum Tier
- Cloud deployment (24/7 always-on)
- Work-Zone Specialization (Cloud drafts, Local approves)
- Vault sync via Git/Syncthing
- Odoo on Cloud VM with HTTPS

## Prerequisites

| Component | Version | Purpose |
|-----------|---------|---------|
| Claude Code | Active subscription | Primary reasoning engine |
| Obsidian | v1.10.6+ | Knowledge base & dashboard |
| Python | 3.13+ | Sentinel scripts & orchestration |
| Node.js | v24+ LTS | MCP servers & automation |
| GitHub Desktop | Latest | Version control |

## Available Skills

### browsing-with-playwright

Browser automation via Playwright MCP server for web scraping, form submission, and UI testing.

**Start Server:**
```bash
bash .qwen/skills/browsing-with-playwright/scripts/start-server.sh
```

**Stop Server:**
```bash
bash .qwen/skills/browsing-with-playwright/scripts/stop-server.sh
```

**Verify:**
```bash
python .qwen/skills/browsing-with-playwright/scripts/verify.py
```

See `.qwen/skills/browsing-with-playwright/SKILL.md` for full documentation.

## MCP Servers

| Server | Capabilities | Use Case |
|--------|--------------|----------|
| filesystem | Read, write, list files | Built-in for vault operations |
| email-mcp | Send, draft, search emails | Gmail integration |
| browser-mcp | Navigate, click, fill forms | Payment portals, web automation |
| calendar-mcp | Create, update events | Scheduling |
| slack-mcp | Send messages, read channels | Team communication |

## Development Conventions

1. **All AI functionality as Agent Skills**: Modular, reusable skill definitions
2. **Single-writer rule**: Only one agent writes to Dashboard.md
3. **Claim-by-move rule**: First agent to move item to `/In_Progress/<agent>/` owns it
4. **Secrets never sync**: `.env`, tokens, sessions stay local
5. **Markdown-first**: All state stored as `.md` files with YAML frontmatter

## Weekly Meetings

**Research and Showcase Meeting Every Wednesday at 10:00 PM PKT**

- **Zoom:** https://us06web.zoom.us/j/87188707642?pwd=a9XloCsinvn1JzICbPc2YGUvWTbOTr.1
- **Meeting ID:** 871 8870 7642
- **Passcode:** 744832
- **YouTube:** https://www.youtube.com/@panaversity

First meeting: Wednesday, January 7th, 2026

## Resources

- [Claude Code Agent Skills Documentation](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Ralph Wiggum Loop Pattern](https://github.com/anthropics/claude-code/tree/main/.claude/plugins/ralph-wiggum)
- [MCP Server Documentation](https://github.com/AlanOgic/mcp-odoo-adv)
- [Oracle Cloud Free VMs](https://www.oracle.com/cloud/free/)
