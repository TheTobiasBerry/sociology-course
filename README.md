# Sociology · The Unwritten Rules

This repository contains the complete 33-file Claude Code handoff for the Spring 2027 course. The archive is encrypted because it includes district materials, assessments, keys and teacher links. The teacher holds the passphrase separately.

## Open the course

Clone the repository. Keep the passphrase file outside the clone. With Python 3 and GnuPG installed, run this command from the repository root.

```sh
python3 open_course.py
```

Enter the passphrase at the local prompt. The script verifies the encrypted file, decrypts it, unpacks the bundle into `private/course` and checks the course structure. It refuses to overwrite an existing workspace. Alternatively, extract the teacher's original ZIP directly into `private/course`.

## Continue in Claude Code

Read the instructions in CLAUDE.md. Open `private/course/START_HERE.md` after extraction. The saved design links open in Canva with appropriate account access. Course files include a 91-slot plan, five hubs, the first unit's lessons, assessments, teacher materials, print backups, and snapshots of three decks.

Never publish the unlocked folder, student information, passphrase or teacher links. Git ignores decrypted work here. Back up changes privately. The encrypted archive is a snapshot and will not update automatically.
