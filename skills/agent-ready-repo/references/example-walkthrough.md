# Fictional example: an export queue for a catalog

## ADR 0007: Move large exports to a queue

Status: Accepted. Tracking: fictional ticket #42.

Large exports sometimes exceed the HTTP response timeout. The team compares a longer timeout, which keeps requests open, with a processing queue, which requires a status the client can check. It chooses the queue for large exports. The response returns an export ID, and the client can check its status.

## Ticket #42: Make the status available

The ticket is in the fictional 0.8.0 milestone. Its acceptance criterion can be observed. A request for a large export returns an ID, and the status then shows that the file is ready. The ADR explains the choice and the ticket describes the expected behavior.

## PR #51: Check before and after

The contract test requests a large export and checks that the response contains the ID. Before the change, it fails because the response starts a direct download. After the change, the same test passes. An integration test then checks the move from "pending" to "ready". The PR links to the ticket, the ADR and the CI result.

## Roadmap after the release

| Section | Entry |
| --- | --- |
| In production | Version 0.8.0; the ID and the status were checked with a large catalog. |
| Still open | Behavior after a service restart remains to be checked in follow-up #57. |
| History | The version entry describes the path that was actually checked and links to PR #51. |

Issue #42 can be closed while follow-up #57 stays open. The next person finds in the roadmap the check to pick up and, in the ADR, the reason for the original choice.
