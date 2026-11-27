# Software Mansion candidates — current-main validation (raw evidence)

Date: 2026-11-18. Read-only research via `gh` / `gh api`. No clone, fork,
commit, push, PR, issue comment or reviewer reply. No code was edited.

Scope: 10 repos named in the task. Recent = issue created on or after
2026-10-20, PRs excluded (`pull_request` key absent). Ages are whole days from
2026-11-18. Every "still broken" claim below quotes the file fetched from
`ref=main` at research time; every rejection by PR/claim lists the exact
evidence.

Known-stale controls re-confirmed:
- `react-native-svg#3074` (TS Fabric imports) is FIXED on main —
  `src/fabric/NativeSvgViewModule.ts` now imports
  `import type { CodegenTypes, TurboModule } from 'react-native'`;
  `src/fabric/UseNativeComponent.ts` uses `CodegenTypes.Float`, etc.
  The private `react-native/Libraries/...` imports named in that issue are gone.
- `react-native-executorch#1581` is FIXED — merged PR #1586 (2026-11-02)
  generates the version summary and supported-model list in `llms.txt`
  via `docs/scripts/tasks/fix-llms-txt.mjs` and `llms-txt-models.mjs`.

## 1. Open issues created since 2026-10-20 (recent first, PRs excluded)

### byegl

### radon-ide

### react-native-audio-api
- #1463 — created 2026-11-17 (age 1d) — comments 1 — ConvolverNode: compute the impulse response tail in large blocks — labels: feature-request — assignee: -
- #1447 — created 2026-11-15 (age 2d) — comments 1 — Android: `decodeAudioData` is slow for Ogg Vorbis since 1.0 (MediaCodec path, ~30× real time on a Pixel 8) — labels: bug, android — assignee: -
- #1438 — created 2026-11-12 (age 5d) — comments 1 — iOS: freed decode/node buffers stay in phys_footprint (malloc keeps large blocks) — decodeAll can hold ~2.7× the decoded size — labels: bug, ios — assignee: -
- #1433 — created 2026-11-11 (age 6d) — comments 4 — Incremental decoding: read decoded PCM in chunks from JS — labels: feature-request — assignee: -
- #1416 — created 2026-11-06 (age 11d) — comments 0 — [Android] AudioRecorder reopens a disconnected input stream with no limit: a re-route on every open (Samsung, concurrent capture) loops hundreds of times a minute and records nothing — labels: bug, android — assignee: maciejmakowski2003
- #1388 — created 2026-11-02 (age 16d) — comments 0 — [Android] Recording interruptions without audio focus (observeRecordingInterruptions / isRecordingSilenced) — labels: feature-request, android — assignee: -
- #1363 — created 2026-10-26 (age 23d) — comments 0 — Audio Recorder : set a max recording duration — labels: feature-request — assignee: maciejmakowski2003
- #1358 — created 2026-10-22 (age 27d) — comments 7 — Android: audio focus listener posts to a dead looper after JS reload, interruptions (calls) are missed — labels: bug, android — assignee: -

### react-native-executorch
- #1629 — created 2026-11-10 (age 8d) — comments 1 — feat(core,llm): support ArrayBuffer, custom ModelDataLoader, and external .ptd weights in loadModel — labels: feature request, core — assignee: barhanc
- #1617 — created 2026-11-05 (age 12d) — comments 0 — Require react-native-blob-util >=1.0.0 (Xcode 27 iOS build failure) — labels: platform: ios, dependencies — assignee: msluszniak
- #1614 — created 2026-11-05 (age 13d) — comments 1 — Add LFM3 Omni model — labels: model — assignee: barhanc
- #1609 — created 2026-11-05 (age 13d) — comments 1 — Pre-1.0: test builds across versions and production setups — labels: test — assignee: msluszniak
- #1608 — created 2026-11-04 (age 13d) — comments 0 — Check the CoreAI backend — labels: platform: ios, performance, idea — assignee: -
- #1581 — created 2026-10-27 (age 21d) — comments 0 — Improve discoverability of up-to-date info for AI assistants — labels: idea, user exp — assignee: msluszniak
- #1568 — created 2026-10-22 (age 27d) — comments 0 — Add reranker models — labels: model, feature request — assignee: -
- #1567 — created 2026-10-22 (age 27d) — comments 0 — Add speaker embeddings — labels: model, feature request — assignee: -
- #1566 — created 2026-10-22 (age 27d) — comments 1 — Add speech noise suppression — labels: model, feature request — assignee: -
- #1565 — created 2026-10-22 (age 27d) — comments 0 — Add wake word / keyword spotting — labels: model, feature request — assignee: -
- #1564 — created 2026-10-22 (age 27d) — comments 0 — [Models] - Aggregated issue — labels: model — assignee: msluszniak
- #1563 — created 2026-10-22 (age 27d) — comments 1 — Add decision models (d1-omni, Laya, basal) — labels: model, feature request, idea — assignee: barhanc
- #1562 — created 2026-10-22 (age 27d) — comments 0 — Add time-series forecasting (Timestral, TimesFM 3) — labels: model, feature request, idea — assignee: -
- #1561 — created 2026-10-22 (age 27d) — comments 0 — Add EmbeddingGemma 2 multimodal embeddings — labels: model, feature request — assignee: -
- #1560 — created 2026-10-22 (age 27d) — comments 1 — Add speaker diarization (Nemotron 3 Diarization) — labels: model, feature request — assignee: barhanc
- #1559 — created 2026-10-22 (age 27d) — comments 0 — Add YOLOE open-vocabulary detection — labels: model, feature request — assignee: -
- #1558 — created 2026-10-22 (age 27d) — comments 0 — Add Parakeet-based streaming STT (Nemotron ASR Streaming 0.6B) — labels: model, feature request — assignee: -

