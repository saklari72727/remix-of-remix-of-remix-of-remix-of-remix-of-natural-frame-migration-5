"""Run: python3 scripts/test_harga_promo.py  — GGS Cowok Nataru promo: 30% off Hair Styling only. GGS Beauty Nataru promo: 30% off with the owner's exceptions."""
from harga_promo import harga_promo, promo_baris, SLIDES, SLIDES_COWOK, DISKON_COWOK, DISKON_NATARU_COWOK, DISKON_BEAUTY, DISKON_NATARU_BEAUTY

def test_single_price_is_halved():
    assert harga_promo('50.000') == '25.000'
    assert harga_promo('25.000') == '12.500'
    assert harga_promo('175.000') == '87.500'

def test_range_halves_both_ends():
    assert harga_promo('650.000 - 1.000.000') == '325.000 - 500.000'
    assert harga_promo('2.000 - 3.000') == '1.000 - 1.500'

def test_start_price_in_k():
    assert harga_promo('Start 100K') == 'Start 50K'

def test_price_list_is_complete():
    assert sum(len(rows) for _, secs in SLIDES for _, rows in secs) == 86

def beauty_promo(name):
    for _, secs in SLIDES:
        for title, rows in secs:
            for r in rows:
                if r[0] == name: return r[1], promo_baris(r[0], r[1], DISKON_BEAUTY.get(title, DISKON_NATARU_BEAUTY))
    raise KeyError(name)

def test_beauty_bundling_is_not_in_the_promo():
    for _, secs in SLIDES:
        for title, rows in secs:
            if title == 'Bundling Package':
                assert len(rows) == 8 and all(promo_baris(r[0], r[1], DISKON_BEAUTY.get(title, DISKON_NATARU_BEAUTY)) is None for r in rows)

def test_beauty_plain_nails_are_35000():
    assert beauty_promo('Kuku asli polos/glitter') == ('50.000', '35.000')
    assert beauty_promo('Kuku asli kaki') == ('50.000', '35.000')

def test_beauty_kuku_asli_motif_is_removed():
    assert all(r[0] != 'Kuku asli motif' for _, secs in SLIDES for _, rows in secs for r in rows)

def test_beauty_motif_and_accessories_have_no_discount():
    for n in ('Motif', 'Motif sulit', 'Tambah aksesoris'): assert beauty_promo(n)[1] is None

def test_beauty_nataru_is_30_percent_off():
    assert beauty_promo('Kuku asli cat eye') == ('100.000', '70.000')
    assert beauty_promo('Treatment rambut bercabang') == ('100.000', '70.000')
    assert beauty_promo('Masker ketombe') == ('150.000', '105.000')
    assert beauty_promo('Treatment kutu dewasa + catok') == ('200.000', '140.000')

def test_beauty_haircut_and_styling_is_not_in_the_promo():
    rows = [r for _, secs in SLIDES for t, rs in secs if t == 'Haircuts & Styling' for r in rs]
    assert len(rows) == 15 and all(beauty_promo(r[0])[1] is None for r in rows if r[0] != 'Potong rambut')
    assert all(promo_baris(r[0], r[1], DISKON_BEAUTY['Haircuts & Styling']) is None for r in rows)

def cowok_promo(name):
    for _, secs in SLIDES_COWOK:
        for title, rows in secs:
            for r in rows:
                if r[0] == name: return promo_baris(r[0], r[1], DISKON_COWOK.get(title, DISKON_NATARU_COWOK))
    raise KeyError(name)

def test_cowok_nataru_promo_is_hair_styling_only():
    for _, secs in SLIDES_COWOK:
        for title, rows in secs:
            for r in rows: assert (cowok_promo(r[0]) is not None) == (title == 'Hair Styling'), r[0]

def test_cowok_hair_styling_is_30_percent_off():
    assert cowok_promo('Perming') == '175.000'
    assert cowok_promo('Keratin Smoothing') == '210.000'
    assert cowok_promo('Colouring Bleaching') == '245.000'

def test_beauty_children_haircut_is_not_in_the_promo_but_other_children_treatments_are():
    kids = dict((r[0], promo_baris(r[0], r[1], DISKON_BEAUTY.get(t, DISKON_NATARU_BEAUTY))) for _, secs in SLIDES for t, rs in secs if t == 'Khusus Treatment Anak' for r in rs)
    assert kids['Potong rambut'] is None and kids['Creambath'] == '56.000'

def test_beauty_children_nail_art_and_lice_match_the_main_list():
    assert beauty_promo('Nail art') == ('50.000', '35.000')
    assert beauty_promo('Treatment kutu (1-5 tahun)') == beauty_promo('Treatment kutu anak (1-5 th) + catok') == ('175.000', '122.500')

def test_cowok_price_list_is_complete():
    assert sum(len(rows) for _, secs in SLIDES_COWOK for _, rows in secs) == 21

if __name__ == '__main__':
    for n, f in list(globals().items()):
        if n.startswith('test_'): f(); print('ok', n)
