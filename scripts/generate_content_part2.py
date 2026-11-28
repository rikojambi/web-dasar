from __future__ import annotations
import json
from pathlib import Path
from generate_content import ROOT, CUR, CONTENT, MODULES, WEEK_TOPICS

def module_for_week(semester, week):
    # week is 1-20 within semester
    ranges = {
        1:[(1,2,'m1'),(3,5,'m2'),(6,9,'m3'),(10,13,'m4'),(14,16,'m5'),(17,19,'m6'),(20,20,'m7')],
        2:[(1,3,'m8'),(4,7,'m9'),(8,11,'m10'),(12,14,'m11'),(15,17,'m12'),(18,19,'m13'),(20,20,'m14')],
    }
    for a,b,mid in ranges[semester]:
        if a <= week <= b: return mid
    return 'm1'

EXAMPLES = {
 'html': {
  'code': '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Profil Kelas PPLG</title>\n</head>\n<body>\n  <header>\n    <h1>Profil Kelas PPLG</h1>\n    <p>Belajar web development dengan praktik nyata.</p>\n  </header>\n  <main>\n    <section>\n      <h2>Daftar Siswa</h2>\n      <ul>\n        <li>Alya</li>\n        <li>Bima</li>\n      </ul>\n    </section>\n  </main>\n</body>\n</html>\n',
  'lines':['Baris 1: Mendeklarasikan dokumen HTML5.','Baris 2: Elemen html dengan bahasa Indonesia.','Baris 4-5: Metadata charset dan viewport untuk responsif.','Baris 9-12: Header berisi judul dan deskripsi.','Baris 14-20: Main berisi section dan daftar siswa.']
 },
 'css': {
  'code': 'body {\n  font-family: Arial, sans-serif;\n  background: #f1f5f9;\n  margin: 0;\n}\n.card {\n  background: white;\n  padding: 16px;\n  margin: 16px;\n  border-radius: 12px;\n  box-shadow: 0 4px 12px rgba(0,0,0,.08);\n}\n.card h2 { color: #2563eb; }\n',
  'lines':['Baris 1-5: Mengatur gaya dasar body.','Baris 6-12: Class card memakai box model (padding, margin, border).','Baris 13: Selector turunan memberi warna judul card.']
 },
 'javascript': {
  'code': 'const btn = document.querySelector("#btnHitung");\nconst input = document.querySelector("#nilai");\nconst hasil = document.querySelector("#hasil");\n\nbtn.addEventListener("click", () => {\n  const nilai = Number(input.value);\n  if (Number.isNaN(nilai)) {\n    hasil.textContent = "Masukkan angka yang valid.";\n    return;\n  }\n  const status = nilai >= 75 ? "Lulus" : "Perlu Remedial";\n  hasil.textContent = `Nilai ${nilai}: ${status}`;\n});\n',
  'lines':['Baris 1-3: Mengambil elemen DOM.','Baris 5: Memasang event click.','Baris 6-10: Validasi input angka.','Baris 11-12: Menentukan status dan menampilkan hasil.']
 },
 'php': {
  'code': '<?php\n$nama = $_POST["nama"] ?? "";\n$nilai = $_POST["nilai"] ?? "";\n$pesan = "";\nif ($_SERVER["REQUEST_METHOD"] === "POST") {\n  if ($nama === "" || $nilai === "") {\n    $pesan = "Nama dan nilai wajib diisi.";\n  } else {\n    $status = ((int)$nilai >= 75) ? "Lulus" : "Remedial";\n    $pesan = htmlspecialchars($nama) . ": " . $status;\n  }\n}\n?>\n<form method="post">\n  <input name="nama" placeholder="Nama">\n  <input name="nilai" type="number" placeholder="Nilai">\n  <button type="submit">Proses</button>\n</form>\n<p><?= $pesan ?></p>\n',
  'lines':['Baris 2-4: Mengambil data POST dengan null coalescing.','Baris 5-13: Validasi dan proses saat form dikirim.','Baris 10: htmlspecialchars mencegah output HTML berbahaya.','Baris 15-20: Form HTML mengirim data ke skrip yang sama.']
 },
 'sql': {
  'code': 'CREATE TABLE siswa (\n  id INTEGER PRIMARY KEY AUTOINCREMENT,\n  nis TEXT UNIQUE NOT NULL,\n  nama TEXT NOT NULL,\n  kelas TEXT NOT NULL\n);\n\nINSERT INTO siswa (nis, nama, kelas) VALUES\n("1001", "Alya", "XI PPLG 1"),\n("1002", "Bima", "XI PPLG 1");\n\nSELECT id, nis, nama, kelas\nFROM siswa\nORDER BY nama ASC;\n',
  'lines':['Baris 1-6: Membuat tabel siswa dengan primary key.','Baris 8-10: Menambah dua data contoh.','Baris 12-14: Menampilkan data terurut berdasarkan nama.']
 }
}