### react-native-gesture-handler
- #4701 — created 2026-11-17 (age 0d) — comments 1 — [iOS] Consider caching `accessibilityLabel` for RNGestureHandlerButton — labels: Missing info, Platform: iOS — assignee: -
- #4700 — created 2026-11-17 (age 1d) — comments 1 — [iOS] Touchable ignores taps on nested Text after selectable was toggled — labels: Missing info, Platform: iOS — assignee: -
- #4670 — created 2026-11-04 (age 13d) — comments 6 — [Android] v3 `ReanimatedSwipeable` takes over a vertical scroll in a React Native list once the finger drifts 10 dp sideways — labels: Platform: Android — assignee: -
- #4656 — created 2026-10-29 (age 19d) — comments 1 — Jest: with the hook API, raw touch events fired under a `GestureDetector` don't reach ancestors under Testing Library 14 — labels: Platform: Android, Platform: iOS — assignee: -
- #4622 — created 2026-10-20 (age 28d) — comments 4 — [Android] `Touchable` doesn't call onPress when you tap on a` TextInput editable={false}` child — labels: Missing info, Platform: Android, Missing repro — assignee: -

### react-native-reanimated
- #11360 — created 2026-11-16 (age 1d) — comments 2 — SET: read the content offset of native containers from their Fabric state — labels: Missing repro, Missing info, Maintainer issue — assignee: -
- #11359 — created 2026-11-16 (age 1d) — comments 1 — [Bundle Mode] A Worklet runtime that throws during Fast Refresh leaves the runtimes with different module versions — labels: Missing repro, Platform: Android, Platform: iOS — assignee: -
- #11358 — created 2026-11-16 (age 1d) — comments 1 — Opacity restoration after a layout animation can overwrite a React opacity commit — labels: Missing repro, Platform: Android — assignee: -
- #11357 — created 2026-11-16 (age 1d) — comments 1 — [Android] Animated fontSize below 0.005 rounds to 0 and crashes text layout — labels: Missing repro, Platform: Android, Missing info — assignee: -
- #11344 — created 2026-11-15 (age 3d) — comments 0 — [Worklets] The 4-slot RetainingSerializableStore chunk raises memory against 4.7.1 — labels: Area: Performance, Maintainer issue, lib: Worklets — assignee: -
- #11340 — created 2026-11-14 (age 4d) — comments 0 — A React commit on one surface pauses Reanimated commits on every surface: animations on another surface stutter, freeze, or keep a stale frame — labels: Platform: Android, Repro provided — assignee: -
- #11313 — created 2026-11-10 (age 7d) — comments 0 — [Worklets] Bundle Mode: Metro cache hits skip writing .worklets files, causing ENOENT — labels: Platform: Android, Platform: iOS, Platform: Web, Repro provided — assignee: -
- #11311 — created 2026-11-10 (age 7d) — comments 0 — [SET] A layout change of the target during a built-in transition starts the move again — labels: Maintainer issue, Area: Shared Element Transitions — assignee: -
- #11310 — created 2026-11-10 (age 7d) — comments 1 — [SET] The first screen push after app start shows a jump when the main thread stalls — labels: Maintainer issue, Area: Shared Element Transitions — assignee: -
- #11307 — created 2026-11-10 (age 7d) — comments 0 — [SET] A shared view does not follow a native sheet container on Android — labels: Maintainer issue, Area: Shared Element Transitions — assignee: -
- #11297 — created 2026-11-10 (age 8d) — comments 0 — [SET] Refactor candidates in the core: start decision, finish outcome, one progress path — labels: Maintainer issue, Area: Shared Element Transitions — assignee: -
- #11296 — created 2026-11-10 (age 8d) — comments 0 — [SET] A timed progress animation animates only the style keys that it returns at progress 0 — labels: Maintainer issue, Area: Shared Element Transitions — assignee: -
- #11295 — created 2026-11-10 (age 8d) — comments 0 — [SET] A change of a mounted `sharedTransitionStyle` builder registers again only for `fadeContent()` — labels: Maintainer issue, Area: Shared Element Transitions — assignee: -
- #11289 — created 2026-11-10 (age 8d) — comments 0 — [SET][iOS] A new native view for an endpoint during a back swipe is not followed — labels: Platform: iOS, Maintainer issue, Area: Shared Element Transitions — assignee: -
- #11288 — created 2026-11-10 (age 8d) — comments 0 — [SET][Android] Shared transitions between the screen and a `Modal` — labels: Platform: Android, Maintainer issue, Area: Shared Element Transitions — assignee: -
- #11287 — created 2026-11-10 (age 8d) — comments 0 — [SET] A discarded render leaves a shared transition config in the native-ID maps — labels: Maintainer issue, Area: Shared Element Transitions — assignee: -
- #11286 — created 2026-11-10 (age 8d) — comments 0 — [SET] Timed and swipe-driven transitions interpolate some transform matrices differently — labels: Maintainer issue, Area: Shared Element Transitions — assignee: -
- #11285 — created 2026-11-10 (age 8d) — comments 0 — [SET] An active boundary around a navigator hides the boundaries of its screens — labels: Maintainer issue, Area: Shared Element Transitions — assignee: -
- #11284 — created 2026-11-10 (age 8d) — comments 0 — [SET] Follow-up work after 4.8.0 — labels: Maintainer issue, Area: Shared Element Transitions — assignee: -
- #11239 — created 2026-11-09 (age 9d) — comments 1 — [Worklets 0.10.1] Debug SIGABRT: createSerializableNonWorkletFunction reads fun.length / args[1] with misaligned argc on bound functions (Hermes) — labels: Missing repro, Platform: iOS — assignee: -
- #11232 — created 2026-11-08 (age 10d) — comments 1 — [Android][Fabric] SIGABRT (scudo invalid chunk state on free) in AnimatedPropsRegistry::update from the animation frame callback, 4.7.1 — labels: Missing repro, Platform: Android, argent-cloud — assignee: -
- #11214 — created 2026-11-07 (age 11d) — comments 0 — [Web] Exiting and custom entering animations keep stale pixel sizes after a window resize — labels: Platform: Web, Repro provided — assignee: -
- #11154 — created 2026-11-05 (age 13d) — comments 0 — [CI] The Argent Cloud workflow posts no verdict: "Post the comment on the issue" hands the argent-cloud CLI `GITHUB_TOKEN`, which the latest CLI doesn't read — labels: Repro provided — assignee: -
- #11153 — created 2026-11-05 (age 13d) — comments 0 — The runtime-tests driver takes the iOS path when `--serial` is given without `--platform android` — labels: Platform: Android, Repro provided — assignee: -
- #11152 — created 2026-11-05 (age 13d) — comments 0 — The runtime-tests driver calls a Metro that answers `/status` after more than a second a stale process and exits — labels: Platform: Android, Platform: iOS, Repro provided — assignee: -
- #11151 — created 2026-11-05 (age 13d) — comments 1 — [Android] Inside a `Modal`, Reanimated commits during the draw pass that #9072 keeps it out of — labels: Platform: Android, Repro provided — assignee: -
- #11150 — created 2026-11-05 (age 13d) — comments 0 — [Android] Reanimated keeps a finished Activity, through its decor view, while the React instance lives on — labels: Platform: Android, Repro provided — assignee: -
- #11149 — created 2026-11-05 (age 13d) — comments 1 — [Android] A worklet gets only the last payload of an event dispatched off the UI thread — labels: Platform: Android, Repro provided — assignee: -
- #11148 — created 2026-11-05 (age 13d) — comments 0 — [Jest] The `__tests__` TypeScript project fails to type-check, and no `type:check` script runs it — labels: Repro provided — assignee: -
- #11147 — created 2026-11-05 (age 13d) — comments 0 — Animated styles stay on the old view when a component that drops its ref renders a new host view — labels: Platform: Android, Repro provided — assignee: -
- #11145 — created 2026-11-05 (age 13d) — comments 0 — [Worklets 0.13] Worklets that capture RN callbacks are never freed (strong serializableMappingCache entries) — labels: Platform: iOS, Repro provided — assignee: -
- #11123 — created 2026-11-03 (age 14d) — comments 1 — [iOS][4.5] PropsRegistryGarbageCollector 500 ms interval keeps app busy while inactive - Detox never idles during system Face ID prompt — labels: Platform: iOS, Repro provided — assignee: -
- #11121 — created 2026-11-03 (age 15d) — comments 3 — [Android][Fabric] ANR deadlock: getSettledUpdates allocates JSI values while holding the animated-props registry lock — labels: Missing repro, Platform: Android, Missing info, argent-cloud — assignee: -
- #11106 — created 2026-11-02 (age 16d) — comments 2 — Android: keyboard height remains stale when IME disappears without a closing animation — labels: Missing repro, Platform: Android, Missing info — assignee: -
- #11089 — created 2026-10-30 (age 19d) — comments 2 — [Web] `exiting` layout animation restarts CSS animations running in the view's subtree — labels: Platform: Web, Repro provided — assignee: -
- #11088 — created 2026-10-29 (age 19d) — comments 0 — Keyed Animated.View with entering/exiting retains native memory on every remount (Fabric, 4.5.1–4.5.5): ~24 KB per remount, never released — labels: Platform: Android, Platform: iOS, Repro provided — assignee: -
- #11087 — created 2026-10-29 (age 19d) — comments 3 — [Android] SIGSEGV releasing frame callbacks in AnimationFrameBatchinator::flush (worklets 0.13.0) — labels: Missing repro, Platform: Android, Missing info — assignee: -
- #11082 — created 2026-10-29 (age 19d) — comments 2 — `getAnimatedStyle` is typed `(): void` since 4.6.0 (published types describe the web stub) — labels: Platform: Android, Platform: iOS, Repro provided — assignee: -
- #11061 — created 2026-10-29 (age 20d) — comments 1 — A focused install of an example app cannot bundle it: `babel-plugin-module-resolver` is declared only at the root — labels: Platform: Android, Platform: iOS, Repro provided — assignee: -
- #11060 — created 2026-10-29 (age 20d) — comments 0 — [Windows] The runtime-tests driver cannot start `yarn` or `android/gradlew` — labels: Platform: Android, Repro provided — assignee: -
- #11059 — created 2026-10-29 (age 20d) — comments 1 — [Windows] fabric-example's `compileRuntimeTests*` tasks cannot start `hermesc`, so `assembleReleaseRuntimeTests` fails — labels: Platform: Android, Repro provided — assignee: -
- #11036 — created 2026-10-27 (age 22d) — comments 0 — Events only a worklet handles are still dispatched to JavaScript, to `dummyListener` — labels: Platform: Android, Platform: iOS, Repro provided, argent-cloud — assignee: -
- #11027 — created 2026-10-26 (age 22d) — comments 2 — Bundle Mode: importForwarding.relativePaths ['src'] also matches node_modules/react-native-reanimated/src and crashes — labels: Platform: iOS, Repro provided — assignee: tjzel
- #10982 — created 2026-10-23 (age 25d) — comments 0 — CSS transitions: explicit transitionProperty doesn't match props renamed by the props builder (objectFit, gap, inset) — labels: Maintainer issue — assignee: -
- #10981 — created 2026-10-23 (age 26d) — comments 0 — `useAnimatedProps` throws for a plain object with a value property — labels: Platform: iOS, Repro provided — assignee: tshmieldev
- #10972 — created 2026-10-22 (age 26d) — comments 0 — [Worklets][Web] Vitest is taken for Jest, so `requestAnimationFrame` becomes a `setTimeout` — labels: Platform: Web, Repro provided — assignee: -
- #10960 — created 2026-10-22 (age 27d) — comments 0 — Rare SIGSEGV in GWP-ASan backtrace recording on x86_64 Android when the UI runtime compiles JS — labels: Platform: Android, Maintainer issue, lib: Worklets — assignee: -
- #10931 — created 2026-10-21 (age 28d) — comments 0 — Worklets 0.13.1 cherry-pick thread — labels: Maintainer issue — assignee: -
- #10924 — created 2026-10-20 (age 28d) — comments 0 — Memory leak on idle — labels: Platform: iOS, Repro provided — assignee: -

