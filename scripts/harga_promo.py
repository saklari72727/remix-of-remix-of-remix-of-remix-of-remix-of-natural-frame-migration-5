"""GGS Beauty price list (from the owner's GGS-Price-List.pdf; Nataru promo: DISKON_NATARU_BEAUTY), GGS Cowok price list (from the owner's GGS.png, written out
in full rupiah so halves like 12.500 stay exact; Nataru promo: DISKON_NATARU_COWOK, only for sections not set to 0 in DISKON_COWOK).
DISKON is only the default of harga_promo(). GGS Beauty exceptions: sections in DISKON_BEAUTY
(0 = not in the promo), rows in TANPA_DISKON (normal price only) and rows in HARGA_KHUSUS (a promo price the owner set by hand)."""
import re

DISKON = 0.5
DISKON_NATARU_COWOK = 0.3                                    # GGS Cowok Nataru promo (14-31 Dec 2026): only Hair Styling is in the promo
DISKON_COWOK = {'Hair Cut': 0, 'Addition': 0, 'Paket Ekonomis': 0}   # GGS Cowok section title -> discount; 0 means normal price only

DISKON_NATARU_BEAUTY = 0.3                                   # GGS Beauty Nataru promo (14-31 Dec 2026): 30% off unless listed below
DISKON_BEAUTY = {'Bundling Package': 0, 'Haircuts & Styling': 0}   # GGS Beauty section title -> discount; 0 means normal price only
TANPA_DISKON = {'Motif', 'Motif sulit', 'Tambah aksesoris', 'Potong rambut'}  # rows that stay at the normal price (haircuts, also the children's one)
HARGA_KHUSUS = {'Kuku asli polos/glitter': '35.000', 'Kuku asli kaki': '35.000', 'Nail art': '35.000'}     # row -> promo price set by the owner

def rupiah(n):
    return f'{n:,}'.replace(',', '.')

def harga_promo(normal, diskon=DISKON):
    """'50.000 - 100.000' -> '25.000 - 50.000', 'Start 100K' -> 'Start 50K'."""
    def half(m):
        t = m.group(0)
        if m.group(2):                                   # "100K"
            return f'{round(int(m.group(1)) * (1 - diskon))}K'
        return rupiah(round(int(t.replace('.', '')) * (1 - diskon)))
    return re.sub(r'(\d[\d.]*)(K)?', half, normal)

def promo_baris(name, normal, diskon=DISKON):
    """Promo price of one row, or None when the row is sold at the normal price."""
    if not diskon or name in TANPA_DISKON: return None
    return HARGA_KHUSUS.get(name) or harga_promo(normal, diskon)

