#!/usr/bin/env python3
"""
scan-susunan.py - Codebase Harvester & Smart Susunan Generator (.pheee)
Memindai berkas kode nyata proyek (pages, components, modules, handlers, controllers)
dan secara otomatis membuat/memperbarui peta susunan Action-to-Function Table
di .pheee/susunan/modul/ dan .pheee/susunan/komponen/ serta indeks README.md.
"""

import os
import sys
import re
import argparse
from pathlib import Path

# Direktori yang selalu diabaikan
IGNORE_DIRS = {
    'node_modules', '.nuxt', '.output', '.nitro', 'dist', 'vendor',
    '.git', '.pheee', '.gradle', 'build', '.dart_tool', '__pycache__',
    '.venv', 'venv', 'tmp', 'bin', 'coverage', '.idea', '.vscode'
}

# Regex ekstraksi fungsi per bahasa/ekstensi
SIGNATURE_PATTERNS = {
    '.go': [
        (r'func\s*\([^)]+\)\s*([A-Za-z0-9_]+)\s*\(', 'method'),
        (r'func\s+([A-Za-z0-9_]+)\s*\(', 'function'),
    ],
    '.vue': [
        (r'(?:const|let)\s+([A-Za-z0-9_]+)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>', 'arrow_func'),
        (r'function\s+([A-Za-z0-9_]+)\s*\(', 'function'),
        (r'watch\(\s*([A-Za-z0-9_]+)', 'watcher'),
        (r'(?:const|let)\s+([A-Za-z0-9_]+)\s*=\s*computed\(', 'computed'),
    ],
    '.js': [
        (r'(?:const|let|var)\s+([A-Za-z0-9_]+)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>', 'arrow_func'),
        (r'function\s+([A-Za-z0-9_]+)\s*\(', 'function'),
        (r'watch\(\s*([A-Za-z0-9_]+)', 'watcher'),
        (r'(?:const|let)\s+([A-Za-z0-9_]+)\s*=\s*computed\(', 'computed'),
    ],
    '.ts': [
        (r'(?:const|let|var)\s+([A-Za-z0-9_]+)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>', 'arrow_func'),
        (r'function\s+([A-Za-z0-9_]+)\s*\(', 'function'),
        (r'watch\(\s*([A-Za-z0-9_]+)', 'watcher'),
        (r'(?:const|let)\s+([A-Za-z0-9_]+)\s*=\s*computed\(', 'computed'),
    ],
    '.php': [
        (r'(?:public|protected|private)?\s*(?:static\s+)?function\s+([A-Za-z0-9_]+)\s*\(', 'method'),
    ],
    '.py': [
        (r'(?:async\s+)?def\s+([A-Za-z0-9_]+)\s*\(', 'def'),
    ],
    '.kt': [
        (r'(?:@Composable\s+)?fun\s+([A-Za-z0-9_]+)\s*\(', 'fun'),
    ],
    '.dart': [
        (r'(?:void|Future<[^>]*>|Widget|[A-Za-z0-9_]+)\s+([A-Za-z0-9_]+)\s*\(', 'method'),
    ]
}

def guess_symptom(func_name, file_stem):
    """Menghasilkan perkiraan gejala masalah / use case dari nama fungsi."""
    fn = func_name.lower()
    if 'login' in fn or 'auth' in fn or 'token' in fn:
        return "Autentikasi gagal / token kedaluwarsa / sesi tidak tersimpan"
    if 'logout' in fn:
        return "Sesi tidak terhapus saat pengguna keluar"
    if 'search' in fn or 'filter' in fn:
        return "Pencarian lambat / kata kunci tidak memfilter hasil"
    if 'create' in fn or 'store' in fn or 'save' in fn or 'insert' in fn or 'add' in fn:
        return "Validasi gagal / data baru tidak tersimpan ke database"
    if 'update' in fn or 'edit' in fn or 'patch' in fn:
        return "Perubahan data tidak terupdate / payload tidak valid"
    if 'delete' in fn or 'destroy' in fn or 'remove' in fn:
        return "Gagal menghapus data / dependensi relasi mengunci"
    if 'list' in fn or 'fetch' in fn or 'get' in fn or 'index' in fn or 'all' in fn:
        return "Data tidak muncul / response kosong / query timeout"
    if 'page' in fn or 'paginate' in fn:
        return "Ganti nomor halaman pagination macet"
    if 'sort' in fn:
        return "Arah pengurutan kolom terbalik / tidak bereaksi"
    if 'validate' in fn or 'sanitize' in fn:
        return "Karakter terlarang lolos / aturan validasi salah"
    if 'route' in fn or 'handler' in fn:
        return "Endpoint mengembalikan status 404 atau 500"
    return f"Fungsi {func_name} mengalami kendala logika atau error saat dieksekusi"