### react-native-screens
- #5261 — created 2026-11-17 (age 0d) — comments 2 — [iOS 26] Shared header background distorts circular custom content above 38pt — labels: missing-info, platform:ios, missing-repro — assignee: -
- #5253 — created 2026-11-17 (age 1d) — comments 1 — [Android] formSheet keyboard lift pushes a below-status-bar sheet into the status bar (resting height and lift use different container heights) — labels: platform:android, missing-repro — assignee: -
- #5251 — created 2026-11-17 (age 1d) — comments 2 — [Android] TextInput in a native-stack screen is never autofilled: the screen's views stay "not laid out" after attach — labels: missing-info, platform:android, missing-repro — assignee: -
- #5249 — created 2026-11-17 (age 1d) — comments 0 — [iOS] scrollEdgeEffects are not applied when the screen's ScrollView mounts after the screen — labels: platform:ios, repro-provided — assignee: -
- #5246 — created 2026-11-16 (age 1d) — comments 0 — [Android] Scroll view inside a FormSheet with `fitToContents` doesn't scroll — labels: platform:android, repro-provided — assignee: -
- #5245 — created 2026-11-16 (age 1d) — comments 1 — [iOS] FormSheet does not present when another FormSheet closes in the same render — labels: platform:ios, missing-repro, argent-cloud — assignee: -
- #5244 — created 2026-11-16 (age 1d) — comments 1 — [Android] FormSheet with `preventNativeDismiss` closes and opens again on swipe down, instead of snapping back — labels: platform:android, missing-repro — assignee: -
- #5209 — created 2026-11-12 (age 5d) — comments 0 — [iOS 26+] Touches on FullWindowOverlay trigger the Liquid Glass press animation of header bar buttons underneath — labels: platform:ios, repro-provided, cr:platform:ios, cr:repro-provided, cr:missing-info — assignee: -
- #5208 — created 2026-11-12 (age 6d) — comments 0 — [iOS] Native header bar-button labels do not respect system text size — labels: platform:ios, repro-provided, cr:platform:ios, cr:repro-provided, cr:missing-repro, cr:missing-info, argent-cloud — assignee: -
- #5207 — created 2026-11-12 (age 6d) — comments 0 — [Android] Default native-stack header title does not follow system font size — labels: platform:android, repro-provided, cr:repro-provided, cr:platform:android, cr:missing-repro, cr:missing-info, argent-cloud — assignee: kkafar
- #5204 — created 2026-11-12 (age 6d) — comments 0 — [iOS] Header options (e.g. large title color) not applied while a modal is presented over a screen with an active header search bar — labels: platform:ios, repro-provided, cr:platform:ios, cr:repro-provided — assignee: -
- #5203 — created 2026-11-11 (age 7d) — comments 0 — [iOS 17/18, Stack v4] Minimal back button keeps the previous title's width when the stack mounts with two screens at once — labels: platform:ios, repro-provided, cr:platform:ios, cr:repro-provided — assignee: -
- #5202 — created 2026-11-11 (age 7d) — comments 0 — [Android] Crash on pop when a view moves just before it — labels: platform:android, repro-provided, cr:repro-provided, cr:platform:android — assignee: -
- #5190 — created 2026-11-10 (age 8d) — comments 2 — [iOS] Header title room loses a side safe-area inset twice (iPhone in landscape, folded iPhone Duo) — labels: platform:ios, missing-repro, cr:platform:ios, cr:repro-provided — assignee: -
- #5188 — created 2026-11-09 (age 8d) — comments 2 — [iOS][Stack] Header bar button items need a separate testID / accessibilityIdentifier for XCUITest — labels: missing-info, platform:ios, missing-repro, cr:platform:ios, cr:repro-provided, cr:missing-info — assignee: -
- #5170 — created 2026-11-08 (age 9d) — comments 1 — [iOS] Header bar button taps are lost when the header updates during the tap (every update rebuilds the items) — labels: platform:ios, missing-repro, cr:platform:ios, cr:missing-repro, cr:missing-info — assignee: -
- #5169 — created 2026-11-08 (age 9d) — comments 0 — [iOS] Custom `headerTitle` with `flex: 1` / `width: '100%'` ignores boundaries and overlaps `headerRight` — labels: platform:ios, repro-provided, cr:platform:ios, cr:repro-provided — assignee: -
- #5167 — created 2026-11-07 (age 10d) — comments 0 — [Android] headerSearchBarOptions shows no search icon when the screen renders a nested native stack — labels: platform:android, repro-provided, cr:repro-provided, cr:platform:android — assignee: -
- #5166 — created 2026-11-06 (age 11d) — comments 0 — [iOS 26] Transparent header over a ScrollView keeps its previous appearance after Appearance.setColorScheme (Reduce Transparency on) — labels: platform:ios, repro-provided, cr:platform:ios, cr:repro-provided — assignee: -
- #5158 — created 2026-11-06 (age 12d) — comments 3 — [iOS 26] Navigation bar stays hidden after a back-button dismiss cancelled by preventNativeDismiss over a headerShown: false screen — labels: platform:ios, missing-repro, cr:platform:ios, cr:missing-repro — assignee: -
- #5137 — created 2026-11-04 (age 14d) — comments 1 — [iOS] Status bar forwarding overrides `StatusBar` on RN 0.88 — labels: platform:ios, repro-provided, cr:platform:ios, cr:repro-provided — assignee: -
- #5129 — created 2026-11-03 (age 15d) — comments 1 — [iOS 26+, Stack v4] Main thread hang: RNSSafeAreaView inset loop under opaque large-title header with auto-inset ScrollView — labels: platform:ios, repro-provided, cr:platform:ios, cr:repro-provided, cr:missing-repro, cr:missing-info — assignee: -
- #5126 — created 2026-11-02 (age 15d) — comments 1 — [Android] fitToContents formSheet stays partly under the keyboard after its content shrinks — labels: platform:android, repro-provided, cr:repro-provided, cr:platform:android, cr:missing-repro, cr:missing-info — assignee: -
- #5125 — created 2026-11-02 (age 16d) — comments 3 — [iOS 27.2] Synchronous header subview state updates animate pending layout changes when the navigation bar appears during a push — labels: platform:ios, missing-repro, cr:platform:ios, cr:repro-provided, cr:missing-repro, cr:missing-info — assignee: -
- #5121 — created 2026-11-01 (age 17d) — comments 2 — iOS Fabric + Mac Catalyst: EXC_BAD_ACCESS and malloc-guard aborts during stack screen teardown (RN 0.88.1, screens 4.30.1) — labels: missing-info, platform:ios, missing-repro, platform:web, cr:platform:ios, cr:missing-repro, cr:missing-info — assignee: -
- #5119 — created 2026-10-31 (age 18d) — comments 1 — [Android] formSheet: a screen pushed on a stack nested in the sheet can't drag the sheet — labels: platform:android, repro-provided, cr:repro-provided, cr:platform:android — assignee: -
- #5117 — created 2026-10-30 (age 19d) — comments 1 — [Android] System.loadLibrary("rnscreens") can silently fail after a split-only install when RN starts lazily — labels: platform:android, missing-repro, cr:platform:android, cr:missing-repro — assignee: -
- #5107 — created 2026-10-29 (age 20d) — comments 3 — [iOS 26.0][Tabs] Tab titles truncated on first appearance: items are installed before their titles are set (legacy, non-UITab path) — labels: missing-info, platform:ios, missing-repro, cr:platform:ios, cr:missing-repro — assignee: -
- #5079 — created 2026-10-26 (age 22d) — comments 3 — iOS Fabric: a screen moved within a native stack keeps a full-size snapshot over its content (addSnapshotToView never undone on re-mount); page is visible but takes no touches — labels: missing-info, platform:ios, missing-repro, cr:platform:ios, cr:missing-repro, cr:missing-info — assignee: kkafar
- #5075 — created 2026-10-26 (age 22d) — comments 2 — [iOS] Search bar text cleared by an integrated-placement dismissal never reaches JS — onChangeText is not emitted, leaving the uncontrolled field's value permanently stale — labels: platform:ios, repro-provided, cr:platform:ios, cr:repro-provided, cr:missing-repro, cr:missing-info — assignee: Loloekk
- #5063 — created 2026-10-26 (age 23d) — comments 3 — [iOS] `TextInput` with `autoFocus` fires a spurious `onBlur` on mount when native stack animation is `none` or `simple_push` — labels: platform:ios, repro-provided, cr:platform:ios, cr:repro-provided — assignee: -
- #5053 — created 2026-10-25 (age 24d) — comments 1 — [Android][Fabric] freezeOnBlur: two frozen screens make React commit without end on React 19 (react-freeze's thenable never pings) — labels: platform:android, repro-provided, external:react-freeze, cr:repro-provided, cr:platform:android — assignee: -
- #5047 — created 2026-10-23 (age 25d) — comments 2 — [iOS][Fabric] Data race in RNSScreenStackHeaderConfigState::setImageLoader (ThreadSanitizer) — labels: platform:ios, cr:platform:ios — assignee: -
- #5009 — created 2026-10-21 (age 27d) — comments 1 — [iOS] Releasing a full-screen / custom-animation swipe-back snaps the screen to its end position in a frame — labels: platform:ios, repro-provided, cr:platform:ios, cr:repro-provided — assignee: -
- #5003 — created 2026-10-21 (age 28d) — comments 3 — [iOS 26] Changing header right items jumps instead of morphing the Liquid Glass (v4 stack clears rightBarButtonItems on every update) — labels: platform:ios, repro-provided, cr:platform:ios, cr:repro-provided — assignee: -
- #5000 — created 2026-10-21 (age 28d) — comments 11 — iOS 26+: header bar items shift horizontally when the navigation bar first appears above a screen without one — labels: missing-info, platform:ios, missing-repro, cr:platform:ios, cr:missing-repro, cr:missing-info — assignee: -
- #4994 — created 2026-10-20 (age 29d) — comments 4 — [Android] formSheet: a ScrollView mounted after the sheet is laid out drags the sheet down instead of scrolling back up — labels: platform:android, repro-provided, cr:repro-provided, cr:platform:android — assignee: -
- #4991 — created 2026-10-20 (age 29d) — comments 3 — [iOS 26] Scroll edge effect only works on the first tab when Tabs.Host is inside a native-stack screen — labels: missing-info, platform:ios, missing-repro, cr:platform:ios, cr:repro-provided — assignee: -

