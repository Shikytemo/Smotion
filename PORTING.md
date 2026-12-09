# Catatan porting dari Open Motion

Smotion mengambil Open Motion (https://github.com/Hada45/Open-Motion, GPL-3.0-only) sebagai acuan fungsi.
Dokumen ini mencatat apa yang sudah dibawa, apa yang ditulis ulang, dan apa yang sengaja tidak disalin.

## Aturan yang dipakai
- Kode milik Open Motion sendiri (GPL-3.0-only) boleh dicangkok. Notice lisensi dan atribusi tetap dijaga.
- **Definisi efek Alight Motion tidak disalin.** `THIRD_PARTY_NOTICES.txt` Open Motion menyatakan definisi/aset
  kompatibilitas Alight Motion berstatus "lisensi sumber belum diverifikasi, tidak berlabel open-source" dan tidak
  tercakup GPL Open Motion. Efek di Smotion ditulis sendiri dengan algoritma pengolahan citra standar.

## Status per area
| Area | Status | Catatan |
|---|---|---|
| Efek piksel: Chroma Key, Mosaic, RGB Separation, Sharpen | Selesai (batch 1) | Implementasi sendiri, CPU/ImageData. Diuji piksel demi piksel di Chromium. |
| Fondasi data & penyimpanan: IndexedDB (proyek + aset media), media bertahan setelah reload, undo dibatasi 80 langkah/8 MB, dedupe snapshot, autosave berbasis sidik jari, `storage.persist()` | Selesai (batch 2, tahap 1) | Ditulis ulang untuk Smotion mengikuti desain `OMSPersistentStore`/`OMSAutoSave`/`HistoryManager` Open Motion (GPL-3.0), jadi bagian ini tetap GPL-3.0. Diuji E2E di Chromium: impor gambar → reload → media kembali (versi lama gagal di tes yang sama). |
| Renderer WebGL + katalog efek lebih luas | Belum (tahap 5) | Perlu fondasi renderer; efek ditulis sendiri, bukan dari definisi Alight Motion. |
| Timeline lanjutan, bagian 1: easing library (overshoot/spring/hold, per-keyframe, salin/tempel, preset), marker timeline, multi-keyframe (seleksi/geser/salin/duplikat/hapus) | Selesai (batch 3) — tahap 2 BELUM selesai penuh | Kode cangkokan GPL-3.0 dari `AnimationEngine.ease`, `EASING_PRESETS`, `OMSEasingLibrary`, `OMSTimelineMarkers20261030`, `OMSMultiKeyframe`, disesuaikan ke model Smotion. Preview diuji piksel; export belum diuji khusus. |
| Timeline lanjutan, bagian 2: grup layer + workspace grup, editor kurva bezier lengkap per-keyframe, kebijakan ruler/visual keyframe, gesture transien, clipboard aksi layer lintas proyek, durasi proyek otomatis, pintasan keyboard lengkap | Selesai (batch 4) — tahap 2 SELESAI | Kode cangkokan GPL-3.0 dari `OMSGroups`/`omsGroupWorkspace`, `ProjectDurationPolicy`, `LayerActionClipboardService`, `OMS_DEFAULT_SHORTCUTS`, `TimelineRulerPolicy`, `TimelineKeyframeVisualPolicy`, `TimelineTransientGestureLifecycle`, `KeyframeOriginRouter`, `bindTransformStudio`/`drawEaseBezier`, disesuaikan ke model Smotion (`smGroup*`, `smDurationPolicy`, `smCopyLayer`/`smPasteLayer`, `SM_DEFAULT_SHORTCUTS`, `smRulerPolicy`, `smGestures`, `smKfRouter`). `efx.keyframes` kini memakai easing per-keyframe. Diuji: `tests/stage2b_math.js` dan `tests/stage2b_ui.py` 56/56, regresi `tests/stage2a_ui.py` 39/39, UI regression home identik + editor hanya tombol baru di `.tl-tools`. Penyimpangan: ungroup memakai bake (bukan klip Null); durasi tidak di-reconcile saat load proyek lama dan saat durasi manual diubah; label ruler masih ambang lama; momentum scroll belum; parenting transform 3D grup belum. |
| Teks lanjutan (text animator), expression/wiggle | Belum (tahap 3) | |
| Mask, blend, vector path (pen tool) lanjutan | Belum (tahap 4) | Kandidat kode asli Open Motion. |
| Import XML/AM Link/QR | Belum (tahap 6) | Parser struktur proyek bisa dicangkok; definisi efek tidak. |
| Export (WebCodecs/VP9), bundle `.omproj` | Belum (tahap 6) | |
| Tracker kamera/motion, spectrum audio, background removal, lokalisasi 14 bahasa | Belum (tahap 7) | |

## Batas yang diketahui (batch 1)
- Efek piksel berjalan di CPU pada seluruh kanvas proyek. Proyek 1080x1920 dengan banyak klip berefek ini bisa terasa berat saat preview.

## Batas yang diketahui (batch 2, tahap 1)
- Media besar bergantung pada kuota IndexedDB browser; jika penuh, Smotion memberi tahu dan media perlu ditautkan ulang setelah reload.
- File `.smotion.json` tetap tidak membawa file media. Aset hanya pulih di browser yang sama.

## Pemisahan lisensi (diperbarui batch 3)
(a) **Kode cangkokan GPL-3.0-only (dari Open Motion):** bagian fondasi data tahap 1 dan, di batch 3, blok `/* ---------- tahap 2 ... */` di `index.html` (easing spring/hold/overshoot, library easing, marker, multi-keyframe). Berkas uji di `tests/` ditulis untuk proyek ini.
(b) **Kode tulis-ulang bebas (implementasi sendiri):** efek piksel batch 1 (Chroma Key, Mosaic, RGB Separation, Sharpen) dan seluruh katalog efek yang akan ditulis di tahap 5.

## Aset yang perlu diganti sebelum rilis akhir
`assets/effect-thumbs/` berisi 315 thumbnail `.webp` yang menurut `CC0-SOURCES.md` dirender oleh mesin efek Open Motion dari definisi efek Alight Motion (status lisensi belum diverifikasi). Folder ini dirujuk langsung oleh daftar efek di `index.html`, sehingga tidak dihapus sampai tahap 5 menghasilkan thumbnail pengganti dari render Smotion sendiri. Ini ditandai sebagai utang lisensi terbuka.

## Batas yang diketahui (batch 3)
- Spring untuk redaman >= 1 memakai rumus fisika yang benar (diuji terhadap integrator ODE RK4); Open Motion memakai 1-exp(-w0 t) untuk kasus ini. Underdamped identik dengan Open Motion.
- Marker belum dipakai oleh expression (tahap 3) dan belum ada marker per-grup (grup layer belum ada).
- Marker tidak ikut tampil di video hasil export (memang tidak digambar); belum ada uji export khusus untuk batch ini.
- Diamond keyframe di t≈0 tertutup label lane (kondisi UI yang sudah ada sebelumnya, tidak diubah).

## Batas yang diketahui (batch 4, tahap 2 selesai)
- Grup layer: transform grup diterapkan tentang pusat kanvas (koordinat anak dipertahankan, `MATCH_SCENE`); parenting transform 3D Open Motion belum diadaptasi. Ungroup memakai bake nilai grup ke anggota langsung (bukan klip Null seperti Open Motion) dan membekukan crop waktu grup.
- Mask/exclude grup dirender lewat komposit offscreen Canvas 2D (`destination-in`/`destination-out`); anggota top = klip terakhir dalam urutan clips.
- Durasi proyek otomatis hanya di-reconcile pada edit struktural (tambah/hapus/duplikat/split/tempel/grup); tidak saat memuat proyek lama dan tidak saat durasi manual diubah di Settings.
- Label ruler memakai ambang lama agar screenshot piksel-identik; `smRulerPolicy.rulerStep` (langkah Open Motion) diimplementasi dan diuji node, belum dipakai untuk label.
- Momentum scroll timeline belum diimplementasi; centered-playhead (ViewportNavigator) belum.
- Keyframe per-properti penuh dan graph editor menunggu tahap 3; `KeyframeOriginRouter` membuka panel inspector yang relevan.
- Editor kurva bezier memakai rentang `easeBezierRange` Open Motion (handle y [-1.5, 2.5], grafik diskala ulang); drag diamond memakai slop 5px, long-press 280ms ala OM belum ditambahkan.
- Elemen UI baru (dibuat lewat JS, komponen Smotion yang ada; markup/CSS statis di luar `<script>` identik, diverifikasi diff): tombol "▣ Grup" + "Masuk Grup"/"Pisahkan" dan "⌨ Pintasan" di `.tl-tools`, breadcrumb `#groupCrumb`, dialog `#groupModal` dan `#shortcutModal`, select easing keyframe efek. Regresi UI: home identik (desktop+mobile), editor mobile identik, editor desktop hanya berbeda di baris `.tl-tools` (bbox 454,851,862,889) karena tombol baru.
- Perbaikan yang ditemukan saat pengujian batch ini: `drawShapePath` memakai `ctx` global sehingga render offscreen (mask/pixel-fx) sempat menggambar ke kanvas utama — diperbaiki dengan menyimpan/memulihkan `ctx` di `drawClipOne`; transform grup sempat double-translate — diperbaiki dengan menerapkan transform grup tentang pusat kanvas; `smBakeV` sempat memakai komposisi putar-lalu-skala — diperbaiki ke skala-lalu-putar.
