---
title: "A Year of Game Development with Claude Code"
date: 2026-11-21T22:14:32+05:00
draft: false
tags: []
ShowToc: true
cover:
  image: "img-2.webp"
  alt: ""
  caption: ""
  relative: true
---

This is not a story about how "AI wrote a game." It is a story about how two collaborators with vastly different strengths built a way to work together. The experiment succeeded: the project now has rules, memory, instrumentation, test benches, and an error log. Every single rule in it came at a cost.

## Introduction

The first concept for SST (Spire Survive Town) was locked in on November 15, 2025. Everything started with the idea of making a game like Frostpunk, a city-builder focused on survival, except instead of a heat-generating crater, the settlement sits atop towering spires protruding from the surface of a Mega-Amoeba.

Instead of freezing cold, the threat is a toxic fog inhabited by monsters. At night, these creatures attack, hunting down citizens and raiding warehouses and production facilities. Later on, I decided that the first game should focus on a single spire that the player can customize themselves, pushing the development of a sprawling multi-spire city and broader world exploration into the sequel.

Narratively, SST is tied to the Soaring Islands universe and serves as an introduction to this world for a new audience. The spires themselves are the petrified pseudopods of the Mega-Amoeba, calcified and severed from the main body after the Ancients tested a devastating weapon.

I don’t know how to program, and early on, neural networks struggled to retain or restore project context across sessions. To solve this, we built a custom template to store changelogs, active tasks, established techniques, and future plans inside a dedicated context file, using Git for version control. The main context file held session-level headlines, while detailed descriptions went into a separate archive file. Looking back, I would have built a distributed archive system right from the start, storing each milestone or case in its own individual file.

## Working Practices with Claude Code

In this project, the human and the agent have almost zero overlap in their strengths and that is precisely what made the partnership work.

To manage project state, we established two core commands:

-    **Update Context**: Claude logs all changes made since the previous context update into the archive file, stages a commit, and pushes the changes to the Git repository.
-    **Restore Context**: Claude reads the archive and the current project context, reviews the changes from the previous session alongside the task list, briefly summarizes where we left off, and proposes what to tackle next.

Over the course of working with Claude Code, we forged a strict set of interaction rules:

-    **Ask questions before implementing anything**: It is always better to clarify everything upfront than to rewrite code later. We need mutual alignment on what we are building and what the expected outcome looks like.
-    **Never make claims about code you haven't read**: After a crash and exit without a context update, Claude once confidently described outdated code. Even though new code had already been written, the assistant assumed its older memory summary was good enough.
-    **Do not launch the game yourself**: Claude occasionally tried running the game to test it, hijacking my desktop. This is especially disruptive in tiling window managers, where opening a new window reflows everything else - for instance, forcing my browser to reload the page I was reading and jump back to the top, leaving me hunting for where I left off.
-    **English only in the codebase; player-facing text goes through localization**: The game supports three languages English, Spanish, and Russian. Occasionally, Claude still tries to write code comments in Cyrillic, which is strictly off-limits.
-    **Clear player saves before testing**: This ensures leftover settings and states don't bleed across automated test sessions.

## A Journal Instead of Memory

Claude has no persistent memory between sessions, so files have to take its place:

-    **Project Journal**: Over nine months, it ballooned to 12,500 lines. At a certain point, nobody neither human nor AI was reading it anymore. We split it up: older entries were moved into an archive, leaving only the last ten sessions in the active file.
-    **System Map**: A architectural overview of how the game is put together. It includes a special section titled "When to Update This File," which flags moments when the map is about to go stale for example, if a new way of assigning tasks to citizens is introduced.
-    **Rulebook**: A living document of lessons learned, each one "paid for with a session" covering how to verify fixes, how to trace root causes, and how to avoid fooling yourself.

## What a Typical Day Looks Like

