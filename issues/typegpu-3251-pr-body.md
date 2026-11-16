Fixes #3251

## Problem

`getAutoConversionRank` treated any two array schemas as compatible because both have `type: 'array'`. Element count and element type were never compared, so passing one array type where another was expected silently emitted invalid WGSL.

## Fix

It now throws a `WgslTypeError` naming both types, per the maintainer's decision on the issue. Multi-value unification stays permissive for same-length arrays with different element types (comptime consumers), while mismatched lengths always throw — including in untyped nested literals.

## Changes

- Compare element count and undecorated element type; separately created equal schemas still match.
- An array mismatch rules out only that candidate. The implicit pass still gets its turn, so a mixed candidate set can use the pointer conversion.
- The comparison lives in a comptime-free leaf; texture guards are shared in `texturePredicates.ts` so they cannot drift.

## Tests

15 new. Red on main (9 fail / 6 pass), green with fix (15/15). Full unit suite 211 files / 3157 tests, and 170 files / 2658 against built packages; types, style and circular-deps clean. Not run: browser project.

Note: I used an AI coding assistant (OpenCode) while working on this.
