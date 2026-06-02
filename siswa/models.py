from django.db import models

# Create your models here.


class Siswa(models.Model):
    nama = models.CharField(max_length=100)
    status = models.CharField(max_length=20)
    nilai = models.IntegerField(default=0)

    # Field tambahan untuk mendukung query Raw SQL di views.py kamu
    umur = models.IntegerField(default=0, null=True, blank=True)
    tgl_lahir = models.DateField(null=True, blank=True)
    status_hadir = models.CharField(max_length=20, null=True, blank=True)
    nilai_akhir = models.IntegerField(default=0, null=True, blank=True)

    class Meta:
        db_table = 'siswa'  # Menyamakan nama tabel dengan query "FROM siswa" di views.py

    def __str__(self):
        return self.nama