By autumn, our daily rhythm looked like this:
1. **Morning (around 6:30 AM)**: I play the fresh build compiled after Claude’s overnight run, taking screenshots and annotating directly on them what’s broken or off.
2. **Discussion**: Claude inspects the game logs, diagnoses the root causes, and asks clarifying questions. I answer them while eating breakfast.
3. **Execution**: Claude implements fixes, writes new verification checks, and runs nearly a hundred existing tests to ensure nothing breaks.
4. **Report**: A summary of what was done, how it was verified, and what remains untested.
5. **"Build the releases"** and the loop resets.

At 8:00 AM, I get ready and head to my day job. If Claude is still crunching through tasks, I check the results and trigger builds during my lunch break, without running manual gameplay tests.

1. Around 6:10 PM, I’m usually back home and ready to test the morning build.
2. The loop repeats: test, discuss, plan.
3. Before going to bed, I queue up a heavy, self-contained task that doesn't require my approval or intervention overnight.

Of course, whenever I hit the weekly usage limits on the $20 subscription plan, I switch to testing the latest build and collecting annotated screenshots until the quota resets.

## Development History

During the first few weeks, I used Claude in the browser, manually copying code snippets and pasting them into project files myself. Later, I discovered Claude Code and the ability to delegate direct file manipulation on my machine to the agent.

For several months prior, I had been fleshing out the Game Design Document building mechanics, survival loops, and vertical construction. Initially, I envisioned placing buildings on predefined grid cells along the spire, but I eventually decided players should have the freedom to choose where and how to place structures themselves.

My first hands-on step in Godot was setting up the folder and file hierarchy following official guidelines. Then I assembled the main scene with the starting spire. At the time, the concept involved building across multiple spires, though I later postponed multi-spire networks to the sequel. Fog and clouds were initially built using flat noise maps. Overall, I struggled to work directly inside the engine, even when pasting code from the Claude web chat.

When I first launched Claude Code inside the project directory, it felt like a technical miracle turned up to eleven. That initial shock has mellowed over time, yet every major update still brings surprises and new capabilities that inspire me and make development feel close to magic.

Before installing Claude Code, I spent several weeks chatting with Claude on the free web plan at claude.ai. The titles of those early chats tell the whole story:

-    "Godot Basics"
-    "Setting up Godot on Linux Mint with Nvidia"
-    "3D Engine for Spire Survive Town"
-    "Comparing Paid vs. Free Claude for Game Development"
-    "Claude Instructions for a Godot Project"

On December 14, 2025, I asked: "Think carefully and map out the production plan for the game based on the SST GDD." The response was a conscientious, textbook studio production plan:
-    8 milestones: From core prototype to final polish.
-    Prototype team: 1 full-time programmer, 0.5 game designer, 0.33 3D artist.
-    Prototype budget: ~$10,000–$16,000.Timeline: MVP in 6–9 months, Alpha in 12–15 months, Release in 18–24 months.

Compare that forecast with what actually happened:

Chat Plan (December 2025) - Reality (2026)
Team of 3 people - 1 person + Claude Code
MVP in 6–9 months - Playable demo v0.1.0 in 8 months (Oct 2, 2026)
Part-time 3D artist (0.33 FTE) - Modeled by the author; since late September, scripted by Claude via Blender MCP
Built-in Godot tools - Custom C++ navigation and terrain module
5 Alpha levels - Procedural spire generator + story-driven prologue map

The original plan wasn't wrong about the volume of work, it was wrong about its shape. It assumed a human programmer who inherently knows what to do and writes the code. What happened instead was the reverse: the agent writes the code, while knowing what needs to be done, and verifying whether it was done right, remained squarely on the human.

## Project Status as of October 2026

-    **Procedural Spire**: Customizable geometry featuring a modifier stack, terraces, and basalt columns, built as a custom C++ module.
-    **56 Buildings across 6 categories**: Every building has three distinct 3D models one for horizontal surfaces, one for vertical cliff walls, and a ruined state.
-    **Citizens**: Simulated needs, jobs, morale, illnesses, and shelters, complete with varied character models and animations for core actions.
-    **Physical Courier Logistics**: Real resources hauled physically across the spire.
-    **Atmosphere**: Three distinct fog layers and dynamic weather systems.
-    **Combat**: Nightly waves of three enemy types, defended against with watchtowers, ballistas, and flamethrowers.
-    **Progression**: A 52-node tech tree and 50 narrative events with branching choices.
-    **Story Prologue**: A three-chapter tutorial campaign ("Training") complete with an ending.
-    **Platform Support**: Full gamepad support, three languages (Russian, English, Spanish), and native builds for Linux and Windows.