def make_week(global_id, semester, week_num):
    topic, desc, objectives, lang = WEEK_TOPICS[global_id]
    mod_id = module_for_week(semester, week_num)
    ex = EXAMPLES[lang]
    code = ex['code'].replace('Profil Kelas PPLG', topic) if lang=='html' else ex['code']
    return {
        'id': global_id,
        'semester': semester,
        'week_number': week_num,
        'module_id': mod_id,
        'title': topic,
        'description': desc,
        'objectives': objectives,
        'prerequisites': ['Menyelesaikan minggu sebelumnya' if global_id>1 else 'Mampu menggunakan komputer dasar', 'Memiliki browser dan text editor'],
        'concepts': [
            {'term': topic, 'explanation': f'{topic} adalah bagian penting dalam pembelajaran web development. Dalam konteks SMK PPLG, konsep ini digunakan untuk membangun aplikasi web yang nyata dan bermanfaat.'},
            {'term': 'Penerapan Praktis', 'explanation': f'Siswa menerapkan {topic.lower()} melalui contoh langsung, lalu memodifikasi kode untuk memahami efek setiap perubahan.'}
        ],
        'visual': {'type':'mermaid','code': f'flowchart LR\n  A[Input/Permasalahan] --> B[{topic}]\n  B --> C[Contoh Kode]\n  C --> D[Hasil di Browser/Server]\n  D --> E[Latihan Siswa]'},
        'analogy': f'Bayangkan {topic.lower()} seperti menyiapkan bagian penting dari sebuah bengkel kerja: jika bagiannya tepat, pekerjaan berikutnya menjadi lebih mudah dan rapi.',
        'syntax': [{'label': f'Sintaks dasar {lang.upper()}', 'code': code.splitlines()[0] if code else '', 'language': lang}],
        'example': {'title': f'Contoh: {topic}', 'language': lang, 'code': code, 'line_explanations': ex['lines']},
        'live_coding': {'title': f'Demo Guru: {topic}', 'steps': [
            {'title':'Langkah 1 - Siapkan struktur','instruction':'Buat kerangka awal.','code':code[:max(40,len(code)//3)],'explanation':'Mulai dari struktur paling kecil agar mudah dipahami.','expected':'Kerangka dasar tampil.'},
            {'title':'Langkah 2 - Tambahkan logika/tampilan','instruction':'Lengkapi bagian utama.','code':code[:max(80,len(code)//2)],'explanation':'Tambahkan bagian inti sesuai tujuan materi.','expected':'Fitur utama mulai terlihat.'},
            {'title':'Langkah 3 - Uji dan perbaiki','instruction':'Jalankan dan cek hasil.','code':code,'explanation':'Uji kode, baca error, lalu perbaiki.','expected':'Contoh berjalan sesuai harapan.'}
        ]},
        'common_mistakes':[f'Salah menulis sintaks {lang}. Perbaiki dengan mengecek pesan error dan dokumentasi.','Tidak menguji kode setelah perubahan kecil. Biasakan simpan dan jalankan sering.','Menyalin kode tanpa memahami fungsinya. Baca tiap baris dan ubah sedikit untuk eksperimen.'],
        'challenge': {'title': f'Tantangan: Modifikasi {topic}', 'instruction': f'Ubah contoh {topic.lower()} dengan menambah satu fitur baru yang relevan.', 'hint':'Mulai dari perubahan kecil, uji, lalu tambah fitur berikutnya.'},
        'independent_practice': {'instruction': f'Buat versi sendiri dari materi {topic.lower()} dengan tema berbeda (misalnya data sekolah/kantin/perpustakaan).', 'criteria':['Kode berjalan tanpa error','Struktur rapi','Memenuhi tujuan pembelajaran']},
        'success_criteria':[f'Siswa dapat menjelaskan konsep {topic.lower()}.',f'Siswa dapat menulis dan menjalankan contoh {lang}.','Siswa dapat memperbaiki kesalahan umum.'],
        'reflection':[f'Apa bagian paling penting dari {topic.lower()}?','Kesalahan apa yang kamu temui dan bagaimana memperbaikinya?','Bagaimana materi ini dipakai di proyek web nyata?']
    }

def build_curriculum():
    weeks=[]
    gid=1
    for sem in [1,2]:
        for wn in range(1,21):
            weeks.append(make_week(gid, sem, wn))
            gid+=1
    data={"meta":{"title":"Kurikulum Web Development PPLG","total_weeks":40,"total_jp":320,"semesters":2},"modules":MODULES,"weeks":weeks}
    (CUR/'curriculum.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    return data

def build_questions():
    qs=[]
    categories=["pemahaman konsep","membaca kode","prediksi output","debugging","melengkapi kode","membuat program","memodifikasi program","pemahaman konsep"]
    for m in MODULES:
        for i in range(8):
            cat=categories[i]
            qid=f"q-{m['id']}-{i+1:02d}"
            base=f"Modul {m['number']} - {m['title']}: "
            if i%4==0:
                qs.append({"id":qid,"module_id":m['id'],"category":cat,"difficulty":["beginner","beginner","intermediate","advanced"][i%4],"type":"multiple_choice","question":base+f"Apa tujuan utama dari {m['title'].lower()}?","code":"","options":[f"Memahami dan menerapkan {m['title'].lower()}", "Menghapus semua file proyek", "Menghindari praktik kode", "Menonaktifkan browser"],"answer":f"Memahami dan menerapkan {m['title'].lower()}","explanation":f"Modul ini berfokus pada {m['description']}","points":10})
            elif i%4==1:
                qs.append({"id":qid,"module_id":m['id'],"category":cat,"difficulty":"intermediate","type":"true_false","question":base+f"{m['title']} harus dipraktikkan dengan contoh kode yang dapat dijalankan.","code":"","options":["Benar","Salah"],"answer":"Benar","explanation":"Praktik langsung membantu siswa memahami konsep dan error.","points":10})
            elif i%4==2:
                qs.append({"id":qid,"module_id":m['id'],"category":cat,"difficulty":"intermediate","type":"prediction","question":base+"Apa hasil dari kode sederhana ini?","code":"let a=2; let b=3; console.log(a+b);","options":[],"answer":"5","explanation":"2 + 3 menghasilkan 5.","points":10})
            else:
                qs.append({"id":qid,"module_id":m['id'],"category":cat,"difficulty":"advanced","type":"debugging","question":base+"Perbaiki kode berikut agar tidak error.","code":"<p>Halo</h1>","options":[],"answer":"<p>Halo</p>","explanation":"Tag pembuka dan penutup harus sesuai.","points":10})
    (CONTENT/'questions.json').write_text(json.dumps({"questions":qs},ensure_ascii=False,indent=2),encoding='utf-8')
    return qs

def build_practice(curriculum):
    weeks=[]
    for w in curriculum['weeks']:
        ex=[]
        base=f"Minggu {w['week_number']} - {w['title']}"
        ex.append({"id":f"w{w['id']}-konsep","type":"konsep","title":f"Pemahaman {w['title']}","difficulty":"beginner","instruction":f"Jelaskan dengan kata-kata sendiri konsep {w['title'].lower()} dan berikan satu contoh penggunaan.","objective":"Memahami konsep","starter_code":"","expected_output":"Penjelasan singkat dan contoh yang relevan.","hints":["Gunakan analogi dari materi.","Sebutkan contoh nyata."],"rubric":{"function":30,"code":20,"structure":15,"ux":15,"debugging":10,"presentation":10},"solution":f"{w['title']} penting karena {w['description']}","validation":{"type":"manual","checks":[]}})
        ex.append({"id":f"w{w['id']}-coding1","type":"coding_dasar","title":f"Coding Dasar 1 - {w['title']}","difficulty":"beginner","instruction":f"Buat contoh sederhana sesuai materi {w['title']}.","objective":"Mampu menulis kode dasar","starter_code":w['example']['code'][:120],"expected_output":"Kode berjalan sesuai contoh dasar.","hints":["Ikuti contoh materi.","Uji setelah perubahan."],"rubric":{"function":30,"code":20,"structure":15,"ux":15,"debugging":10,"presentation":10},"solution":w['example']['code'],"validation":{"type":"manual","checks":[]}})
        ex.append({"id":f"w{w['id']}-coding2","type":"coding_dasar","title":f"Coding Dasar 2 - {w['title']}","difficulty":"beginner","instruction":f"Tambahkan satu elemen/fitur sederhana pada contoh {w['title']}.","objective":"Memodifikasi contoh dasar","starter_code":w['example']['code'],"expected_output":"Ada tambahan fitur yang terlihat/berfungsi.","hints":["Tambah satu hal dulu."],"rubric":{"function":30,"code":20,"structure":15,"ux":15,"debugging":10,"presentation":10},"solution":w['example']['code'],"validation":{"type":"manual","checks":[]}})
        ex.append({"id":f"w{w['id']}-modifikasi","type":"modifikasi","title":f"Modifikasi Kode - {w['title']}","difficulty":"intermediate","instruction":"Ubah perilaku/tampilan kode agar sesuai kebutuhan baru.","objective":"Melatih adaptasi kode","starter_code":w['example']['code'],"expected_output":"Kode termodifikasi dan tetap berjalan.","hints":["Baca kode baris demi baris."],"rubric":{"function":30,"code":20,"structure":15,"ux":15,"debugging":10,"presentation":10},"solution":w['example']['code'],"validation":{"type":"manual","checks":[]}})
        ex.append({"id":f"w{w['id']}-problem","type":"problem_solving","title":f"Problem Solving - {w['title']}","difficulty":"intermediate","instruction":f"Selesaikan masalah kecil terkait {w['title'].lower()} tanpa melihat solusi terlebih dahulu.","objective":"Melatih pemecahan masalah","starter_code":"","expected_output":"Solusi berfungsi dan dapat dijelaskan.","hints":["Pecah masalah jadi langkah kecil."],"rubric":{"function":30,"code":20,"structure":15,"ux":15,"debugging":10,"presentation":10},"solution":"Gunakan langkah: pahami masalah, tulis rencana, implementasi, uji, perbaiki.","validation":{"type":"manual","checks":[]}})
        ex.append({"id":f"w{w['id']}-project","type":"proyek_mini","title":f"Proyek Mini - {w['title']}","difficulty":"advanced","instruction":f"Buat proyek mini yang menerapkan {w['title'].lower()}.","objective":"Menerapkan materi dalam konteks nyata","starter_code":"","expected_output":"Proyek mini berjalan dan memenuhi kriteria.","hints":["Gunakan data sekolah.","Uji fitur utama."],"rubric":{"function":30,"code":20,"structure":15,"ux":15,"debugging":10,"presentation":10},"solution":"Proyek mini sesuai rubrik.","validation":{"type":"manual","checks":[]}})
        weeks.append({"id":w['id'],"semester":w['semester'],"week_number":w['week_number'],"module_id":w['module_id'],"exercises":ex})
    (CONTENT/'practice.json').write_text(json.dumps({"weeks":weeks},ensure_ascii=False,indent=2),encoding='utf-8')
    return weeks

if __name__=='__main__':
    cur=build_curriculum()
    qs=build_questions()
    pr=build_practice(cur)
    print('weeks',len(cur['weeks']),'modules',len(cur['modules']),'questions',len(qs),'practice_weeks',len(pr))