### react-native-svg
- #3130 — created 2026-11-17 (age 1d) — comments 2 — [iOS Fabric] Every updateProps invalidates the node: nil name/display/mask never compare equal — labels: Missing repro, Missing info — assignee: -
- #3116 — created 2026-11-08 (age 9d) — comments 0 — Every SVG element sends an onLayout event on first layout, even without a handler — labels: Repro provided — assignee: -
- #3114 — created 2026-11-07 (age 11d) — comments 2 — iOS: RNSVGFilter.parseReference never clears dirty, so animated FeGaussianBlur props stop repainting after the first render — labels: Missing repro, Missing info — assignee: -
- #3106 — created 2026-10-31 (age 17d) — comments 0 — [Android] pointerEvents="none" is ignored on Text, TSpan, G and Use — labels: Repro provided — assignee: -
- #3102 — created 2026-10-28 (age 20d) — comments 0 — [Android] toDataURL crashes with "trying to use a recycled bitmap" when a filter is drawn after the Svg detaches — labels: Repro provided — assignee: -
- #3092 — created 2026-10-21 (age 28d) — comments 2 — SvgUri garbles non-ASCII text in base64 data URIs since 15.15.3 — labels: Missing repro, Missing info — assignee: -

### runntime
- #129 — created 2026-11-18 (age 0d) — comments 0 — encodeEstimateDepth throws when its first call lands in another model's warm-up (depth loaded with warmUp: false) — labels: bug, zoo — assignee: -
- #122 — created 2026-11-16 (age 2d) — comments 0 — EmbeddingGemma 2 resizes images with float weights, the reference with torchvision's int16 fixed-point weights — labels: none — assignee: -
- #121 — created 2026-11-14 (age 4d) — comments 0 — GPU tests on Linux run on SwiftShader instead of the real GPU — labels: none — assignee: -
- #118 — created 2026-11-13 (age 5d) — comments 0 — Constant folding: run load-time weight precompute as graph ops on the GPU — labels: enhancement, core, performance — assignee: -
- #117 — created 2026-11-13 (age 5d) — comments 0 — createImageClassifier resizes linearly, MobileNetV4's reference (timm) bicubic with antialias — labels: bug, zoo — assignee: -
- #113 — created 2026-11-12 (age 6d) — comments 0 — Python quantizer cannot write Conv1d and ConvTranspose1d weights — labels: enhancement, high priority — assignee: -
- #103 — created 2026-11-05 (age 13d) — comments 0 — Add a PyTorch-style nn.Transformer to core — labels: none — assignee: -
- #87 — created 2026-10-29 (age 20d) — comments 0 — Check each conv model for Winograd gains — labels: performance, zoo, kernels — assignee: -
- #70 — created 2026-10-27 (age 22d) — comments 0 — Load quantized weights from a plain int format and pack them at load — labels: documentation, enhancement, core, zoo — assignee: chmjkb
- #68 — created 2026-10-26 (age 23d) — comments 0 — Leak checks for a call that throws halfway — labels: core, tests — assignee: -
- #67 — created 2026-10-26 (age 23d) — comments 0 — Leak-check the routes taken without subgroups — labels: core, tests — assignee: -
- #66 — created 2026-10-26 (age 23d) — comments 0 — Leak checks for every zoo model — labels: zoo, tests — assignee: -
- #63 — created 2026-10-26 (age 23d) — comments 0 — Pool: evict unused free buckets on its own — labels: enhancement, core, performance — assignee: -
- #57 — created 2026-10-20 (age 29d) — comments 0 — `d.u32(a / b)` divides in f32 and gives wrong indices on large tensors — labels: bug, core, kernels — assignee: -