# (tab label, [(section title, [(treatment, normal price)])])
SLIDES = [
    ('Nail', [('Nail Art & Design', [
        ('Press On Nail', '50.000 - 100.000'), ('Kuku asli polos/glitter', '50.000'),
        ('Kuku asli cat eye', '100.000'), ('Kuku asli full cat eye + chrome', '150.000'), ('Fake nail', '100.000'),
        ('Motif', '5.000 - 10.000'), ('Kuku palsu full cat eye + chrome', '250.000'), ('Motif sulit', '10.000 - 15.000'),
        ('Kuku asli kaki', '50.000'), ('Tambah aksesoris', '2.000 - 3.000'), ('Tambah nail 1 jari', '10.000'),
        ('Remover nail', '25.000')])]),
    ('Hair', [('Haircuts & Styling', [
        ('Cuci rambut', '25.000'), ('Cuci blow', '50.000'), ('Cuci catok', '50.000'),
        ('Cuci catok/curly rambut sambung', '60.000'), ('Cuci curly', '55.000'), ('Curly rambut', '45.000'),
        ('Curly rambut sambung', '55.000'), ('Catok rambut pendek', '40.000'), ('Catok rambut panjang', '45.000'),
        ('Catok rambut sambung', '50.000'), ('Potong rambut', '50.000'), ('Potong poni', '20.000'),
        ('Potong cuci catok', '85.000'), ('Potong cuci curly', '90.000'), ('Potong cuci blow', '85.000')])]),
    ('Colour', [
        ('Colouring Full Warna · No Bleaching', [('Pendek', '200.000 - 250.000'), ('Sedang', '250.000 - 450.000'), ('Panjang', '350.000 - 600.000')]),
        ('Colouring Full Warna · Bleaching', [('Pendek', '350.000 - 450.000'), ('Sedang', '400.000 - 600.000'), ('Panjang', '550.000 - 800.000')]),
        ('Creambath', [('Creambath cultusia', '80.000'), ('Creambath CBD', '120.000'), ('Creambath makarizo', '120.000'),
                       ('Creambath L’Oréal', '150.000'), ('Creambath L’Oréal warna', '175.000')])]),
    ('Treatment', [
        ('Hair Treatment', [('Masker ketombe', '150.000'), ('Treatment ketombe', '250.000'), ('Treatment kutu anak (1-5 th) + catok', '175.000'), ('Treatment kutu dewasa + catok', '200.000'),
                            ('Treatment rambut bercabang', '100.000')]),
        ('Keratin Treatment', [('Pendek (tipis - tebal)', '550.000'), ('Sedang (tipis - tebal)', '650.000 - 700.000'), ('Panjang', '600.000 - 800.000')]),
        ('Keratin Smoothing', [('Pendek', '350.000'), ('Sedang', '450.000 - 550.000'), ('Panjang', '600.000 - 800.000')]),
        ('Colouring Highlight', [('Pendek', '350.000'), ('Sedang', '450.000 - 700.000'), ('Panjang', '650.000 - 1.000.000')])]),
    ('Massage', [
        ('Massage Service', [('Full body massage 60 menit', '90.000'), ('Full body massage 90 menit', '120.000'), ('Reflexion 60 menit', '95.000'),
                             ('Pijat urut tradisional khusus pria', 'Start 100K')]),
        ('Face Treatment', [('Totok wajah + masker 45 menit', '65.000')]),
        ('MeniPedi', [('MeniPedi', '120.000'), ('Menicure', '70.000'), ('Pedicure', '80.000')])]),
    ('Body', [('Body Treatment', [
        ('Ratus', '50.000'), ('Waxing ketiak', '50.000'), ('Masker ketiak', '30.000'), ('Waxing tangan', '85.000'),
        ('Waxing kaki', '130.000'), ('Waxing tangan + kaki', '190.000'), ('Waxing ketiak + tangan + kaki', '230.000'),
        ('Bekam full body', '140.000'), ('Bekam punggung', '75.000'), ('Bekam tangan', '50.000'), ('Bekam kaki', '50.000'),
        ('Lulur scrub badan', '80.000'), ('Masker badan', '60.000'), ('Lulur + masker', '120.000')])]),
    ('Paket & Anak', [('Bundling Package', [
        ('Body massage + reflexy · 90 menit', '140.000'), ('Body massage + kerok · 90 menit', '145.000'),
        ('Body massage + scrub + masker badan · 120 menit', '180.000'), ('Body massage + totok wajah · 90 menit', '155.000'),
        ('Body massage + reflexy + scrub · 120 menit', '200.000'), ('Body massage + reflexy + totok wajah · 120 menit', '200.000'),
        ('Body massage + reflexy + kerok · 120 menit', '195.000'), ('Body massage + bekam', '170.000')]),
        ('Khusus Treatment Anak', [
        ('Potong rambut', '70.000'), ('Nail art', '50.000'), ('Creambath', '80.000'), ('Treatment kutu (1-5 tahun)', '175.000')])]),
]

# GGS Cowok (Barber Hairstudio). Rows may carry a third item: what the package includes, drawn on a second line.
SLIDES_COWOK = [
    ('Hair Cut & Addition', [
        ('Hair Cut', [('Anak & Pelajar', '25.000'), ('Dewasa (only cut)', '35.000'), ('Botak Licin', '40.000'), ('Panjang Gondrong', '40.000')]),
        ('Addition', [('Keramas', '10.000'), ('Potong Kumis', '10.000'), ('Potong Jenggot', '10.000'), ('Pijat Kepala · 15 menit', '25.000'),
                      ('Masker / Facial & Pijat Muka · 15 menit', '30.000'), ('Pijat Kepala Muka Facial Bahu · 30 menit', '50.000'),
                      ('Creambath Pijat Kepala Bahu · 30 menit', '75.000')])]),
    ('Styling & Paket', [
        ('Hair Styling', [('Perming', '250.000'), ('Keratin Smoothing', '300.000'), ('Colouring No Bleaching', '300.000'),
                          ('Colouring Bleaching', '350.000'), ('Highlight No Bleaching', '250.000'), ('Highlight Bleaching', '300.000')]),
        ('Paket Ekonomis', [
            ('Paket G (Ganteng)', '45.000', 'Potong + Pijat Bahu · 15 menit'),
            ('Paket GP (Ganteng Pisan)', '50.000', 'Potong + Pijat Kepala Bahu + Keramas · 15 menit'),
            ('Paket GPS (Ganteng Pisan Sob)', '100.000', 'Potong + Creambath Pijat Kepala Bahu + Tonik · 30 menit'),
            ('Paket GPSS (Ganteng Pisan Sob Sob)', '75.000', 'Potong + Keramas Tonik + Pijat Kepala Muka + Facial · 30 menit')])]),
]
