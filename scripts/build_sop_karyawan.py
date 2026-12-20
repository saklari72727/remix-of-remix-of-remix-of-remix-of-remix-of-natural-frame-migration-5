"""Staff SOP sheets, A4 portrait at 300 dpi (2480x3508): one PNG per sheet plus one print PDF.
Usage: build_sop_karyawan.py COLLAB_POSTER FONTS_DIR OUTDIR
COLLAB_POSTER is a finished Beauty x Barber poster; its header rows (both logos and wordmarks) are lifted as the letterhead.
All wording is in the constants below.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, M = 2480, 3508, 170
PAPER, ROSE, WINE, GOLD, INK, CARD = (250, 242, 238), (194, 24, 91), (84, 16, 46), (176, 132, 56), (40, 30, 34), (255, 252, 250)
HDR_ROWS, HDR_SCALE = (110, 500), .8

ATURAN = ('Aturan Umum Karyawan', 'Wajib dipatuhi seluruh karyawan GGS Beauty & GGS Barber', 'aturan-umum', (
    ('A', 'ATURAN UMUM SALON', (
        'Hadir tepat waktu dan sudah siap bekerja sebelum salon buka.',
        'Berpakaian rapi dan bersih sesuai ketentuan, serta menjaga penampilan.',
        'Bersikap ramah, sopan, dan jujur kepada pelanggan maupun sesama karyawan.',
        'Tidak bermain HP, makan, atau merokok di depan pelanggan dan di area pelayanan.',
        'Mengutamakan pelanggan; tidak mengobrol atau bercanda berlebihan saat melayani.',
        'Menjaga alat dan produk salon; segera laporkan bila ada yang rusak atau habis.',
        'Minta izin kepada atasan bila berhalangan hadir atau perlu meninggalkan salon.')),
    ('B', 'RUANG TERAPIS WAJIB STERIL', (
        'Dilarang tidur di ruang terapis.',
        'Dilarang menunggu, beristirahat, makan, atau minum di ruang terapis.',
        'Ruang terapis hanya dipakai saat melayani pelanggan.',
        'Selesai treatment: ganti alas dan handuk, bersihkan ruangan, lalu segera keluar.')),
    ('C', 'TEMPAT MENUNGGU', (
        'Saat tidak melayani, karyawan menunggu di ruang tengah atau di depan.',
        'Selama menunggu tetap siaga dan siap menyambut pelanggan yang datang.')),
    ('D', 'KEBERSIHAN', (
        'Cuci tangan sebelum dan sesudah melayani pelanggan.',
        'Bersihkan dan sterilkan alat setiap selesai dipakai.',
        'Gunakan handuk, alas, dan kain yang bersih untuk setiap pelanggan.',
        'Sapu rambut dan rapikan area kerja segera setelah pelanggan selesai.',
        'Buang sampah pada tempatnya; jaga ruang tengah, area depan, dan toilet tetap bersih.',
        'Jaga kebersihan diri: badan, pakaian, dan kuku selalu bersih dan rapi.')),
))
# owner's own list (sections D, E and I of their rule book); a section may carry an intro line before its steps
TANGGUNG = ('Tanggung Jawab & Sanksi', 'Tanggung jawab pekerjaan, larangan selama jam kerja, serta sanksi dan evaluasi', 'tanggung-jawab-sanksi', (
    ('A', 'TANGGUNG JAWAB PEKERJAAN', (
        'Setiap karyawan wajib menjalankan tugas sesuai posisi masing-masing.',
        'Tidak boleh memilih-milih pekerjaan.',
        'Wajib membantu rekan kerja ketika dibutuhkan dan pekerjaan sendiri sudah terkendali.',
        'Peralatan kerja harus dibersihkan setelah digunakan.',
        'Area kerja harus selalu bersih dan rapi.',
        'Periksa kembali peralatan sebelum dan sesudah bekerja.',
        'Dilarang membiarkan pelanggan menunggu tanpa kepastian.',
        'Setiap karyawan bertanggung jawab atas hasil pekerjaannya.',
        'Karyawan shift yang hari itu belum melayani tamu WAJIB melayani tamu yang datang ½ jam sebelum jam pulang (masuk uang lembur).')),
    ('B', 'LARANGAN SELAMA JAM KERJA', (
        'Dilarang bermain HP untuk kepentingan pribadi saat melayani pelanggan.',
        'Dilarang tidur atau bermalas-malasan saat jam kerja.',
        'Dilarang bergosip, bertengkar, atau membuat kelompok yang menimbulkan perpecahan.')),
    ('C', 'SANKSI DAN EVALUASI', (
        'Teguran lisan.',
        'Teguran tertulis.',
        'Jika teguran masih diabaikan: denda berupa nominal uang sesuai kesalahan yang dilakukan.',
        'Surat peringatan sesuai tingkat pelanggaran.',
        'Evaluasi kinerja dan pembinaan.',
        'Tindakan lanjutan sesuai peraturan perusahaan dan ketentuan ketenagakerjaan yang berlaku.'),
     'Pelanggaran terhadap peraturan akan ditindaklanjuti secara bertahap dan proporsional:'),
))
SAMBUT_SEMUA = ('UNTUK SEMUA KARYAWAN', (
    'Begitu pelanggan masuk: berdiri, tersenyum, dan tatap pelanggan.',
    'Ucapkan salam: “Selamat datang di GGS, ada yang bisa kami bantu?”',
    'Tanyakan layanan yang diinginkan dan apakah sudah reservasi.',
    'Persilakan duduk, lalu antar ke bagian yang dituju.',
    'Jangan biarkan pelanggan menunggu tanpa disapa.'))
# (division, accent, steps)
DIVISI = (
    ('RESEPSIONIS / KASIR', ROSE, (
        'Sambut pelanggan pertama kali dan catat nama serta layanannya.',
        'Cek reservasi, jelaskan harga dan promo yang berlaku.',
        'Beri tahu perkiraan waktu tunggu, lalu arahkan ke karyawan yang bertugas.',
        'Saat pembayaran: sebutkan total, ucapkan terima kasih.')),
    ('CAPSTER (BARBER)', GOLD, (
        'Sapa pelanggan dan perkenalkan diri, persilakan duduk di kursi barber.',
        'Tanyakan model potongan yang diinginkan; tunjukkan contoh bila perlu.',
        'Pasang kain penutup dengan rapi sebelum mulai.',
        'Selesai: perlihatkan hasil dengan cermin dan tanyakan apakah sudah sesuai.')),
    ('TERAPIS (BEAUTY)', ROSE, (
        'Jemput pelanggan di ruang tengah, sapa, dan perkenalkan diri.',
        'Antar ke ruang terapis yang sudah bersih dan siap dipakai.',
        'Jelaskan treatment yang akan dilakukan; tanyakan keluhan atau alergi.',
        'Selesai: antar pelanggan kembali ke kasir.')),
    ('HAIRSTYLIST (BEAUTY)', ROSE, (
        'Sapa pelanggan, perkenalkan diri, dan persilakan duduk di kursi salon.',
        'Tanyakan model atau warna rambut yang diinginkan; lihat kondisi rambutnya.',
        'Jelaskan proses, lama pengerjaan, dan harga sebelum mulai.',
        'Selesai: perlihatkan hasil dengan cermin dan beri saran perawatan.')),
    ('NAIL ARTIST', WINE, (
        'Sapa pelanggan dan persilakan duduk di meja nail art.',
        'Tanyakan desain dan warna yang diinginkan; tunjukkan katalog.',
        'Jelaskan harga sesuai desain sebelum mulai mengerjakan.',
        'Selesai: perlihatkan hasil dan beri tahu cara merawat kuku.')),
)
# spoken scripts before the work starts: (division, accent, lines)
SAPAAN = (
    ('TERAPIS  ·  SEBELUM MEMULAI TERAPI', ROSE, (
        '“Selamat datang, Kak. Perkenalkan, saya [nama], terapis yang akan melayani Kakak hari ini.”',
        '“Hari ini Kakak ambil treatment [nama treatment], ya? Ada keluhan atau bagian yang ingin difokuskan?”',
        '“Apakah Kakak punya alergi atau kulit sensitif?”',
        '“Kalau tekanannya terlalu kuat atau kurang, bilang saja ya, Kak. Kita mulai sekarang, ya.”')),
    ('NAIL ARTIST  ·  SEBELUM PASANG KUKU', WINE, (
        '“Halo, Kak. Saya [nama], yang akan mengerjakan kuku Kakak hari ini.”',
        '“Mau model seperti apa, Kak? Ada contoh fotonya, atau mau lihat katalog kami?”',
        '“Mau pakai cat yang mana, Kak? Silakan pilih warnanya.”',
        '“Kakak pakai promo atau tidak?” Pastikan harganya dulu, dengan promo atau harga normal.',
        '“Jadi modelnya [model], catnya [cat], harganya [harga] ya, Kak. Sudah sesuai? Kalau sudah, saya mulai, ya.”')),
    ('HAIRSTYLIST  ·  POTONG & STYLING', ROSE, (
        '“Halo, Kak. Saya [nama], hairstylist Kakak hari ini.”',
        '“Pengin modelnya seperti apa, Kak? Ada contoh fotonya?”',
        'Ulangi permintaannya: “Jadi modelnya seperti ini dan panjangnya segini ya, Kak?”',
        'Selesai, perlihatkan dengan cermin: “Sudah sesuai, Kak, atau masih ada yang mau dirapikan?”')),
    ('HAIRSTYLIST  ·  COLOURING', GOLD, (
        '“Mau warna apa, Kak? Contohnya seperti apa? Boleh tunjukkan fotonya atau pilih dari katalog warna.”',
        '“Sebelum dicat semua, saya tes dulu di ujung rambut ya, Kak, supaya warnanya pasti.”',
        'Setelah tes, tunjukkan hasilnya: “Warnanya sudah sesuai, Kak?”',
        'Sudah sesuai: “Baik, saya lanjutkan cat ke seluruh rambut ya, Kak.” Belum sesuai: sesuaikan warnanya dan tes ulang, jangan langsung dicat keseluruhan.')),
)
PAMIT = ('SAAT PELANGGAN PULANG', '“Terima kasih, Kak. Ditunggu kedatangannya kembali.”')
FOOT = 'SOP KARYAWAN  ·  GGS BEAUTY SALON & SPA  ×  GGS BARBER HAIRSTUDIO'

def main():
    collab, fonts_dir, outdir = sys.argv[1:4]
    src = Image.open(collab).convert('RGB')

    def font(size, weight=500, serif=False):
        f = ImageFont.truetype(str(Path(fonts_dir) / ('playfair.ttf' if serif else 'dmsans.ttf')), size)
        f.set_variation_by_axes([weight] if serif else [14, weight])
        return f

    hdr = src.crop((0, HDR_ROWS[0], src.width, HDR_ROWS[1]))
    hdr = hdr.resize((round(hdr.width * HDR_SCALE), round(hdr.height * HDR_SCALE)), Image.LANCZOS)
    # fade the lifted rows into the sheet at the left and right ends
    hm = Image.new('L', hdr.size, 255); hd = ImageDraw.Draw(hm)
    for x in range(60):
        hd.line((x, 0, x, hdr.height), fill=round(255 * x / 60)); hd.line((hdr.width - 1 - x, 0, hdr.width - 1 - x, hdr.height), fill=round(255 * x / 60))

    def wrap(d, text, f, width):
        lines, cur = [], ''
        for word in text.split():
            t = (cur + ' ' + word).strip()
            if d.textlength(t, font=f) <= width or not cur: cur = t
            else: lines.append(cur); cur = word
        return lines + [cur]

    def sheet(title, sub):
        img = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(img)
        img.paste(hdr, ((W - hdr.width) // 2, 60), hm)
        y = 60 + hdr.height + 20
        d.line((M, y, W - M, y), fill=GOLD, width=5)
        d.text((W // 2, y + 80), 'S T A N D A R   O P E R A S I O N A L   P R O S E D U R', font=font(40, 700), fill=WINE, anchor='mm')
        d.text((W // 2, y + 205), title, font=font(150, 700, True), fill=ROSE, anchor='mm')
        d.text((W // 2, y + 335), sub, font=font(46, 500), fill=INK, anchor='mm')
        # footer band: Beauty rose and Barber gold
        d.rectangle((0, H - 120, W // 2, H), fill=ROSE); d.rectangle((W // 2, H - 120, W, H), fill=GOLD)
        d.text((W // 2, H - 60), FOOT, font=font(36, 700), fill=CARD, anchor='mm')
        return img, d, y + 420

    def heading(d, x, y, width, tag, text, colour=WINE):
        d.rounded_rectangle((x, y, x + width, y + 96), radius=48, fill=colour)
        tx = x + 50
        if tag:
            d.ellipse((x + 10, y + 10, x + 86, y + 86), fill=CARD)
            d.text((x + 48, y + 47), tag, font=font(50, 800), fill=colour, anchor='mm'); tx = x + 116
        d.text((tx, y + 48), text, font=font(46, 700), fill=CARD, anchor='lm')
        return y + 96

    def steps(d, x, y, width, items, size, gap, colour=ROSE):
        f, lh = font(size, 500), round(size * 1.3)
        for i, item in enumerate(items, 1):
            d.text((x + size * .7, y), f'{i}.', font=font(size, 800), fill=colour, anchor='ra')
            for line in wrap(d, item, f, width - size * 1.2):
                d.text((x + size * 1.2, y), line, font=f, fill=INK); y += lh
            y += gap
        return y

    pages = []
    # sheet 1: general rules
    def rules(spec, size, gap):
        title, sub, slug, sections = spec
        img, d, y = sheet(title, sub)
        for tag, name, items, *intro in sections:
            y = heading(d, M, y, W - 2 * M, tag, name) + 38
            for line in wrap(d, intro[0], font(size, 600), W - 2 * M - 80) if intro else ():
                d.text((M + 40, y), line, font=font(size, 600), fill=WINE); y += round(size * 1.3)
            y = steps(d, M + 40, y + (gap if intro else 0), W - 2 * M - 80, items, size, gap) + 34
        return slug, img, y
    pages.append(rules(ATURAN, 50, 14))

    # sheet 2: welcoming customers, per division
    img, d, y = sheet('Menyambut Pelanggan', 'Senyum, salam, sapa: setiap pelanggan disambut sejak masuk pintu')
    y = heading(d, M, y, W - 2 * M, '', SAMBUT_SEMUA[0]) + 30
    y = steps(d, M + 40, y, W - 2 * M - 80, SAMBUT_SEMUA[1], 48, 10) + 24
    d.text((W // 2, y + 20), 'S E S U A I   D I V I S I', font=font(40, 700), fill=WINE, anchor='mm'); y += 66
    gap, FS = 50, 41
    for row in range(0, len(DIVISI), 2):
        group = DIVISI[row:row + 2]
        cw = (W - 2 * M - gap * (len(group) - 1)) // len(group)   # an odd last division takes the full width
        probe = ImageDraw.Draw(Image.new('RGB', (10, 10)))
        bottom = max(steps(probe, 0, y + 130, cw - 80, items, FS, 10) for _, _, items in group) + 16
        for col, (name, colour, items) in enumerate(group):
            x = M + col * (cw + gap)
            d.rounded_rectangle((x, y, x + cw, bottom), radius=52, fill=CARD, outline=colour, width=5)
            heading(d, x, y, cw, '', name, colour)
            steps(d, x + 40, y + 130, cw - 80, items, FS, 10, colour)
        y = bottom + 40
    d.rounded_rectangle((M, y, W - M, y + 200), radius=52, fill=WINE)
    d.text((W // 2, y + 58), PAMIT[0], font=font(40, 700), fill=(240, 200, 150), anchor='mm')
    d.text((W // 2, y + 132), PAMIT[1], font=font(60, 600, True), fill=CARD, anchor='mm')
    pages.append(('menyambut-pelanggan', img, y + 200))

    # sheet 3: what to say before starting, per division
    img, d, y = sheet('Kata-kata Sapaan', 'Diucapkan dengan senyum sebelum mulai mengerjakan pelanggan')
    for name, colour, items in SAPAAN:
        cw = W - 2 * M
        bottom = steps(ImageDraw.Draw(Image.new('RGB', (10, 10))), 0, y + 130, cw - 80, items, 48, 18) + 12
        d.rounded_rectangle((M, y, M + cw, bottom), radius=52, fill=CARD, outline=colour, width=5)
        heading(d, M, y, cw, '', name, colour)
        steps(d, M + 40, y + 130, cw - 80, items, 48, 18, colour)
        y = bottom + 44
    pages.append(('kata-sapaan', img, y - 44))

    # sheet 4: responsibilities, prohibitions, sanctions
    pages.append(rules(TANGGUNG, 53, 14))

    for slug, img, end in pages:
        assert end < H - 160, f'{slug} overflows the sheet: {end}'
        out = Path(outdir) / f'ggs-sop-karyawan-{slug}.png'
        img.save(out, dpi=(300, 300), optimize=True); print(out, img.size, 'content ends at', end)
    pages[0][1].save(Path(outdir) / 'ggs-sop-karyawan-a4.pdf', save_all=True, append_images=[p[1] for p in pages[1:]], resolution=300)

if __name__ == '__main__':
    main()
