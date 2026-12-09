# PORTING-INVENTORY (dibuat otomatis oleh docs/tools/gen_inventory.py)

Status per baris: `belum` -> `terdaftar` -> `preview` -> `export` (atau `deviasi` bila perilaku setara dicatat). Tahap target diperkirakan dari nama simbol dan diperiksa saat tahap berjalan.

## Hitungan (dari skrip)

| Kategori | Jumlah |
|---|---|
| class (deklarasi, termasuk duplikat nama) | 39 |
| window.oms* modul | 94 |
| ID efek am_* (definisi Alight) | 316 |
| kunci i18n unik | 287 |
| bahasa i18n | 14 |
| pintasan keyboard bawaan | 13 |
| tipe layer terdeteksi (layer.type===) | 6 |
| format import/ekspor didaftar | 10 |

Bahasa: id(287 kunci), en(287 kunci), zh(287 kunci), ja(99 kunci), ms(99 kunci), th(99 kunci), vi(99 kunci), fil(99 kunci), my(99 kunci), km(99 kunci), lo(99 kunci), tet(99 kunci), pt(99 kunci), ta(99 kunci)

Tipe layer: audio, image, mesh, shape, text, video

Pintasan: playPause, stepBack1, stepForward1, stepBack10, stepForward10, goToStart, goToEnd, undo, redo, save, duplicate, delete, help

Format: .omproj; .amproj; AM Link (QR/jsQR); XML AM; scene native; webm (VP9/MediaRecorder); mp4; png still; json proyek; zip bundle

## Tabel simbol