### tsover


## 2. Open-PR collision check

All open PRs were fetched with
`gh api repos/software-mansion/<repo>/pulls?state=open&per_page=100 --paginate`
and the complete JSON (title + body) was searched for `#<issue>`,
`issues/<issue>` and `/issues/<issue>` forms for every shortlisted number.
Open PR counts: svg 109, reanimated 231, gesture-handler 10, screens 212,
executorch 6, audio-api 15, runntime 13, byegl 2, radon-ide 7, tsover 5.

| Candidate | PR-title/body hits | Result |
|---|---|---|
| svg#3092 | 0 | no PR |
| svg#3116 | 0 | no PR |
| reanimated#10972 | 0 | no PR |
| reanimated#11153 | 0 | no PR |
| reanimated#11154 | 0 | no PR |
| reanimated#11148 | 0 | no PR |
| reanimated#11313 | 0 | no PR |
| reanimated#11082 | 0 | no PR, but claimed in comments — rejected |
| reanimated#11061 | 0 | no PR, but claimed in comments — rejected |
| gesture-handler#4656 | 0 | no PR, but "Can I work on this?" comment — rejected |
| executorch#1617 | 0 | no PR, but assigned to `msluszniak` — rejected |

Rejected by "I'll work on it" comments (verbatim):
- reanimated#11061, darshpatel1052 2026-11-03: "I'd like to work on this."
- reanimated#11082, EnesKartal 2026-10-30: "I'd like to work on this one."
- gesture-handler#4656, aliassar 2026-11-02: "Can I work on this?"
- gesture-handler#4670, JaydeepAgravat 2026-11-06: "Hi! I'd like to work on this."

