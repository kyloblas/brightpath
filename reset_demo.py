"""
BrightPath Training — Demo Reset Script
----------------------------------------
Restores all memory files and database to their original state.
Run before a demo or after testing to start fresh.

Usage:  python reset_demo.py
"""

import shutil
import sqlite3
import os
from pathlib import Path

BASE    = Path(__file__).parent
MEMORY  = BASE / "memory"
BACKUP  = BASE / "memory_backup"
DB      = BASE / "brightpath.db"

def reset():
    print("\n🔄 BrightPath Demo Reset")
    print("─" * 40)

    # ── 1. Restore memory files ────────────────────────────────────────
    if not BACKUP.exists():
        print("❌ No backup folder found. Run this script once first to create backups.")
        print("   Creating backup now from current memory files...")
        BACKUP.mkdir(exist_ok=True)
        for f in MEMORY.glob("*.md"):
            shutil.copy2(f, BACKUP / f.name)
        print(f"   ✓ Backup created at {BACKUP}")
        print("   Run the script again after testing to restore from this backup.")
        return

    restored = []
    for f in BACKUP.glob("*.md"):
        dest = MEMORY / f.name
        shutil.copy2(f, dest)
        restored.append(f.name)

    print(f"✓ Memory files restored: {', '.join(restored)}")

    # ── 2. Clear database ──────────────────────────────────────────────
    if DB.exists():
        conn = sqlite3.connect(DB, timeout=10)
        c = conn.cursor()
        c.execute("DELETE FROM events")
        c.execute("DELETE FROM tasks")
        c.execute("DELETE FROM crm_log")
        # Reset auto-increment counters
        c.execute("DELETE FROM sqlite_sequence WHERE name IN ('events','tasks','crm_log')")
        conn.commit()
        conn.close()
        print("✓ Database cleared — events, tasks, crm_log tables emptied")
    else:
        print("  No database found — nothing to clear")

    print("─" * 40)
    print("✅ Reset complete — system is ready for demo\n")


def create_backup():
    """Create or overwrite the backup from current memory files."""
    BACKUP.mkdir(exist_ok=True)
    for f in MEMORY.glob("*.md"):
        shutil.copy2(f, BACKUP / f.name)
    print(f"✓ Backup created/updated at {BACKUP}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--backup":
        print("\n📦 Creating fresh backup of current memory files...")
        create_backup()
        print("Done.\n")
    else:
        reset()