def extract_signatures(file_path):
    """Mengekstrak baris fungsi dan signature anchor dari berkas."""
    ext = file_path.suffix.lower()
    patterns = SIGNATURE_PATTERNS.get(ext, [])
    if not patterns:
        return []

    signatures = []
    seen = set()

    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
    except Exception:
        return []

    for idx, line in enumerate(lines, start=1):
        clean_line = line.strip()
        if not clean_line or clean_line.startswith('//') or clean_line.startswith('#') or clean_line.startswith('/*'):
            continue

        for pat, kind in patterns:
            match = re.search(pat, line)
            if match:
                func_name = match.group(1)
                if func_name in seen:
                    continue
                # Lewati kata kunci umum atau bawaan
                if func_name in {'if', 'for', 'while', 'switch', 'catch', 'return'}:
                    continue

                seen.add(func_name)
                # Signature anchor adalah potongan baris asli pembuka
                anchor = clean_line.split('{')[0].strip()
                if len(anchor) > 40:
                    anchor = anchor[:37] + '...'

                signatures.append({
                    'name': func_name,
                    'line': idx,
                    'anchor': anchor,
                    'kind': kind
                })
                break

    return signatures

def scan_project(root_dir):
    """Memindai direktori proyek untuk menemukan modul dan komponen."""
    root = Path(root_dir).resolve()
    modules = []
    components = []

    # Pola direktori target modul vs komponen
    module_dir_patterns = [
        'pages', 'app/pages', 'src/pages',
        'internal/modules', 'modules', 'handlers', 'internal/handler',
        'controllers', 'app/Http/Controllers',
        'routers', 'app/routers', 'app/api',
        'lib/screens', 'lib/features'
    ]

    component_dir_patterns = [
        'components', 'app/components', 'src/components',
        'internal/middleware', 'middleware', 'app/middleware',
        'helper', 'pkg', 'services', 'app/Services',
        'composables', 'app/composables', 'src/hooks'
    ]

    # Cari berkas kode yang valid
    valid_exts = {'.vue', '.go', '.js', '.ts', '.php', '.py', '.kt', '.dart'}

    for dirpath, dirnames, filenames in os.walk(root):
        # Filter direktori yang diabaikan secara in-place
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS and not d.startswith('.')]

        rel_dir = os.path.relpath(dirpath, root).replace('\\', '/')

        is_module_dir = any(rel_dir == p or rel_dir.startswith(p + '/') for p in module_dir_patterns)
        is_component_dir = any(rel_dir == p or rel_dir.startswith(p + '/') for p in component_dir_patterns)

        for fname in filenames:
            ext = os.path.splitext(fname)[1].lower()
            if ext not in valid_exts:
                continue
            # Abaikan test files untuk susunan modul bisnis
            if '_test' in fname or '.spec.' in fname or '.test.' in fname:
                continue

            full_path = Path(dirpath) / fname
            rel_file = str(full_path.relative_to(root)).replace('\\', '/')

            item = {
                'path': full_path,
                'rel_path': rel_file,
                'name': fname,
                'stem': full_path.stem
            }

            if is_module_dir:
                modules.append(item)
            elif is_component_dir:
                components.append(item)
            else:
                # Klasifikasi fallback berdasarkan nama atau lokasi
                if 'page' in rel_file.lower() or 'handler' in rel_file.lower() or 'controller' in rel_file.lower():
                    modules.append(item)
                elif 'component' in rel_file.lower() or 'ui' in rel_file.lower() or 'middleware' in rel_file.lower():
                    components.append(item)

    return modules, components