Rejected by maintainer disposition:
- gesture-handler#4670 — m-bert 2026-11-10 says the remaining debug-only case
  probably should not be worked around in Gesture Handler; reporter confirmed
  the bundle-mode workaround fixes release builds.
- gesture-handler#4622 — maintainer says upstream react/react-native#59322
  fixes it; reporter "I can confirm that it works."

## 3. Current-main verification of promising issues

### VALIDATED — react-native-svg#3092, SvgUri garbles non-ASCII base64 data URIs

`ref=main`, `src/utils/fetchData.ts:16-22`:

```ts
const decodeBase64Image = (uri: string) => {
  const decoded = decodeURIComponent(uri);
  const splitContent = decoded.split(';')[1].split(',');
  const content = splitContent.slice(1).join(',');

  return atob(content);
};
```

`atob` returns one char per byte; `Café` in a UTF-8 base64 SVG becomes
`CafÃ©`. The 15.15.3 regression came from #2808 replacing
`Buffer.from(content, 'base64').toString('utf-8')` with `atob`. The fix is
a byte-to-UTF-8 decode in this one function (e.g.
`new TextDecoder().decode(Uint8Array.from(atob(content), c => c.charCodeAt(0)))`);
no native code, no device. Comments are bot triage only
(github-actions[bot] 2026-10-21, "minimal reproduction" / "template sections").
No assignee, no PR.

