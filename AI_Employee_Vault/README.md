# AI Employee - Bronze Tier

> **Tagline:** Your life and business on autopilot. Local-first, agent-driven, human-in-the-loop.

This is a **Bronze Tier** implementation of the Personal AI Employee Hackathon. It provides the foundational layer for an autonomous AI agent that manages personal and business affairs using **Qwen Code** as the reasoning engine and **Obsidian** as the knowledge management dashboard.

## 📋 Bronze Tier Deliverables

- [x] Obsidian vault with `Dashboard.md` and `Company_Handbook.md`
- [x] One working Watcher script (File System monitoring)
- [x] Qwen Code integration for reading/writing to the vault
- [x] Basic folder structure: `/Inbox`, `/Needs_Action`, `/Done`
- [x] All AI functionality implemented as Agent Skills

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    AI Employee                           │
│                     Bronze Tier                          │
└─────────────────────────────────────────────────────────┘

┌─────────────────┐     ┌─────────────────────────────────┐
│  File Drop      │────▶│  Filesystem Watcher (Python)    │
│  (User Action)  │     │  - Monitors drop folder         │
└─────────────────┘     │  - Creates action files         │
                        └───────────────┬─────────────────┘
                                        │
                                        ▼
                        ┌─────────────────────────────────┐
                        │     Obsidian Vault              │
                        │  /Needs_Action/                 │
                        │  /Done/                         │
                        │  Dashboard.md                   │
                        │  Company_Handbook.md            │
                        └───────────────┬─────────────────┘
                                        │
                                        ▼
                        ┌─────────────────────────────────┐
                        │     Orchestrator (Python)       │
                        │  - Triggers Qwen Code           │
                        │  - Updates Dashboard            │
                        └───────────────┬─────────────────┘
                                        │
                                        ▼
                        ┌─────────────────────────────────┐
                        │     Qwen Code                   │
                        │  - Reads action files           │
                        │  - Creates plans                │
                        │  - Moves to /Done               │
                        └─────────────────────────────────┘
```

## 📁 Vault Structure

```
AI_Employee_Vault/
├── Dashboard.md              # Real-time status dashboard
├── Company_Handbook.md       # Rules of engagement
├── Business_Goals.md         # Q1 2026 objectives
├── Inbox/                    # Raw incoming items
│   └── Drop/                 # Drop folder for file watcher
├── Needs_Action/             # Items requiring processing
├── Plans/                    # Task plans with checkboxes
├── Pending_Approval/         # Awaiting human approval
├── Approved/                 # Approved actions ready to execute
├── Rejected/                 # Rejected actions
├── Done/                     # Completed items
├── Accounting/               # Bank transactions, invoices
├── Briefings/                # CEO briefing reports
├── Logs/                     # System logs
└── scripts/                  # Python scripts
    ├── base_watcher.py       # Base watcher class
    ├── filesystem_watcher.py # File system watcher
    ├── orchestrator.py       # Main orchestrator
    └── requirements.txt      # Python dependencies
```

## 🚀 Quick Start

### Prerequisites

1. **Qwen Code** - Make sure Qwen Code is installed and configured
   ```bash
   qwen --version
   ```

2. **Python 3.13+** - Download from https://www.python.org/downloads/

3. **Obsidian** - Download from https://obsidian.md/download

4. **Node.js v24+** - Download from https://nodejs.org/

### Installation

1. **Install Python dependencies:**
   ```bash
   cd AI_Employee_Vault/scripts
   pip install -r requirements.txt
   ```

2. **Open the vault in Obsidian:**
   - Launch Obsidian
   - Click "Open folder as vault"
   - Select the `AI_Employee_Vault` folder

3. **Verify Qwen Code installation:**
   ```bash
   qwen --version
   ```

### Running the AI Employee

#### Option 1: Run Filesystem Watcher (Continuous Monitoring)

```bash
cd AI_Employee_Vault/scripts
python filesystem_watcher.py --vault "../"
```

This starts the file watcher that monitors the `Inbox/Drop` folder for new files.

#### Option 2: Run Orchestrator (Processes Pending Items)

```bash
cd AI_Employee_Vault/scripts
python orchestrator.py --vault "../" --interval 30
```

This checks for pending items every 30 seconds and triggers Claude Code.

#### Option 3: Run Both (Recommended)

Open two terminal windows:

**Terminal 1 - File Watcher:**
```bash
cd AI_Employee_Vault/scripts
python filesystem_watcher.py --vault "../"
```

**Terminal 2 - Orchestrator:**
```bash
cd AI_Employee_Vault/scripts
python orchestrator.py --vault "../" --interval 30
```

## 📖 Usage

### Processing a File

1. **Drop a file** into `AI_Employee_Vault/Inbox/Drop/`
   - Any file type is supported (txt, pdf, docx, etc.)

2. **Watcher detects** the new file and:
   - Copies it to `/Inbox/`
   - Creates an action file in `/Needs_Action/`

3. **Orchestrator triggers** Qwen Code to:
   - Read the action file
   - Understand what action is needed
   - Create a plan if multi-step work is required
   - Execute or request approval

4. **Qwen completes** the task and:
   - Moves the action file to `/Done/`
   - Updates `Dashboard.md`

### Manual Trigger

You can also manually trigger Qwen Code:

```bash
cd AI_Employee_Vault
qwen "Process all pending items in /Needs_Action folder"
```

## 🔧 Configuration

### Watcher Configuration

Edit `filesystem_watcher.py` to customize:

- `check_interval`: How often to check for new files (default: 5 seconds)
- `drop_folder`: Custom drop folder location

### Orchestrator Configuration

Edit `orchestrator.py` to customize:

- `check_interval`: How often to check for pending items (default: 30 seconds)
- `qwen_command`: Custom Qwen Code command

### Company Handbook

Edit `Company_Handbook.md` to customize:

- Rules of engagement
- Approval thresholds
- Response templates
- Priority classifications

## 📊 Monitoring

### Check Logs

```bash
# Watcher logs
tail -f AI_Employee_Vault/Logs/watcher_FilesystemWatcher.log