def get_item_names(item):
    """Menghasilkan clean_name unik dan display_name deskriptif tanpa tabrakan nama generik (Index/Tambah)."""
    rel = Path(item['rel_path'])
    parent = rel.parent.name
    stem = item['stem']
    generic_stems = {'index', 'tambah', 'detail', 'edit', 'show', 'create', 'update', 'view', 'form', 'main'}

    if parent and parent.lower() not in {'pages', 'components', 'src', 'app'} and stem.lower() in generic_stems:
        p_clean = parent.lower().replace('.', '_').replace('-', '_')
        s_clean = stem.lower().replace('.', '_').replace('-', '_')
        clean_name = f"{p_clean}_{s_clean}"
        display_name = f"{parent.replace('_', ' ').replace('-', ' ').title()} - {stem.title()}"
    else:
        clean_name = stem.lower().replace('.', '_').replace('-', '_')
        display_name = stem.replace('_', ' ').replace('-', ' ').title()

    return clean_name, display_name

def generate_markdown(item, target_type, base_root):
    """Menghasilkan konten markdown susunan sesuai standar Surgical Read."""
    file_path = item['path']
    rel_path = item['rel_path']
    stem = item['stem']
    _, display_title = get_item_names(item)

    signatures = extract_signatures(file_path)

    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            total_lines = len(f.readlines())
    except Exception:
        total_lines = 100

    title_label = "Modul Bisnis" if target_type == 'modul' else "Komponen / Layanan"

    content = f"""# Susunan {title_label}: {display_title}

- **Target File:** `{rel_path}` (~{total_lines} baris)
- **Tanggung Jawab:** Menyediakan fungsionalitas dan logika bisnis pada berkas `{rel_path}`.
- **Peta Fungsi:** Diekstrak otomatis oleh `scan-susunan` untuk mendukung Surgical Read Protocol.

---

### 🗺️ Peta Navigasi Fitur & Kasus Masalah (Action-to-Function Table)

| Fitur / Gejala Masalah | Fungsi Target | Signature Anchor | Yang Perlu Dibaca Agen |
| :--- | :--- | :--- | :--- |
"""

    if signatures:
        for sig in signatures:
            symptom = guess_symptom(sig['name'], stem)
            anchor = sig['anchor'].replace('|', '\\|')
            content += f"| **{symptom}** | `{sig['name']}` | `{anchor}` | Blok kurung kurawal fungsi `{sig['name']}` (~20 baris) |\n"
    else:
        content += f"| **Penyesuaian tata letak / template** | Template Markup | `<template>` atau Render method | Blok markup utama (~30 baris) |\n"
        content += f"| **Logika inisialisasi awal** | Inisialisasi | Baris awal script / deklarasi | Blok konfigurasi awal (~15 baris) |\n"

    content += f"""
---

### 🎯 Prosedur Surgical Read Agen:
1. Temukan baris fitur atau gejala masalah pada tabel navigasi di atas.
2. Dapatkan `Signature Anchor`.
3. Buka **HANYA rentang kurung kurawal {{ ... }} dari fungsi target** di `{rel_path}`.
4. **DILARANG membaca keseluruhan berkas kode secara utuh** demi efisiensi token dan akurasi implementasi.
"""
    return content