| Jenis | Nama | Lokasi (baris skrip utama) | Tipe | Padanan Smotion | Tahap | Status |
|---|---|---|---|---|---|---|
| class | EventBus | L1011 | kode GPL | tidak ada | 7 | belum |
| class | MediaAssetRegistry | L1021 | kode GPL | sebagian | 7 | sebagian: tahap 1 (smAssets) |
| class | AnimationEngine | L1417 | kode GPL | sebagian | 7 | sebagian: easing spring/hold/overshoot + per-keyframe (klip & efek) selesai batch 4; keyframe per-properti penuh menunggu tahap 3 |
| class | ProjectDurationPolicy | L1489 | kode GPL | sebagian | 2 | sebagian: reconcile otomatis pada edit struktural (tambah/hapus/duplikat/split/tempel/grup), kamera+grup diabaikan; tidak reconcile saat load proyek lama dan tidak saat durasi manual diubah |
| class | ProjectModel | L1536 | kode GPL | sebagian | 7 | belum |
| class | HistoryManager | L2069 | kode GPL | sebagian | 2 | sebagian: dibatasi 80 langkah/8 MB + dedupe (tahap 1); fitur lanjutan belum |
| class | PausedVideoSeekCoordinator | L2209 | kode GPL | tidak ada | 7 | belum |
| class | OMSDiagnosticsHub | L2620 | kode GPL | tidak ada | 7 | belum |
| class | OMSNativeCapacityManager | L2666 | kode GPL | tidak ada | 7 | belum |
| class | OMSNative1080pBenchmark | L2693 | kode GPL | tidak ada | 7 | belum |
| class | MediaManager | L2743 | kode GPL | tidak ada | 7 | belum |
| class | EditorInvalidationScheduler | L5155 | kode GPL | tidak ada | 7 | belum |
| class | Renderer | L5460 | kode GPL | sebagian | 5 | belum |
| class | WebGLRenderer | L6001 | kode GPL | tidak ada | 5 | belum |
| class | TimelineTransientGestureLifecycle | L7640 | kode GPL | sebagian | 2 | sebagian: registry gesture + Escape batal + pointercancel; momentum scroll belum |
| class | TimelineRulerPolicy | L7711 | kode GPL | sebagian | 2 | sebagian: step/stride/wheel/pinch/snap teruji node (tests/stage2b_math.js); label ruler masih ambang lama agar screenshot piksel-identik |
| class | TimelineKeyframeVisualPolicy | L7774 | kode GPL | sebagian | 2 | sebagian: warna diamond per-properti + tumpukan diamond satu frame; 6 lane tetap |
| class | TimelineController | L8045 | kode GPL | tidak ada | 2 | belum |
| class | TimelinePreRenderCache | L11614 | kode GPL | tidak ada | 2 | belum |
| class | OMSPersistentStore | L13105 | kode GPL | sebagian | 7 | sebagian: tahap 1 (IndexedDB + autosave); pemulihan media lanjutan belum |
| class | OMSAutoSave | L13205 | kode GPL | sebagian | 7 | sebagian: tahap 1 |
| class | KeyframeOriginRouter | L13243 | kode GPL | sebagian | 2 | sebagian: resolve/navigate ke panel kf/fx; graph editor belum (tahap 3+) |
| class | TransformCameraPolicy | L13292 | kode GPL | tidak ada | 2 | belum |
| class | LayerActionClipboardService | L13419 | kode GPL | sebagian | 2 | sebagian: salin/tempel/duplikat layer lintas proyek via localStorage smotion_layer_clip_v1, rebase ke playhead, media dihidrasi dari IndexedDB |
| class | UIController | L13529 | kode GPL | tidak ada | 7 | belum |
| class | OMSAppBackRouter | L20104 | kode GPL | tidak ada | 7 | belum |
| class | EditorSplitLayoutPolicy | L20380 | kode GPL | tidak ada | 7 | belum |
| class | EditorSplitController | L20443 | kode GPL | tidak ada | 7 | belum |
| class | PortraitSideControlsController | L21360 | kode GPL | tidak ada | 7 | belum |
| class | ViewportNavigator | L21483 | kode GPL | sebagian | 2 | sebagian: fit-to-content via dblclick ruler + pinch/wheel zoom; centered-playhead belum |
| class | PlaybackClock | L21580 | kode GPL | tidak ada | 7 | belum |
| class | CleanupStack | L28102 | kode GPL | tidak ada | 7 | belum |
| class | ExportSessionGuard | L28244 | kode GPL | tidak ada | 6 | belum |
| class | OMSExportResultPreview | L28317 | kode GPL | tidak ada | 6 | belum |
| class | OMSEditorAmbientController | L28726 | kode GPL | tidak ada | 7 | belum |
| class | Exporter | L29055 | kode GPL | sebagian | 6 | belum |
| class | Tracker | L38420 | kode GPL | tidak ada | 7 | belum |
| class | Tracker#1 | L40906 | kode GPL | tidak ada | 7 | belum |
| class | Tracker#1 | L41198 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsAMColorContract | L40882 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsAMEffectXML | L40200 | terkait definisi efek Alight (tulis ulang, jangan salin) | tidak ada | 5 | belum |
| window.oms* | omsAMEffectsGraph | L39987 | terkait definisi efek Alight (tulis ulang, jangan salin) | tidak ada | 5 | belum |
| window.oms* | omsAMFreehand | L40151 | kode GPL | tidak ada | 4 | belum |
| window.oms* | omsAMGPU | L28094 | terkait definisi efek Alight (tulis ulang, jangan salin) | tidak ada | 5 | belum |
| window.oms* | omsAMLayerGeometry | L39841 | kode GPL | tidak ada | 4 | belum |
| window.oms* | omsAMLegacyLuma | L40797 | terkait definisi efek Alight (tulis ulang, jangan salin) | tidak ada | 5 | belum |
| window.oms* | omsAMLegacyPath275 | L40664 | kode GPL | tidak ada | 4 | belum |
| window.oms* | omsAMLinkMotionBlur | L52858 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsAMMorph | L40752 | kode GPL | tidak ada | 4 | belum |
| window.oms* | omsAMNativeEffects | L40114 | terkait definisi efek Alight (tulis ulang, jangan salin) | tidak ada | 5 | belum |
| window.oms* | omsAMParts | L40721 | kode GPL | tidak ada | 4 | belum |
| window.oms* | omsAMPathParent | L40620 | kode GPL | tidak ada | 4 | belum |
| window.oms* | omsAMRenderParams274 | L39660 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsAMRepeat | L40570 | kode GPL | tidak ada | 4 | belum |
| window.oms* | omsAMRepeatShapes255 | L40246 | kode GPL | tidak ada | 4 | belum |
| window.oms* | omsAMSceneXML | L40680 | kode GPL | tidak ada | 6 | belum |
| window.oms* | omsAMScriptEffects | L40036 | terkait definisi efek Alight (tulis ulang, jangan salin) | tidak ada | 5 | belum |
| window.oms* | omsAMTextTransform | L40780 | kode GPL | tidak ada | 2 | belum |
| window.oms* | omsAMTime | L40182 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsAMWebGL1Dynamic264 | L39646 | terkait definisi efek Alight (tulis ulang, jangan salin) | tidak ada | 5 | belum |
| window.oms* | omsAMWebGL1Gaussian263 | L39623 | terkait definisi efek Alight (tulis ulang, jangan salin) | tidak ada | 5 | belum |
| window.oms* | omsAMWebGL1Kernels268 | L39781 | terkait definisi efek Alight (tulis ulang, jangan salin) | tidak ada | 5 | belum |
| window.oms* | omsAMWebGL1Loops262 | L39613 | terkait definisi efek Alight (tulis ulang, jangan salin) | tidak ada | 5 | belum |
| window.oms* | omsAbout | L50393 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsAppBackRouter | L20368 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsAudioDiagnosticModule | L41375 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsAudioDiagnostics | L41376 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsAudioSpectrum | L53044 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsBackgroundRemoval | L50117 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsBorderShadow | L53762 | kode GPL | tidak ada | 4 | belum |
| window.oms* | omsCameraTracker | L50990 | kode GPL | tidak ada | 2 | belum |
| window.oms* | omsCredits | L50392 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsDetachedMatte | L54129 | kode GPL | tidak ada | 4 | belum |
| window.oms* | omsDiagnostics | L2657 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsEasingLibrary | L56122 | kode GPL | sebagian | 2 | sebagian: preview teruji (salin/tempel/preset, overshoot/spring/hold); per-keyframe easing untuk efx.keyframes selesai batch 4 (preview + PNG); export video/GIF khusus easing efek belum diuji |
| window.oms* | omsEditorAmbient | L28908 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsEffectBounds | L52715 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsEffectsPanel | L52143 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsEffectsPerformance | L52258 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsEffectsTexturePipeline | L52626 | kode GPL | tidak ada | 3 | belum |
| window.oms* | omsExportDiagnostics | L54178 | kode GPL | tidak ada | 6 | belum |
| window.oms* | omsExportOverlay | L28233 | kode GPL | tidak ada | 6 | belum |
| window.oms* | omsExportResultPreview | L28716 | kode GPL | tidak ada | 6 | belum |
| window.oms* | omsExpressionEffects | L48295 | kode GPL | tidak ada | 3 | belum |
| window.oms* | omsExpressionLanguage | L47989 | kode GPL | tidak ada | 3 | belum |
| window.oms* | omsExpressionMarkers | L48373 | kode GPL | tidak ada | 2 | belum |
| window.oms* | omsGroupWorkspace | L54068 | kode GPL | sebagian | 2 | sebagian: breadcrumb + timeline terfilter, dblclick masuk, Escape keluar; workspace tidak punya parenting transform terpisah |
| window.oms* | omsGroups | L53934 | kode GPL | sebagian | 2 | sebagian: klip grup + groupId, mode grup/mask/exclude, ungroup bake (bukan klip Null), duplikat subtree; parenting transform 3D belum; diuji E2E 56/56 tests/stage2b_ui.py + math tests/stage2b_math.js |
| window.oms* | omsHighPriorityFeatures | L49459 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsHomeProjectExportActive | L19896 | kode GPL | tidak ada | 6 | belum |
| window.oms* | omsI18n | L32154 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsKeyboardShortcuts | L33210 | kode GPL | sebagian | 2 | sebagian: 20 aksi batch 4 (13 OM + 7 Smotion), peta editable + modal bantuan; Shift+Panah kini 10 frame (dulu 1 detik) |
| window.oms* | omsMediaPicker | L2742 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsMediumFeatures | L49634 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsMemoryDiagnostics | L38511 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsMobileCompat | L54388 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsMotionBlur | L50523 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsMotionTracker | L51438 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsMultiKeyframe | L56473 | kode GPL | sebagian | 2 | sebagian: preview teruji (seleksi/geser/salin/duplikat/hapus); editor frame-nudge dan multi-layer belum |
| window.oms* | omsNativeBenchmark | L2705 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsNativeCapacity | L2688 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsNativeEffects | L38881 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsNativeFrameCallbacks | L2020 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsNativeMultiSourceDirectPlayback | L2861 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsPlaybackClock | L22292 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsPreviewAdaptive | L2204 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsPreviewDiagnosticModule | L41171 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsPreviewDiagnostics | L41172 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsPreviewExportPreparing | L39330 | kode GPL | tidak ada | 6 | belum |
| window.oms* | omsPreviewPreRenderDepth | L3575 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsPreviewRateExperiment | L2709 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsPreviewResources | L39374 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsProjectRuntimeCleanup | L38604 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsProjectThumbnails | L13067 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsRepeatBatch269 | L40469 | kode GPL | tidak ada | 4 | belum |
| window.oms* | omsRepeatParent273 | L39777 | kode GPL | tidak ada | 4 | belum |
| window.oms* | omsSavedMediaRecovery | L37887 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsShatter | L49747 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsShortcutsInitialized | L33206 | kode GPL | tidak ada | 2 | belum |
| window.oms* | omsSpectrumPresets | L53198 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsTemplateEditor | L50335 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsTemplateTimingV216 | L38213 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsTextAdvanced | L48763 | kode GPL | tidak ada | 3 | belum |
| window.oms* | omsTextGpu | L48977 | kode GPL | tidak ada | 3 | belum |
| window.oms* | omsTextTint | L52146 | kode GPL | tidak ada | 3 | belum |
| window.oms* | omsTilesFast | L52722 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsTimelineMarkers | L54541 | kode GPL | sebagian | 2 | sebagian: preview teruji; marker per-grup selesai batch 4 (groupId, ruang lingkup workspace); marker expression menunggu tahap 3 |
| window.oms* | omsTimelinePreRender | L13003 | kode GPL | tidak ada | 2 | belum |
| window.oms* | omsTracking | L51439 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsTrackingParent | L50996 | kode GPL | tidak ada | 7 | belum |
| window.oms* | omsUnifiedEffects | L39607 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsUnifiedRender | L39125 | kode GPL | tidak ada | 5 | belum |
| window.oms* | omsWakeLock | L28161 | kode GPL | tidak ada | 7 | belum |
| ID efek | am_360_reorient_sphere | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_bendwarp | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_blink | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_blink2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_blocknoise | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_blocknoise2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_border | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_border_center | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_border_inside | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_border_outside | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_border_three | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_border_two | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_box | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_boxblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_boxblur2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_boxblur3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_brightcont | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_brightcont2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_bumpmap | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_bumpmap2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_cartoon | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_channelmap | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_channelmaphsv | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_checker | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_checker2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_checkerdissolve | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_checkerdissolve2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_chromakey | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_chromakey_adv | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_chromaticvortexblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_chromaticzoomblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_circularripple | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_circularripple2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_clouds | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_clouds2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_clouds3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_color | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_coloradj | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_colorbalance | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_colorburn | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_colordodge | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_colorhot | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_colorhot2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_colorize | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_colormultiply | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_colortemperature | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_colortint | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_colortune | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_colortune2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_contour | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_contourgrad | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_contourstrips | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_counter | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_cube | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_cube2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_curl | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_cylinder | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_darken | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_darkercolor | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_darkglow | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_dblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_diff | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_diff_source_dd8941c5 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_differencematte | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_displacemap | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_displacemap2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_displacemap3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_displacemaprad | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_dissolve | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_divide | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_dots | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_dots2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_echokf | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_edgeglow | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_electricedges | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_ellipsoid | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_energybeam | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_exclusion | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_exposure | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_extrude | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_facemotion | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_fade | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_fastboxblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_feather | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_fillbehind | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_findedges | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_findedges_edgeglow | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_flicker | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_flicker2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_flip | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_flip2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_flip3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_fourcolorgradient | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_fractalwarp | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_fractalwarp2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_fractalwarp3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_fractalwarp4 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_gaussianblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_glass | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_glass2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_glow | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_glowscan | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_gradientdisplace | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_gradientmap | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_gradientoverlay | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_gradientoverlay2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_grid | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_grid2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_grid_source_351f0151 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_growparts | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_grunge | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_halftonedots | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_halftonedotscmyk | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_halftonelines | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_hardlight | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_heart | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_heart2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_hexarray | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_hexprism | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_hexrotate | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_hexshift | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_hextile | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_highlightshadow | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_hollowbox | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_hue | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_hueshift | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_inner_glow | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_innerblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_invert | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_irridescence | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_irridescence2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_jitter | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_kaleidoscope | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_layernormtest | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lensblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lensblur2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lensflare | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lift | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lighten | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lightercolor | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lightglow | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lightning | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_line | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_linearburn | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lineardodge | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_linearlight | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_link_motion_blur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_longshadow | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_longshadow2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lumakey | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lumakey2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lumakey3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_lumastamper | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_luminance | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_magnifybg | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_maskblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_mattechoke | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_mattechoke_source_9189ac19 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_mattefringe | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_mirror | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_morphpath | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_mosaic | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_motionblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_motionblur2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_motionblur3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_motionblur4 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_movealongpath | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_movealongpath2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_movealongpath3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_noise | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_noise2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_noise3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_octahedron | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_offset | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_ominodiff | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_ominoglass | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_oscillate | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_oscillate2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_oscillate3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_outline | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_outlinebad | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_outlinebasic | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_overlay | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_pagecurl | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_palettemap | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_parenthelper | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_path | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_perlindisplace | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_pinchbulge | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_pinchbulge2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_pinchbulgeinside | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_pinlight | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_pixelate | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_pixelate2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_plus | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_polar | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_posterize | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_progress | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_pulsate | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_pulsate2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_pulseopacity | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_pulseopacity2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_pyramid | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_radial | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_radialrays | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_radialshadow | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_radialshadow2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_radialwipe | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_randomdisplace | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_rays | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_repeat | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_replacecolor | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_rgb_gamma | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_rgb_mixer | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_rgbsep | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_ribbon | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_ridges | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_ridges2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_ring | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_roughenedges | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_saturation | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_satvib | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_scaleassist | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_scatter | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_shadow | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_shadow_source_61a24166 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_shake | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_shake2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_shakeparts | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_shapefield | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_sharpen | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_simplestars | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_simplestars2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_smoothbevel | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_smoothedges | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_softglow | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_softlight | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_softoverlay | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_solidcolor | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_solidmatte | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_spectralmap | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_spherize | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_spherize2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_spill_cleanup | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_spin | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_spinblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_spinblur2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_spotcolor | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_spotcolor2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_squeeze | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_star | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_starfield | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_starfield2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_starfield3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_starpoly | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_starprism | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_streaks | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_streaks_spin | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_streaks_zoom | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_streakstrips | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_stretch | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_stretch2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_stretchsegment | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_stripes | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_strokecolor | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_stroketaper | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_subtract | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_swing | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_swing2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_swirl | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_swirl2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_swirl3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_swirl4 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_test | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_test2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_test3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_testblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_textprogress | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_textrand | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_textspacing | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_texttransform | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_threshold | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_tile | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_tilerotate | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_tilerotate2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_tileshift | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_tileshift2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_timecode | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_timequant | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_torus | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_transform | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_triprism | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_triprism2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_tunnel | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_turbulence | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_turbulence2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_turbulentdisplace | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_turbulentdisplace2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_turbulentdisplace3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_unsharpmask | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_vignette | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_vividlight | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_volumetricclouds | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_voronoi | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_voronoi2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_vortexblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_vrcombined | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_vrplayer | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_warpblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_wavewarp | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_wavewarp2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_wipe | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_wipe2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_zoomblur | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_zoomblur2 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |
| ID efek | am_zoomblur3 | - | definisi efek Alight (TULIS ULANG, nama Smotion sendiri) | tidak ada | 5 | belum |

## Kunci i18n

Diporting dengan mekanisme pesan (omsI18n.addMessages) pada tahap 7: 287 kunci; daftar penuh diturunkan ulang oleh skrip.