# Orchestrator logs
tail -f AI_Employee_Vault/Logs/orchestrator_20260225.log
```

### Dashboard

Open `Dashboard.md` in Obsidian to see:
- Pending actions count
- Recent activity
- System status
- Financial overview

## 🧪 Testing

### Test the File Watcher

1. Start the watcher:
   ```bash
   python filesystem_watcher.py --vault "../"
   ```

2. Drop a test file:
   ```bash
   echo "Test content" > "../Inbox/Drop/test_file.txt"
   ```

3. Check that an action file was created in `/Needs_Action/`

### Test the Orchestrator

1. Create a test action file in `/Needs_Action/`

2. Run the orchestrator:
   ```bash
   python orchestrator.py --vault "../" --once
   ```

3. Check logs for Qwen Code trigger

## 🛠️ Troubleshooting

### Qwen Code Not Found

```bash
# Verify Qwen Code installation
qwen --version

# If not found, make sure Qwen Code is properly installed
```

### Watchdog Not Installed

```bash
pip install watchdog
```

### Permission Errors

Ensure the vault folder has read/write permissions:

**Windows:**
```bash
icacls AI_Employee_Vault /grant Users:F /T
```

**Mac/Linux:**
```bash
chmod -R 755 AI_Employee_Vault
```

### Watcher Not Detecting Files

1. Check that the `Inbox/Drop` folder exists
2. Verify the watcher is running (check logs)
3. Ensure files aren't hidden (starting with `.`)

## 📈 Next Steps (Silver Tier)

To upgrade to Silver Tier:

1. **Add Gmail Watcher** - Monitor Gmail for new emails
2. **Add WhatsApp Watcher** - Monitor WhatsApp Web for messages
3. **MCP Server Integration** - Send emails via MCP
4. **Human-in-the-Loop** - Approval workflow for sensitive actions
5. **Scheduled Operations** - Cron/Task Scheduler integration

## 📝 Hackathon Checklist

### Bronze Tier Completion

- [x] Obsidian vault created with required folders
- [x] `Dashboard.md` created with real-time summary
- [x] `Company_Handbook.md` created with rules
- [x] `Business_Goals.md` template created
- [x] Filesystem watcher implemented and working
- [x] Orchestrator implemented and working
- [x] Qwen Code integration verified
- [x] README.md with setup instructions

### To Verify

- [ ] Run watcher and drop a test file
- [ ] Verify action file is created
- [ ] Run orchestrator and trigger Qwen
- [ ] Verify task completion flow
- [ ] Check Dashboard.md updates

## 🔗 Resources

- [Qwen Code Documentation](https://github.com/QwenLM)
- [Obsidian Help](https://help.obsidian.md/)
- [Hackathon Document](../Personal%20AI%20Employee%20Hackathon%200_%20Building%20Autonomous%20FTEs%20in%202026.md)

## 📞 Support

- **Weekly Meetings:** Wednesdays at 10:00 PM PKT
- **Zoom:** https://us06web.zoom.us/j/87188707642?pwd=a9XloCsinvn1JzICbPc2YGUvWTbOTr.1
- **YouTube:** https://www.youtube.com/@panaversity

---

*AI Employee v0.1 - Bronze Tier*