def main():
    parser = argparse.ArgumentParser(description="Scan codebase and generate .pheee/susunan/")
    parser.add_argument('target', nargs='?', default='.', help="Target project root directory (default: current)")
    parser.add_argument('--force', action='store_true', help="Overwrite existing susunan files")
    args = parser.parse_args()

    project_root = Path(args.target).resolve()
    pheee_dir = project_root / '.pheee'

    if not pheee_dir.exists():
        print(f"[!] Folder .pheee tidak ditemukan di {project_root}. Jalankan init-pheee terlebih dahulu.")
        sys.exit(1)

    susunan_dir = pheee_dir / 'susunan'
    modul_dir = susunan_dir / 'modul'
    komponen_dir = susunan_dir / 'komponen'

    modul_dir.mkdir(parents=True, exist_ok=True)
    komponen_dir.mkdir(parents=True, exist_ok=True)

    print(f"[*] Memindai codebase di: {project_root}")
    modules, components = scan_project(project_root)

    print(f"[+] Ditemukan {len(modules)} berkas modul dan {len(components)} berkas komponen.")

    created_modul = 0
    created_komponen = 0

    index_modules = []
    index_components = []

    # 1. Generate Modul
    for m in modules:
        clean_name, display_name = get_item_names(m)
        out_file = modul_dir / f"{clean_name}.md"

        if not out_file.exists() or args.force:
            md_text = generate_markdown(m, 'modul', project_root)
            with open(out_file, 'w', encoding='utf-8') as f:
                f.write(md_text)
            created_modul += 1

        index_modules.append({
            'name': display_name,
            'file': f"susunan/modul/{clean_name}.md",
            'source': m['rel_path'],
            'desc': f"Logika modul {m['stem']}"
        })

    # 2. Generate Komponen
    for c in components:
        clean_name, display_name = get_item_names(c)
        out_file = komponen_dir / f"{clean_name}.md"

        if not out_file.exists() or args.force:
            md_text = generate_markdown(c, 'komponen', project_root)
            with open(out_file, 'w', encoding='utf-8') as f:
                f.write(md_text)
            created_komponen += 1

        index_components.append({
            'name': display_name,
            'file': f"susunan/komponen/{clean_name}.md",
            'source': c['rel_path'],
            'desc': f"Komponen / helper {c['stem']}"
        })

    # 3. Update susunan/README.md
    readme_path = susunan_dir / 'README.md'
    readme_content = """# Indeks Peta Susunan Modul & Komponen (.pheee)

Tabel navigasi cepat bagi AI Agent untuk menemukan pemetaan fungsi, signature anchor, dan kasus masalah sebelum membaca kode sumber:

---

## 1. Modul & Fitur Aplikasi (`susunan/modul/`)

| Menu / Fitur Modul | File Susunan | File Kode Sumber Asli | Tanggung Jawab Utama |
| :--- | :--- | :--- | :--- |
"""

    for im in index_modules:
        readme_content += f"| **{im['name']}** | `{im['file']}` | `{im['source']}` | {im['desc']} |\n"

    if not index_modules:
        readme_content += "| *(Belum ada modul terdeteksi)* | - | - | - |\n"

    readme_content += """
---

## 2. Komponen Global & Layanan Bersama (`susunan/komponen/`)

| Komponen / Layanan Bersama | File Susunan | File Kode Sumber Asli | Fitur Utama / Scope |
| :--- | :--- | :--- | :--- |
"""

    for ic in index_components:
        readme_content += f"| **{ic['name']}** | `{ic['file']}` | `{ic['source']}` | {ic['desc']} |\n"

    if not index_components:
        readme_content += "| *(Belum ada komponen terdeteksi)* | - | - | - |\n"

    readme_content += """
---

> **Protokol Surgical Read Agen:**
> 1. AI memeriksa tabel indeks di atas untuk membuka file susunan terkait.
> 2. AI mencocokkan baris **Fitur / Gejala Masalah** pada tabel Peta Navigasi di berkas susunan tersebut.
> 3. AI mendapatkan **Signature Anchor** dan estimasi blok fungsi.
> 4. AI membuka **HANYA rentang kurung kurawal fungsi tersebut** di berkas kode sumber asli. Dilarang keras membaca satu berkas secara penuh!
"""

    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(readme_content)

    print(f"[✓] Berhasil memperbarui {readme_path}")
    print(f"[✓] Susunan dibuat: {created_modul} modul baru, {created_komponen} komponen baru.")

if __name__ == '__main__':
    main()
