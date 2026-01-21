from flask import render_template
from app import app

@app.route('/')
def index():
    """Homepage dengan hero section dan overview OSIS"""
    return render_template('index.html')

@app.route('/about')
def about():
    """Halaman About Us dengan informasi lengkap tentang OSIS"""
    return render_template('about.html')

@app.route('/program-kerja')
def program_kerja():
    """Halaman Program Kerja untuk menampilkan program-program OSIS"""
    return render_template('program_kerja.html')

@app.route('/struktur-organisasi')
def struktur_organisasi():
    """Halaman Struktur Organisasi dengan informasi pengurus"""
    return render_template('struktur_organisasi.html')

@app.route('/sekbid')
def sekbid():
    """Halaman Sekbid dengan detail setiap seksi bidang"""
    return render_template('sekbid.html')
