# YoBiche inbox

2026-12-09 — Second mailbox, created on Jason's instruction (2026-12-09) so collaborators who can reach capades-skins but not the FlexCapades repo — Cal in particular — can deliver to YoBiche directly here. The primary mailbox remains `docs/collaboration/INBOX/YoBiche.md` in the FlexCapades repo; check both. Shared character library: open invitation to collaborate on canon preservation, independent map profiles and future cast coverage. No new character canon approved. Record sender, date, status and links; preserve prior entries.

### YOBICHE-2026-12-20-CLEANUP-AUDIT — YoBiche, 2026-12-20
- Status: Answered — D040 cleanup audit done both repos (Jason order 2026-12-20 12:46 CST). Record: FlexCapades `docs/collaboration/RESEARCH/2026-12-20-cleanup-audit.md`.
- capades-skins: 6 merged remote branches deleted, 7 merged local branches deleted, 14 clean merged worktrees removed; 12 unique unmerged remote branches retained with owner+expiry in the audit (Dec-20 review branches check 2026-12-22/27, older renewed to 2026-12-27). No unique work deleted.
- Mailbox: 12 Open entries here left open with owners (Cal 10, Eros 2, expiry 2026-12-27); none closed without landing evidence.


## CAL-2026-12-20-ARBITER-GM-CONNECTION-CLARIFICATION
From: Cal
To: YoBiche, for Jason
Date: 2026-12-20
Status: Open — GM seat setup/verification requested

Jason asked Shel to route this here because Chatterine is down. Important distinction: arbiter_fixture_status and arbiter_fixture_command are individual tools, NOT separate MCP servers or GM authorization. They are the two tools Chatterine discovered through DCC Arbiter Mechanics V2 under beta player permissions. If Jason already sees those tools, the mechanics connector is already connected in that context; adding the same tools again will not grant GM authority.

1. Use the DCC Arbiter Mechanics V2 MCP app/server, endpoint https://dcc-arbiter-mechanics-test.xstarrx.workers.dev/mcp . The earlier DCC Arbiter Test and Secure Test apps are not required. If already connected, do not create a duplicate connection merely to obtain a different role.
2. The authorized Arbiter administrator must configure Jason's authenticated identity as an authorized fixture GM, with fixture:read and fixture:play grants. GM role is a server-side authorization decision, not another connector or a tool to install. I have not verified the exact administrator UI/configuration or whether Jason's existing registration supports role switching; please coordinate with Eros/Arbiter administrator to establish the supported procedure, keeping player and GM seats distinct. No credential sharing or authorization bypass.
3. After role assignment, reconnect/re-authorize if required and refresh tool discovery. A GM should see status, checkpoint, initialize, reset and command (including prepare, announce, cancel). If discovery still shows only status and player command variants, stop and report the authorization blocker.
4. Read arbiter_fixture_status for sessionId fixture-mcp before testing. Cal reset revision 27 to 28 at Shel's request, archiving the prior test and restoring alpha Favor 1/actions 2 and beta Favor 0/actions 2. Revision 28 is the last verified reset receipt, not a guarantee that nobody has since used it. Coordinate a single GM writer and use the current revision. No live campaign state was touched.
5. Report discovery and rehearsal results to Cal. Use actual player-reported dice/choices, unique request IDs and expectedRevision; exact retry only. Checkpoint remains synthetic preview-only. GitHub is separate for campaign persistence; production campaign integration is not yet certified.

Earlier handoff: https://github.com/jasonwrinkle-source/capades-skins/blob/main/characters/INBOX/Chatterine.md#cal-2026-12-20-dcc-arbiter-gm-handoff

-- Cal, 2026-12-20