### VALIDATED — react-native-reanimated#10972, Vitest taken for Jest

`ref=main`, `packages/react-native-worklets/src/platformChecker.ts:1-4`:

```ts
'use strict';

export const IS_JEST: boolean =
  typeof globalThis.jest !== 'undefined' || process.env.NODE_ENV === 'test';
```

`ref=main`, `packages/react-native-reanimated/src/common/constants/platform.ts:16-17`:

```ts
export const IS_JEST: boolean =
  typeof globalThis.jest !== 'undefined' || process.env.NODE_ENV === 'test';
```

Both files still use the `NODE_ENV === 'test'` fallback added in #9703.
Vitest sets `NODE_ENV=test` but no `jest` global, so Worklets swaps
`requestAnimationFrame` for a `setTimeout`-based mock in browser mode.
Two one-line changes to `typeof jest !== 'undefined'`. No comments, no
assignee, no PR.

### VALIDATED — react-native-reanimated#11154, Argent Cloud verdict never posted

`ref=main`, `.github/actions/post-argent-cloud-comment/action.yml:36-42`:

```yaml
      env:
        TARGET: ${{ inputs.target }}
        COMMENT_FILE: ${{ inputs.comment-file }}
        SCREENSHOTS: ${{ inputs.screenshots }}
        GITHUB_TOKEN: ${{ inputs.github-token }}
        SIM_ROUTER_API_KEY: ${{ inputs.sim-router-api-key }}
        ARGENT_BACKEND_IP: ${{ inputs.backend-ip }}
```

`ref=main`, `.github/workflows/argent-cloud-issue-repro.yml:661-667`:

```yaml
  comment:
    needs: [plan, reproduce]
    if: ${{ !cancelled() && needs.reproduce.result != 'skipped' && vars.ARGENT_CLOUD_PUBLIC_COMMENTS != 'false' }}
    runs-on: ubuntu-latest
    timeout-minutes: 15
    permissions:
      contents: write
```

Newest `argent-cloud` release (202610271307) reads only
`ARGENT_GITHUB_TOKEN` / `ARGENT_GITHUB_OIDC_TOKEN`; the action still passes
`GITHUB_TOKEN`, and the job still has no `id-token: write`. Fix is one env
key rename (or one permissions line + OIDC env). No comments, no assignee,
no PR.

### VALIDATED — react-native-reanimated#11153, `--serial` ignored without `--platform android`

`ref=main`, `apps/fabric-example/scripts/runtime-tests-server.mts`
(the issue links the pre-rename `.js` path; the file is now `.mts`):

```
141:const PLATFORM = String(args.platform ?? 'ios').toLowerCase();
169:const SERIAL = typeof args.serial === 'string' ? args.serial : null;
2234:if (SHOULD_LAUNCH) {
...
2239:    if (PLATFORM === 'android') {
2240:      const serial = await resolveAndroidDevice();
...
2248:      const device = await resolveSimulator();
```

`--serial` is parsed but only read inside the Android branch; `PLATFORM`
defaults to `ios`, so `node ... --launch --serial <s>` calls `xcrun simctl`.
Small diff: either infer `PLATFORM='android'` when `SERIAL` is set, or fail
fast with a `--serial needs --platform android` message. No comments, no
assignee, no PR.

### VALIDATED — react-native-reanimated#11313, Metro cache hits skip `.worklets` writes

`ref=main`, `packages/react-native-worklets/bundleMode/index.js:64-85`:

```js
function getBundleModeMetroConfig(/** @type {any} */ config) {
  config.serializer.createModuleIdFactory = bundleModeCreateModuleIdFactory;
  config.serializer.polyfillModuleNames = [
    ...(config.serializer.polyfillModuleNames ?? []),
    prepareBundleModePolyfillPath,
  ];

  const currentResolveRequest = config?.resolver?.resolveRequest;
  config.resolver.resolveRequest = (
    /** @type {any} */ context,
    /** @type {string} */ moduleName,
    /** @type {any} */ platform
  ) =>
    bundleModeResolveRequest(
      context,
      moduleName,
      platform,
      currentResolveRequest
    );

  return config;
}
```

No `config.cacheStores` wrapping exists anywhere in the file (the only
`cacheStores` search hit in the repo is none). `generateWorkletFile` writes
`.worklets/<hash>.js` as a transform side effect; a Metro transform cache hit
skips the write, so a second checkout or a reinstall that keeps the Metro
cache gets `ENOENT` / "Failed to get the SHA-1 for ...". The reporter's ~20-line
wrapper treats a hit as a miss when a `.worklets` dependency is missing.
JS-only, no device. No comments, no assignee, no PR. Caveat: the issue itself
flags two open design questions (function-form `cacheStores`, plain-object
`bundleModeMetroConfig` variant), so this is the largest diff in the shortlist.

### REJECTED-ALREADY-FIXED / NOT SMALL — other sampled issues

