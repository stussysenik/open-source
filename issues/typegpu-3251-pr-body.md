Fixes #3251

## Problem

`getAutoConversionRank` treated any two array schemas as compatible because both have `type: 'array'`. Element count and element type were never compared, so passing one array type where another was expected silently emitted invalid WGSL.

## Fix

It now throws a `WgslTypeError` naming both types, per the maintainer's decision on the issue. Multi-value unification stays permissive for comptime consumers.

## Changes

- Compare element count and undecorated element type; separately created equal schemas still match.
- A mismatched candidate rules out only that candidate, not the whole search.
- Move the comparison into a comptime-free leaf to avoid a module cycle.

## Tests

12 new. Red on main (7 fail / 5 pass), green with fix (12/12). Full unit suite 211 files / 3154 tests in source mode and 170 files / 2655 against built packages; types, style and circular-deps clean. Not run: browser project.

## Still open

Untyped nested literals with mismatched inner lengths still emit invalid WGSL; closing that needs a generator-level change.

Note: I used an AI coding assistant (OpenCode) while working on this.
