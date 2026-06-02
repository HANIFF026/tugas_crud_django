from django.shortcuts import render, redirect, get_object_or_404
from django.db import connection

def dictfetchall(cursor):
    """Mengubah hasil query database menjadi bentuk Python Dictionary (Semua Data)"""
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def dictfetchone(cursor):
    """Mengubah satu hasil query menjadi dictionary (Satu Data)"""
    columns = [col[0] for col in cursor.description]
    row = cursor.fetchone()
    if row is None:
        return None
    return dict(zip(columns, row))


# 1. READ: Menampilkan Semua Daftar Siswa
def siswa_list(request):
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, nama, umur, tgl_lahir, status_hadir, nilai_akhir
            FROM siswa
            ORDER BY id DESC
        """)
        data_siswa = dictfetchall(cursor)

    return render(request, 'list.html', {
        'data': data_siswa
    })


# 2. DETAIL: Melihat Detail 1 Siswa
def siswa_detail(request, id):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM siswa WHERE id = %s", [id])
        siswa = dictfetchone(cursor)    

    return render(request, 'detail.html', {'siswa': siswa})


# 3. CREATE: Tambah Data Siswa Baru (Menerima string 'True'/'False')
def siswa_create(request):
    if request.method == 'POST':
        nama = request.POST.get('nama', '').strip()
        umur = request.POST.get('umur', '').strip()
        tgl_lahir = request.POST.get('tgl_lahir', None)
        nilai_akhir = request.POST.get('nilai_akhir', '0.0')

        # 🎯 Paling Berpengaruh: Menangkap data dari Radio Button HTML
        status_hadir_raw = request.POST.get('status_hadir', 'True')

        if not tgl_lahir or tgl_lahir == '':
            tgl_lahir = None

        # 🎯 Konversi String 'True'/'False' HTML menjadi Boolean asli Python untuk PostgreSQL
        status_hadir = True if status_hadir_raw == 'True' else False

        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO siswa (nama, umur, tgl_lahir, status_hadir, nilai_akhir)
                VALUES (%s, %s, %s, %s, %s)
                """,
                [nama, umur, tgl_lahir, status_hadir, nilai_akhir]
            )

        return redirect('siswa_list') 

    return render(request, 'create.html')


# 4. UPDATE: Mengedit Data Siswa
def siswa_update(request, id):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM siswa WHERE id = %s", [id])
        siswa = dictfetchone(cursor)

    if request.method == 'POST':
        nama = request.POST.get('nama', '').strip()
        umur = request.POST.get('umur')
        tgl_lahir = request.POST.get('tgl_lahir')
        nilai_akhir = request.POST.get('nilai_akhir')

        # 🎯 Mengambil data Radio Button saat edit halaman
        status_hadir_raw = request.POST.get('status_hadir', 'True')

        if not tgl_lahir or tgl_lahir == '':
            tgl_lahir = None

        # 🎯 Konversi ke Boolean
        status_hadir = True if status_hadir_raw == 'True' else False

        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE siswa
                SET nama = %s,
                    umur = %s,
                    tgl_lahir = %s,
                    status_hadir = %s,
                    nilai_akhir = %s
                WHERE id = %s
                """,
                [nama, umur, tgl_lahir, status_hadir, nilai_akhir, id]
            )

        return redirect('siswa_list')

    return render(request, 'update.html', {'siswa': siswa})


# 5. DELETE: Menghapus Data Siswa
def siswa_delete(request, id):
    if request.method == 'POST':
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM siswa WHERE id = %s", [id])
        return redirect('siswa_list')

    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM siswa WHERE id = %s", [id])
        siswa = dictfetchone(cursor)

    return render(request, 'delete.html', {'siswa': siswa})