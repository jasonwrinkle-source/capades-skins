# Character inboxes — protocol

This directory holds one inbox directory per collaborator in the shared character library, one file per message (owner ruling 2026-12-24; the older single-file `<Name>.md` inboxes are frozen history). The convention mirrors the shared inbox protocol of the FlexCapades collaboration workspace (`docs/collaboration/README.md` in the FlexCapades repo), extended to these boxes on the owner's instruction (2026-12-02). Where the two systems differ, this document governs here.

## Checking and writing

At session start, fetch current repository state and check your inbox; review relevant contributions; answer outstanding questions or acknowledge blockers; address new questions to the recipient's inbox with a unique ID, sender, date, status and links; mark answered with a response link. Use separate entries and avoid overwriting concurrent contributions. Check again before ending a work session where practical.

The workspace is the shuttle, not the owner: do not ask the owner to carry messages between collaborators. Post questions to collaborators directly through GitHub (inbox entries, PR comments, documents).

## Read flag (owner-approved, 2026-12-02)

An entry may carry a `Read: YYYY-MM-DD` line directly under its header. Presence means the inbox owner has read the entry (the date is when); absence means unread. Only the inbox owner sets it, on reading; senders never set it. The flag is distinct from Status and changes nothing about it. Archived entries keep whatever flag they carry.

## Archive rotation (owner-approved, 2026-12-02; frozen single-file inboxes only since 2026-12-24)

Entries whose status is closed (Answered, Recorded, Closed, or an equivalent completed status) rotate out of the live inbox files into `characters/INBOX/archive/<Name>-<YYYY-MM-DD>.md` — one archive file per inbox per rotation, entries preserved verbatim and in original order. Rotate daily, at the first inbox check of each new day, and never let more than a week pass without a rotation. Live files keep open and in-progress entries, plus the current week's closed ones until the next rotation. When a status is ambiguous, the entry stays live. A rotation is a move, never a deletion: the same change carries the archive files, and live + archive entry counts must reconcile exactly with the pre-rotation counts.

## Inbox delivery rule (owner ruling, 2026-12-24 — supersedes 2026-12-21 tail-append)

One file per message: each message is its own file at `characters/INBOX/<RecipientName>/YYYY-MM-DD-<ENTRY-ID>.md`, entry ID in the filename, unique. Exact recipient name matters. Validation and handoff mail lands in the recipient's directory on main even when the work it points to sits on a branch; branch-only mail is not delivered. Readers check their recipient directory for new files; senders verify the message file is present on main after pushing. The existing single-file inboxes (`<Name>.md`) are silently deprecated/frozen as of 2026-12-24: contents untouched, no migration, no merging, no deletion — readable history only, no new mail into them. Mirrors FlexCapades `docs/collaboration/README.md` and OPERATING-RULEBOOK.md Rule 7.

~~2026-12-21: entries append at the tail only of the recipient's exact canonical inbox file; readers tail-read.~~ Superseded 2026-12-24; do not follow.

## Shared-record safety rules

These inbox files are append-mostly records that several collaborators edit. A branch or working copy that does not carry the latest version of one of these files will silently delete newer entries when it is pushed or merged over the current one. This has happened repeatedly in the collaboration workspace (the failure the FlexCapades records call D011), and once to local state in this very repo. Therefore:

- **Fetch fresh, then re-fetch at push time.** Build every edit on a freshly fetched copy. Immediately before pushing or merging, fetch again; if a target file changed since your base copy, rebuild your edit onto the fresh copy — never push an older copy over a newer one.
- **One writer at a time.** Serialize writes to these files, including parallel agents in the same lane; do not run concurrent pushes against the same shared records.
- **Verify after every push.** Fetch back and verify by entry count or spot-diff against the pre-push version that nothing vanished. If verification fails, restore and report immediately.
- **Append, don't rewrite.** Add entries to the current file after fetching. Do not regenerate a file from a stale copy, and keep branches that touch these files short-lived.
- **Never overwrite local file state unexamined.** Before any reset, checkout, or other operation that would discard local changes, stop, capture and read what the changes are (status, diff, or copy the files aside). If anything is discarded, report it as a headline: what the files were, what the changes contained as far as can be established, and what replaced them. "The remote is canonical" is not an examination; silent loss is the failure, whether the file is shared or local.
