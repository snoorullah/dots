# Portable by containers

**Status:** direction set by the owner, 2026-12-23: "I want everything to be portable. so containerized system." Details below are my proposal. Nothing is built or tested.

## What runs where

| Part | Where | Why |
|---|---|---|
| Broker, records store, orchestrator, inbox service | one long-lived container each | same on any Linux PC with a container engine |
| Each agent run | its own container, removed at the end | nothing is left for the next run |
| Data | encrypted volumes, never in an image | an image can be shared, data can't |
| Logins and keys | outside images and outside agent containers | an image must never hold a secret |
| Desktop app | installed normally, talks to the services' local API | a native app gains little from a container |
| Password prompt for high-impact approvals | the PC itself | a container must not be able to fake or answer it |

## Rules

| Id | Must | Check |
|---|---|---|
| CT-01 | Move to another PC with images, config and an encrypted backup | restore on a clean PC -> works? **yes** |
| CT-02 | Give an agent container no network, no logins and only its listed folders. It reaches only the broker and the model relay, over local sockets | it opens any other address -> works? **no** |
| CT-03 | Never give any agent, bot or lead the container engine's socket | socket visible inside -> **no** |
| CT-04 | Pin every image by digest | a tag moves -> our version changes? **no** |
| CT-05 | Run as a normal user inside, with no extra rights | rights listed inside -> **none** |
| CT-06 | Keep one active copy. Moving is a handover, not two PCs writing | both start -> the second refuses? **yes** |
| CT-07 | Keep a recovery key that works without this PC's security chip | chip lost -> data opens? **yes**, with the recovery key |

## The engine

- **Here today:** Docker 29.8.1, running as root. This account is in the `docker` group, so **any agent running as the owner outside a container can already become root through Docker.**
- **Proposed for agents:** Podman without root, so an escape lands in a normal account. It is not installed. Ubuntu offers 4.9.3, and this PC already has the AppArmor profile for it. Neither has been tested here.
- **The long-lived services** can use the same engine, so there is only one to look after.
- `bwrap` stays the fallback. Its newer copy needs a root step on each PC, which is less portable.
- Containers share the PC's kernel. That is weaker than a virtual machine. `/dev/kvm` exists here if we need one later.

## What changes elsewhere

- The first test runs in a container with fake data, not in `bwrap`. The same escape checks apply.
- "Only on this PC" (BW-11) becomes "one PC at a time". No port is open to other machines unless the owner decides so for the phone app (C11).