- svg#3116 (onLayout always dispatched) still exists on main —
  `android/src/main/java/com/horcrux/svg/VirtualView.java:611-622` dispatches
  `SvgOnLayoutEvent` unconditionally, and
  `apple/RNSVGNode.mm:272-288` emits `onSvgLayout` unconditionally under
  Fabric. But the reporter's own fix branch
  (`el-lsan/react-native-svg@fix/onlayout-only-with-handler`) adds
  `mHasOnLayout` plus a `setHasOnLayout` setter and plumbing through the
  native view managers — multi-file native change, not a small TS diff.
  Kept out of the ranked top 5 for that reason.
- svg#3106, #3102, #3114, #3130 — Android Java / ObjC++ native fixes; no TS
  surface. Not verified further (preference is TS/JS/config).
- reanimated#11082 — still broken (`src/jestUtils/index.ts:22-24` is
  `export function getAnimatedStyle() { // NOOP }`, while
  `index.native.ts:349-353` has the real one-arg signature), but
  EnesKartal claimed it in comments. Rejected.
- reanimated#11061 — still broken (`apps/fabric-example/babel.config.js:49`
  loads `'module-resolver'`, `apps/fabric-example/package.json:16-25` does not
  declare `babel-plugin-module-resolver`), but darshpatel1052 claimed it.
  Rejected.
- reanimated#11148 — `packages/react-native-reanimated/__tests__/tsconfig.json`
  still includes only `["."]` and `package.json:32-40` still has no script
  naming it, but the reported failure is 146 errors across 79 test files and
  67 src files. Not a small diff. No comments, no assignee, no PR.
- executorch#1617 — config-only but assigned to `msluszniak`. Rejected.
- gesture-handler — all five recent issues rejected (claim / bot missing-info /
  maintainer says fixed upstream). No candidate.
- audio-api, screens, runntime — all recent issues are native (Android Java/Kotlin,
  iOS ObjC/Swift, Swift kernels) or feature requests; no TS/JS/config bug with
  a clear small diff was found. No candidate.
- byegl (last push 2026-03-10), radon-ide (last push 2026-10-23), tsover
  (last push 2026-06-24) have ZERO issues created since 2026-10-20.
  No candidate in any of the three.

## 4. Contribution gates

| Repo | CONTRIBUTING | PR template | CLA | AI policy | starter labels |
|---|---|---|---|---|---|
| react-native-svg | `CONTRIBUTING.md` — "We prefer small pull requests focused on one change" (L62); TypeScript + eslint/prettier; `yarn test` | `.github/PULL_REQUEST_TEMPLATE.md` — Summary, Test Plan, Compatibility table, checklist | none found | none found | `good first issue`, `help wanted` |
| react-native-reanimated | no top-level CONTRIBUTING in tree | `.github/PULL_REQUEST_TEMPLATE.md` — **mandatory AI preamble**: "This pull request was authored by AI on behalf of <handle>"; changelog fragment required | none found | AI disclosure required by PR template | `good first issue :tada:` |
| gesture-handler | docs versioned contributing only | `.github/PULL_REQUEST_TEMPLATE.md` | none found | none found | not sampled |
| screens | `guides/CONTRIBUTING.md` | `.github/PULL_REQUEST_TEMPLATE.md` | none found | none found | not sampled |
| executorch | `CONTRIBUTING.md` | `.github/pull_request_template.md` | none found | none found | not sampled |
| audio-api | `CONTRIBUTING.md` | `.github/pull_request_template.md` | none found | none found | not sampled |

No CLA gate and no explicit "no outside PRs" rule was found in any repo
sampled. Reanimated's mandatory AI preamble is a disclosure requirement,
not a ban; owner writes the PR body under our standing rule.

## 5. Merge-latency evidence

Method: `gh api repos/<repo>/pulls?state=closed&per_page=100&sort=updated&direction=desc`,
then `gh api repos/<repo>/pulls/<n>` for each merged PR to obtain `merged_by`
(the list endpoint omits it). Community = `merged_by.login != user.login`.
Latency = `merged_at - created_at` in hours.

- react-native-svg: last 30 community merges, median **236.98 h** all-bot-inclusive;
  median **118.26 h** excluding `*[bot]` authors. 20/40 sampled merges were
  self-merges; 20/40 were community. Last community merge 2026-11-18T14:04:43Z,
  #3131 "docs: fix dead Metro configuration link in USAGE.md" by `farisbasha`,
  merged by `jakex7`. Recent human examples: #3104 (2026-11-17, `Pduhard`),
  #3099 (2026-11-05, `chrfalch`), #3098 (2026-10-29, `chrfalch`). All sampled
  community merges by `jakex7`.
- react-native-reanimated: only **4** community merges in ~80 merged PRs
  sampled from the last 100 closed (36/40 in the first page were self-merges).
  Those 4 have median **1629 h** (~68 days), min 0.30 h, max 1758 h.
  Last community merge 2026-11-18T13:13:17Z, #11404 by `tjzel`, merged by
  `pawicao`; #10455 (2026-11-18) by `jslok`, merged by `tshmieldev`.
  Slow/self-merge-heavy is the main reason reanimated ranks below svg here.

## 6. Verdict for the returning agent

Five validated, unclaimed, no-PR candidates, ranked:

1. `react-native-svg#3092` — TS-only, one function, `fetchData.ts:21`;
   best repo gates and fastest human-community merges.
2. `react-native-reanimated#10972` — two one-line TS changes.
3. `react-native-reanimated#11154` — one-line CI env key.
4. `react-native-reanimated#11153` — one validation in a 2403-line JS driver.
5. `react-native-reanimated#11313` — ~20-line JS Metro wrapper, with design
   questions in the issue body.

Repos with no validated candidate: gesture-handler, screens, audio-api,
runntime, executorch, byegl, radon-ide, tsover (reasons in §3).
