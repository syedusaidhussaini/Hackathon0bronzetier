"""
Orchestrator Module

Main orchestration script for the AI Employee system.
Triggers Qwen Code to process items in the Needs_Action folder
and manages the overall workflow.
"""

import subprocess
import sys
import logging
import json
from pathlib import Path
from datetime import datetime
from typing import List, Optional, Dict, Any
import shutil


class Orchestrator:
    """
    Main orchestrator for the AI Employee system.

    Responsibilities:
    - Monitor Needs_Action folder for pending items
    - Trigger Qwen Code to process items
    - Update Dashboard.md with status
    - Manage task completion flow
    """

    def __init__(self, vault_path: str, qwen_command: str = "qwen"):
        """
        Initialize the orchestrator.

        Args:
            vault_path: Path to the Obsidian vault
            qwen_command: Command to run Qwen Code (default: "qwen")
        """
        self.vault_path = Path(vault_path)
        self.qwen_command = qwen_command
        
        # Folder paths
        self.needs_action = self.vault_path / 'Needs_Action'
        self.done = self.vault_path / 'Done'
        self.plans = self.vault_path / 'Plans'
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.approved = self.vault_path / 'Approved'
        self.logs = self.vault_path / 'Logs'
        self.dashboard = self.vault_path / 'Dashboard.md'
        
        # Ensure directories exist
        for folder in [self.needs_action, self.done, self.plans, 
                       self.pending_approval, self.approved, self.logs]:
            folder.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self._setup_logging()
        
        # Track processed files
        self.processed_files: set = set()
    
    def _setup_logging(self):
        """Setup logging configuration."""
        log_file = self.logs / f'orchestrator_{datetime.now().strftime("%Y%m%d")}.log'
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger('Orchestrator')
    
    def check_needs_action(self) -> List[Path]:
        """
        Check the Needs_Action folder for pending items.
        
        Returns:
            List of .md files that need processing
        """
        pending_items = []
        
        try:
            for file_path in self.needs_action.glob('*.md'):
                if file_path not in self.processed_files:
                    # Check if file contains status: pending
                    content = file_path.read_text()
                    if 'status: pending' in content or 'status:processing' in content:
                        pending_items.append(file_path)
        except Exception as e:
            self.logger.error(f'Error checking Needs_Action folder: {e}')
        
        return pending_items
    
    def check_approved(self) -> List[Path]:
        """
        Check the Approved folder for actions to execute.

        Returns:
            List of approved action files
        """
        approved_items = []

        try:
            for file_path in self.approved.glob('*.md'):
                if file_path not in self.processed_files:
                    approved_items.append(file_path)
        except Exception as e:
            self.logger.error(f'Error checking Approved folder: {e}')

        return approved_items

    def check_pending_approval(self) -> List[Path]:
        """
        Check the Pending_Approval folder for items awaiting human approval.

        Returns:
            List of pending approval files
        """
        pending_approval_items = []

        try:
            for file_path in self.pending_approval.glob('*.md'):
                if file_path not in self.processed_files:
                    pending_approval_items.append(file_path)
        except Exception as e:
            self.logger.error(f'Error checking Pending_Approval folder: {e}')

        return pending_approval_items
    
    def trigger_qwen(self, prompt: str) -> bool:
        """
        Trigger Qwen Code to process items.

        Args:
            prompt: The prompt to give Qwen Code

        Returns:
            True if Qwen completed successfully, False otherwise
        """
        self.logger.info(f'Triggering Qwen Code with prompt: {prompt[:100]}...')

        try:
            # Change to vault directory
            original_dir = Path.cwd()
            import os
            os.chdir(self.vault_path)

            # Run Qwen Code with the prompt using -p flag for non-interactive mode
            # On Windows, use shell=True to find npm-installed commands
            # Use --approval-mode auto-edit to allow file modifications without prompting
            result = subprocess.run(
                f'{self.qwen_command} -p "{prompt}" --approval-mode auto-edit',
                capture_output=True,
                text=True,
                timeout=600,  # 10 minute timeout
                shell=True,   # Required on Windows for npm commands
                creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == 'win32' else 0,
                encoding='utf-8'
            )

            os.chdir(original_dir)

            if result.returncode == 0:
                self.logger.info('Qwen Code completed successfully')
                self.logger.debug(f'Output: {result.stdout[:500]}')
                return True
            else:
                self.logger.error(f'Qwen Code failed: {result.stderr}')
                return False

        except subprocess.TimeoutExpired:
            self.logger.error('Qwen Code timed out after 10 minutes')
            return False
        except FileNotFoundError:
            self.logger.error(f'Qwen Code command not found: {self.qwen_command}')
            self.logger.error('Make sure Qwen Code is installed and configured')
            return False
        except Exception as e:
            self.logger.error(f'Error triggering Qwen Code: {e}')
            return False
    
    def update_dashboard(self, pending_count: int, completed_count: int, approval_count: int = 0):
        """
        Update the Dashboard.md with current status.

        Args:
            pending_count: Number of pending items in Needs_Action
            completed_count: Number of completed items today
            approval_count: Number of items awaiting approval
        """
        try:
            if not self.dashboard.exists():
                self.logger.warning('Dashboard.md not found')
                return

            # Read with UTF-8 encoding to handle emoji characters
            content = self.dashboard.read_text(encoding='utf-8')

            # Update timestamp
            content = content.replace(
                'last_updated: 2026-02-25T00:00:00Z',
                f'last_updated: {datetime.now().isoformat()}Z'
            )

            # Update counts
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if '| **Pending Actions** |' in line:
                    lines[i] = f'| **Pending Actions** | {pending_count} | {"✅ Clear" if pending_count == 0 else "⚠️ Action Needed"} |'
                elif '| **Awaiting Approval** |' in line:
                    lines[i] = f'| **Awaiting Approval** | {approval_count} | {"✅ Clear" if approval_count == 0 else "⚠️ Needs Your Approval"} |'
            
            content = '\n'.join(lines)

            self.dashboard.write_text(content, encoding='utf-8')
            self.logger.info(f'Dashboard updated: {pending_count} pending, {approval_count} awaiting approval, {completed_count} completed')

        except Exception as e:
            self.logger.error(f'Error updating dashboard: {e}')
    
    def process_approved_actions(self, approved_files: List[Path]):
        """
        Process approved action files.
        
        Args:
            approved_files: List of approved action file paths
        """
        for file_path in approved_files:
            try:
                self.logger.info(f'Processing approved action: {file_path.name}')
                
                # Read the action file to determine what to do
                content = file_path.read_text()
                
                # For Bronze tier, we just log and move to Done
                # Silver/Gold tiers would execute actual MCP actions here
                
                # Move to Done
                dest_path = self.done / file_path.name
                shutil.move(str(file_path), str(dest_path))
                
                self.logger.info(f'Moved {file_path.name} to Done')
                self.processed_files.add(str(file_path))
                
            except Exception as e:
                self.logger.error(f'Error processing approved action {file_path}: {e}')
    
    def run_once(self) -> bool:
        """
        Run one iteration of the orchestration loop.

        Returns:
            True if work was done, False otherwise
        """
        work_done = False

        # Check for pending items
        pending_items = self.check_needs_action()

        if pending_items:
            self.logger.info(f'Found {len(pending_items)} pending items')

            # Create prompt for Qwen
            item_names = ', '.join([f.name for f in pending_items])
            prompt = f"""Process these pending items in the Needs_Action folder: {item_names}

For each item:
1. Read the content and understand what action is needed
2. Create a plan in the Plans folder if multi-step work is required
3. Take appropriate action or create approval requests
4. Move completed items to the Done folder

Follow the Company_Handbook.md rules of engagement.
"""

            # Trigger Qwen
            if self.trigger_qwen(prompt):
                work_done = True

                # Mark items as processed
                for item in pending_items:
                    self.processed_files.add(str(item))

        # Check for approved actions
        approved_items = self.check_approved()

        if approved_items:
            self.logger.info(f'Found {len(approved_items)} approved actions')
            self.process_approved_actions(approved_items)
            work_done = True

        # Update dashboard with counts from all folders
        pending_count = len(self.check_needs_action())
        approval_count = len(self.check_pending_approval())  # Files in Pending_Approval folder
        self.update_dashboard(pending_count, 0, approval_count)

        return work_done
    
    def run_continuous(self, check_interval: int = 30):
        """
        Run the orchestrator in continuous mode.
        
        Args:
            check_interval: Seconds between checks (default: 30)
        """
        self.logger.info(f'Starting Orchestrator in continuous mode')
        self.logger.info(f'Vault path: {self.vault_path}')
        self.logger.info(f'Check interval: {check_interval}s')
        
        import time
        
        try:
            while True:
                self.run_once()
                time.sleep(check_interval)
        except KeyboardInterrupt:
            self.logger.info('Orchestrator stopped by user')
        except Exception as e:
            self.logger.error(f'Fatal error: {e}', exc_info=True)
            raise


def main():
    """Main entry point for the orchestrator."""
    import argparse

    parser = argparse.ArgumentParser(description='AI Employee Orchestrator')
    parser.add_argument('--vault', type=str, required=True, help='Path to Obsidian vault')
    parser.add_argument('--qwen', type=str, default='qwen', help='Qwen Code command')
    parser.add_argument('--interval', type=int, default=30, help='Check interval in seconds')
    parser.add_argument('--once', action='store_true', help='Run once and exit')

    args = parser.parse_args()

    orchestrator = Orchestrator(
        vault_path=args.vault,
        qwen_command=args.qwen
    )

    if args.once:
        orchestrator.run_once()
    else:
        orchestrator.run_continuous(check_interval=args.interval)


if __name__ == '__main__':
    main()