Monthly commit counts offer a clear pulse of the project's momentum:

Plaintext

Jan  ████ 17
Feb  ███████████████ 75
Mar  ██████████████████████ 111
Apr  ██████████ 49
May  ███████████ 55
Jun  █████ 26
Jul  ███████ 35
Aug  ████████████ 61
Sep  ██████████████ 68
Oct  ████████████ 58   (in 14 days)

Commit count doesn't equal raw work volume. A March commit usually represented a single feature. A September commit meant a session pushed all the way to the root cause using instrumentation and falsifiers. In May, single commits encapsulated entire architectural decomposition phases.

## Tech Stack

Layer - Implementation
Engine - Godot 4.6, custom-built from source with the project's C++ module compiled in. Linux and Windows export templates are also self-compiled.
Game Logic - Strictly typed GDScript: 428 files, ~150,000 lines of code.
octree_pathfinding Module (C++) - Marching Cubes terrain, octree navigation, A* and hierarchical HPA*, funnel path smoothing, infrastructure overlays (walkways, ladders, bridges), and traversability masks.
Graphics - Custom shaders for spire stone and moss, cumulus clouds, cloud sea, grass, and fog. Buildings use the author's trim-sheet textures with weather-driven wetness and cross-section construction stages.
Assets - Blender. Models created manually by the author until Sept 30, 2026; afterward, generated and refined by Claude via Blender MCP scripts.
Audio - Kenney and Freesound (CC0), curated and wired up by Claude according to license terms.
Localization - translations.csv: 2,114 keys × 3 languages.
Dev Environment - Arch Linux, Wayland.
Verification - 98 headless test benches (tools/verify_*.gd) using falsifiers and minimum assertion floors.
Release Pipeline - tools/export_release.sh: template symbol verification, export, archiving, and version stamping.

## Why a Custom C++ Module?

The original plan was standard: Godot, its built-in NavigationServer, and the VoxelTools addon for terrain. Every single one of those hit a wall against the geometry of the world. A spire is a massive vertical structure hundreds of meters tall with sheer cliffs, terraces, and overhangs, and citizens need to traverse its surface in any direction.

Our pathfinding evolution looked like this:Point grid (February) → Grid-based HPA* → NavMesh → C++ Octree (March 19, 2026)

Just one day later, on March 20, we replaced VoxelTools with our own Marching Cubes implementation. The reason was simple: both pathfinding and mesh generation must sample the exact same Signed Distance Field (SDF) using the exact same function. Otherwise, citizens end up walking along one invisible surface while the player sees another.

Claude wrote the module: the initial version was roughly 7,500 lines of C++ generated in a single session. Over the next six months, we profiled and tuned it relentlessly. Today, it sits at around 14,000 lines.

Code Scale by Subsystem

Eventually, the monoliths had to be broken apart. In May 2026, we ran six decomposition phases following a single pattern: heavy managers retain state and public APIs, while execution logic is extracted into stateless RefCounted Flow modules.

File - Before (Lines) - After (Lines)
path_manager.gd - 3,155 - 1,162
citizen_manager.gd - 3,077 - 1,752
enemy.gd - 1,911 - 907
citizen_visual_manager.gd - 1,319 - 488
gamepad_manager.gd - 1,312 - 597

The project's architectural map lives in SYSTEMS.md (~2,300 lines).

## Looking Ahead

A game built largely with a neural network looks decent, but to infuse the visuals with the genuine emotion and atmosphere I want players to feel, I need to hire human artists with real lived experience. That is why this game, and every title that follows, will continue evolving well after launch. I plan to put together a dedicated visual overhaul budget, and once the game earns enough revenue, bring real artists onto the project to elevate the art direction.

![](img-2.webp)

![](img.webp)

![](img-3.webp)
