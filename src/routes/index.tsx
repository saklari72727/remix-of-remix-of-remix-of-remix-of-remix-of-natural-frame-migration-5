import { useEffect, useState } from "react";
import { createFileRoute } from "@tanstack/react-router";
import harga1 from "@/assets/ggs-harga-nataru-beauty-30-1-nail-rata.png";
import harga2 from "@/assets/ggs-harga-nataru-beauty-30-2-hair-rata.png";
import harga3 from "@/assets/ggs-harga-nataru-beauty-30-3-colour-rata.png";
import harga4 from "@/assets/ggs-harga-nataru-beauty-30-4-treatment-rata.png";
import harga5 from "@/assets/ggs-harga-nataru-beauty-30-5-massage-rata.png";
import harga6 from "@/assets/ggs-harga-nataru-beauty-30-6-body-rata.png";
import harga7 from "@/assets/ggs-harga-nataru-beauty-30-7-paket-anak-rata.png";
import hargaCowok1 from "@/assets/ggs-harga-nataru-cowok-30-1-hair-cut-addition-rata.png";
import hargaCowok2 from "@/assets/ggs-harga-nataru-cowok-30-2-styling-paket-rata.png";
import beauty from "@/assets/ggs-feed-81-libur-tengah.png";
import beautyBaru from "@/assets/ggs-beauty-libur-footer-polos.png";
import promo from "@/assets/ggs-promo-nataru-jendela-tajam.png";
import syarat from "@/assets/ggs-promo-weekend-syarat-reservasi-15.png";
import reminder from "@/assets/ggs-reminder-promo-minggu-13-desember.png";
import story from "@/assets/ggs-story-reservasi-nail-menyatu-halus.png";
import kolab from "@/assets/ggs-beauty-cowok-libur-kolaborasi.png";
import cowok from "@/assets/ggs-cowok-libur-latar-foto.png";
import dokumentasi from "@/assets/ggs-beauty-dokumentasi-lembut.png";
import majalah1 from "@/assets/ggs-beauty-majalah-lembut-01-nail.png";
import majalah2 from "@/assets/ggs-beauty-majalah-lembut-02-hair.png";
import majalah3 from "@/assets/ggs-beauty-majalah-lembut-03-pedicure-massage.png";
import majalah4 from "@/assets/ggs-beauty-majalah-lembut-04-suasana-salon.png";
import treatNails from "@/assets/ggs-beauty-treat-your-nails.png";
import cbdCreambath from "@/assets/ggs-beauty-cbd-creambath-lega.png";
import nailArt1 from "@/assets/ggs-beauty-nail-art-press-on-01.png";
import nailArt2 from "@/assets/ggs-beauty-nail-art-polka-02.png";
import nailArt4 from "@/assets/ggs-beauty-nail-art-jam-buka-tajam-04.png";
import hairDuo from "@/assets/ggs-beauty-hair-curly-we-are-open.png";
import perkenalkanKuKuku from "@/assets/ggs-beauty-perkenalkan-ku-kuku.png";
import nailNatal from "@/assets/ggs-beauty-nail-art-natal-we-are-open.png";
import videoMajalah from "@/assets/ggs-beauty-hari-ini-grid.mp4";
import storyPedicure from "@/assets/ggs-beauty-story-pedicure-full.png";
import storyNataru from "@/assets/ggs-beauty-story-nataru-30.png";
import storyTotok from "@/assets/ggs-beauty-story-totok-wajah.png";
import highlightNail from "@/assets/ggs-beauty-highlight-nail-art.png";
import highlightHair from "@/assets/ggs-beauty-highlight-hair.png";
import highlightMeniPedi from "@/assets/ggs-beauty-highlight-menipedi.png";
import highlightSalon from "@/assets/ggs-beauty-highlight-salon.png";
import highlightMassage from "@/assets/ggs-beauty-highlight-massage.png";
import highlightMakeUp from "@/assets/ggs-beauty-highlight-make-up.png";
import highlightGrandOpening from "@/assets/ggs-beauty-highlight-grand-opening.png";
import profilInstagram from "@/assets/ggs-beauty-profil-instagram.png";
import lokerBeauty from "@/assets/ggs-beauty-loker-terapis-papan-ai.png";
import papan1 from "@/assets/ggs-beauty-papan-ruang-terapis-1.png";
import papan2 from "@/assets/ggs-beauty-papan-ruang-terapis-2.png";
import papan3 from "@/assets/ggs-beauty-papan-ruang-terapis-3.png";
import papanNail from "@/assets/ggs-beauty-papan-ruang-nail-art-ilustrasi.png";
import papanMeniPedi from "@/assets/ggs-beauty-papan-ruang-menipedi.png";
import sopAturan from "@/assets/ggs-sop-karyawan-aturan-umum.png";
import sopSambut from "@/assets/ggs-sop-karyawan-menyambut-pelanggan.png";
import sopSapaan from "@/assets/ggs-sop-karyawan-kata-sapaan.png";
import sopTanggung from "@/assets/ggs-sop-karyawan-tanggung-jawab-sanksi.png";
import contactCenter from "@/assets/ggs-contact-center-beauty-barber.png";
import jamBuka from "@/assets/ggs-jam-buka-beauty-barber.png";
import notaNail from "@/assets/ggs-beauty-nota-nail-art-a4.png";
import formulirCustomer from "@/assets/ggs-beauty-formulir-customer-a4.png";
import kalender2027 from "@/assets/ggs-beauty-kalender-2027.png";
import overlayAkhirTahun from "@/assets/ggs-overlay-teks-promo-akhir-tahun.png";
import reelsPijatan from "@/assets/ggs-reels-sampul-pijatan-barber.png";
import { PakemCowok } from "@/components/pakem-cowok";
import { siapkanUnduhan, unduh } from "@/lib/unduh";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "GGS — Poster Promo & Libur" },
      { name: "description", content: "Poster libur GGS Beauty dan GGS Cowok, buka kembali Sabtu, 12 Desember 2026." },
      { property: "og:title", content: "GGS — Poster Promo & Libur" },
      { property: "og:description", content: "Buka kembali Sabtu, 12 Desember 2026." },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
    ],
  }),
  component: Index,
});

type Poster = { label: string; src: string; file: string; alt: string; width?: number; height?: number; video?: { poster: string }; overlay?: boolean };

const PROMO: Poster[] = [
  { label: "Poster Promo Nataru", src: promo, file: "ggs-promo-nataru-diskon-30-HD.png", alt: "GGS Beauty dan GGS Barber, promo Nataru (Natal & Tahun Baru) 14 – 31 Desember 2026: cewek dan cowok bertopi Santa keluar dari jendela berhias Natal di bawah tulisan NATARU berhias dekor Natal dan Tahun Baru, diskon 30% untuk treatment tertentu, wajib reservasi dengan full payment, tidak bisa dadakan" },
  { label: "Reminder Minggu", src: reminder, file: "ggs-reminder-promo-minggu-13-desember-HD.png", alt: "GGS Beauty dan GGS Barber, reminder promo weekend: besok Minggu, 13 Desember 2026, wajib reservasi, reservasi hari ini untuk treatment besok. Sudah reservasi promo berlaku, tanpa reservasi hanya diskon 15% dengan ketentuan dari admin" },
  { label: "Story Reservasi", src: story, file: "ggs-story-reservasi-minggu-13-HD.png", height: 3840, alt: "Story 9:16 GGS Beauty dan GGS Barber: jangan lupa reservasi buat besok ya, Minggu 13 Desember 2026, karena untuk dapatkan promo harus reservasi. Sudah reservasi promo berlaku, tanpa reservasi hanya diskon 15% dengan ketentuan dari admin" },
  { label: "Sampul Reels Pijatan Barber", src: reelsPijatan, file: "ggs-reels-sampul-pijatan-barber-HD.png", height: 3840, alt: "Sampul reels 9:16 GGS Beauty dan GGS Barber: foto penuh barber memijat bahu pelanggan di kursi barber, logo Beauty dan Barber di atas, tulisan Nemu pijatan barber seserius ini di Garut pada pita hitam-emas dan merah muda, pita bawah berisi Instagram dan nomor WhatsApp kedua brand; seluruh isi penting aman dalam potongan feed 3:4" },
  { label: "Syarat Promo", src: syarat, file: "ggs-promo-weekend-syarat-booking-h1-HD.png", alt: "GGS Beauty dan GGS Barber, syarat promo weekend 12 – 13 Desember 2026: wajib booking H-1, sehari sebelum treatment. Sudah booking H-1 promo berlaku, datang tanpa reservasi hanya diskon 15% dengan ketentuan dari admin" },
];

const HARGA_BEAUTY: Poster[] = [
  { label: "Nail", src: harga1, file: "ggs-beauty-harga-promo-1-nail-HD.png", alt: "GGS Beauty harga promo Nataru 14 – 31 Desember 2026, Nail: harga normal dicoret dan harga diskon 30%, kuku asli polos dan kuku asli kaki 35.000, motif dan aksesoris tidak diskon" },
  { label: "Hair", src: harga2, file: "ggs-beauty-harga-promo-2-hair-HD.png", alt: "GGS Beauty harga promo Nataru 14 – 31 Desember 2026, Hair: Haircuts & Styling harga normal, tidak termasuk promo" },
  { label: "Colour", src: harga3, file: "ggs-beauty-harga-promo-3-colour-HD.png", alt: "GGS Beauty harga promo Nataru 14 – 31 Desember 2026, Colour: harga normal dicoret dan harga diskon 30%" },
  { label: "Treatment", src: harga4, file: "ggs-beauty-harga-promo-4-treatment-HD.png", alt: "GGS Beauty harga promo Nataru 14 – 31 Desember 2026, Treatment: harga normal dicoret dan harga diskon 30%" },
  { label: "Massage", src: harga5, file: "ggs-beauty-harga-promo-5-massage-HD.png", alt: "GGS Beauty harga promo Nataru 14 – 31 Desember 2026, Massage: harga normal dicoret dan harga diskon 30%" },
  { label: "Body", src: harga6, file: "ggs-beauty-harga-promo-6-body-HD.png", alt: "GGS Beauty harga promo Nataru 14 – 31 Desember 2026, Body: harga normal dicoret dan harga diskon 30%" },
  { label: "Paket & Anak", src: harga7, file: "ggs-beauty-harga-promo-7-paket-anak-HD.png", alt: "GGS Beauty harga promo Nataru 14 – 31 Desember 2026, Paket & Anak: Bundling Package harga normal (tidak termasuk promo), treatment anak diskon 30% kecuali potong rambut" },
];

const HARGA_COWOK: Poster[] = [
  { label: "Hair Cut & Addition", src: hargaCowok1, file: "ggs-cowok-harga-promo-1-hair-cut-addition-HD.png", alt: "GGS Barber harga promo Nataru 14 – 31 Desember 2026, Hair Cut dan Addition harga normal, tidak termasuk promo" },
  { label: "Styling & Paket", src: hargaCowok2, file: "ggs-cowok-harga-promo-2-styling-paket-HD.png", alt: "GGS Barber harga promo Nataru 14 – 31 Desember 2026, Hair Styling diskon 30% dengan harga normal dicoret, Paket Ekonomis harga normal, tidak termasuk promo" },
];

const LIBUR: Poster[] = [
  { label: "Cewek: Bingkai Kepang", src: beauty, file: "ggs-beauty-libur-hari-ini-HD.png", alt: "GGS Beauty: Hari Ini Libur dalam bingkai kepang pink, besok buka kembali Sabtu, 12 Desember 2026" },
  { label: "Cewek: Identitas Baru", src: beautyBaru, file: "ggs-beauty-libur-identitas-HD.png", alt: "GGS Beauty Salon & Spa: Hari Ini Libur dengan header dan footer pink, besok buka kembali Sabtu, 12 Desember 2026" },
  { label: "Bersama", src: kolab, file: "ggs-beauty-cowok-libur-kolaborasi-HD.png", alt: "Poster kolaborasi GGS Beauty dan GGS Barber: Hari Ini Libur, besok buka kembali Sabtu, 12 Desember 2026" },
  { label: "Cowok", src: cowok, file: "ggs-cowok-libur-hari-ini-HD.png", alt: "GGS Barber Hairstudio: Hari Ini Libur, besok buka kembali Sabtu, 12 Desember 2026" },
];

const CEWEK_TERBARU: Poster[] = [
  { label: "Loker Terapis Cewek", src: lokerBeauty, file: "ggs-beauty-loker-terapis-papan-ai.png", width: 1536, height: 2048, alt: "Poster AI loker GGS Beauty: terapis berblazer pink memegang papan Lowongan Kerja Terapis Cewek di pintu salon pink, sudut pandang rendah seperti contoh. Berpengalaman di salon dan spa, jujur, disiplin dan bertanggung jawab, ramah dan komunikatif, menjaga kebersihan diri dan area kerja, mampu bekerja sama dalam tim. Kirim CV via WhatsApp 0823-4277-7723." },
  { label: "Story Pedicure", src: storyPedicure, file: "ggs-beauty-story-pedicure-full-HD.png", height: 3840, alt: "Story 9:16 GGS Beauty: foto penuh karyawan bermasker hijau tosca dan blazer pink melakukan pedicure dengan alat bor kuku elektrik pada kaki pelanggan, tanpa bayangan atau gradasi di atas, dengan logo Beauty dan kontak asli; seluruh isi penting aman dalam crop kisi 3:4 untuk sampul feed" },
  { label: "Story Nataru 30%", src: storyNataru, file: "ggs-beauty-story-nataru-30-HD.png", height: 3840, alt: "Story 9:16 GGS Beauty: foto penuh karyawan bertopi Santa menghias ranting bunga sakura dengan lonceng emas, bola Natal dan boneka salju, tulisan Diskon 30% Nataru, dengan logo Beauty dan pita bawah berisi Instagram dan nomor WhatsApp" },
  { label: "Story Totok Wajah", src: storyTotok, file: "ggs-beauty-story-totok-wajah-HD.png", height: 3840, alt: "Story 9:16 GGS Beauty: foto penuh terapis memijat wajah pelanggan yang berbaring dengan krim di dahi dan dagu, tulisan totok wajah di tengah, dengan logo Beauty dan pita bawah berisi Instagram dan nomor WhatsApp" },
  { label: "Highlight Nail Art", src: highlightNail, file: "ggs-beauty-highlight-nail-art-HD.png", width: 2160, height: 2160, alt: "Sampul highlight Instagram Nail Art GGS Beauty ukuran 1:1: botol kutek pink 3D lucu berwajah senyum dengan pita pink di tutupnya dan dua hati kecil, berdiri di jendela bulat pink muda yang lebar, berpinggiran gerigi bulat 3D seperti kertas terobek warna pink pita bawah Beauty; tutup botol menonjol melewati pinggiran sehingga tampak keluar dari lingkaran" },
  { label: "Highlight Hair", src: highlightHair, file: "ggs-beauty-highlight-hair-HD.png", width: 2160, height: 2160, alt: "Sampul highlight Instagram Hair GGS Beauty ukuran 1:1: pengering rambut pink 3D lucu berwajah senyum dengan pita pink di atasnya dan dua hati kecil, di jendela bulat pink muda yang lebar berpinggiran gerigi bulat 3D seperti kertas terobek warna pink pita bawah Beauty; pita dan hati menonjol melewati pinggiran sehingga tampak keluar dari lingkaran" },
  { label: "Highlight MeniPedi", src: highlightMeniPedi, file: "ggs-beauty-highlight-menipedi-HD.png", width: 2160, height: 2160, alt: "Sampul highlight Instagram MeniPedi GGS Beauty ukuran 1:1: baskom rendam pink 3D lucu berwajah senyum dengan pita pink, penuh busa putih, dengan satu kaki dan satu tangan berkuku pink serta dua hati kecil, di jendela bulat pink muda yang lebar berpinggiran gerigi bulat 3D seperti kertas terobek warna pink pita bawah Beauty; jari kaki, jari tangan dan hati menonjol melewati pinggiran sehingga tampak keluar dari lingkaran" },
  { label: "Highlight Salon", src: highlightSalon, file: "ggs-beauty-highlight-salon-HD.png", width: 2160, height: 2160, alt: "Sampul highlight Instagram Salon GGS Beauty ukuran 1:1: rumah salon pink 3D lucu berwajah senyum dengan atap pink, tenda bergaris pink putih, pintu kaca dan jendela bulat, pita pink di atas atap dan dua hati kecil, di jendela bulat pink muda yang lebar berpinggiran gerigi bulat 3D seperti kertas terobek warna pink pita bawah Beauty; pita, atap dan hati menonjol melewati pinggiran sehingga tampak keluar dari lingkaran" },
  { label: "Highlight Massage", src: highlightMassage, file: "ggs-beauty-highlight-massage-HD.png", width: 2160, height: 2160, alt: "Sampul highlight Instagram Massage GGS Beauty ukuran 1:1: botol minyak pijat pink 3D lucu berwajah senyum dengan pompa putih dan pita pink, tumpukan tiga batu spa abu-abu, handuk putih tergulung dengan bunga kamboja pink dan dua hati kecil, di jendela bulat pink muda yang lebar berpinggiran gerigi bulat 3D seperti kertas terobek warna pink pita bawah Beauty; pompa botol menonjol melewati pinggiran sehingga tampak keluar dari lingkaran" },
  { label: "Highlight Make Up", src: highlightMakeUp, file: "ggs-beauty-highlight-make-up-HD.png", width: 2160, height: 2160, alt: "Sampul highlight Instagram Make Up GGS Beauty ukuran 1:1: lipstik pink 3D lucu berwajah senyum dengan pita pink, kuas make up berbulu pink dan bedak padat bercermin yang juga berwajah senyum, serta dua hati kecil, di jendela bulat pink muda yang lebar berpinggiran gerigi bulat 3D seperti kertas terobek warna pink pita bawah Beauty; ujung lipstik dan kuas menonjol melewati pinggiran sehingga tampak keluar dari lingkaran" },
  { label: "Highlight Grand Opening", src: highlightGrandOpening, file: "ggs-beauty-highlight-grand-opening-HD.png", width: 2160, height: 2160, alt: "Sampul highlight Instagram Grand Opening GGS Beauty ukuran 1:1: terompet pesta kerucut bergaris pink putih 3D lucu berwajah senyum dengan pita pink, memancarkan pita gulung dan konfeti bulat pink putih, dengan dua balon pink dan dua hati kecil, di jendela bulat pink muda yang lebar berpinggiran gerigi bulat 3D seperti kertas terobek warna pink pita bawah Beauty; pita gulung dan konfeti menonjol melewati pinggiran sehingga tampak keluar dari lingkaran" },
  { label: "Profil Instagram", src: profilInstagram, file: "ggs-beauty-profil-instagram-HD.png", width: 2160, height: 2160, alt: "Foto profil Instagram GGS Beauty ukuran 1:1: logo bulat GGS Beauty Salon & Spa berbingkai emas dan pink di tengah jendela bulat pink muda berpinggiran gerigi bulat 3D seperti kertas terobek warna pink pita bawah Beauty, sama dengan sampul highlight" },
  { label: "CBD Creambath", src: cbdCreambath, file: "ggs-beauty-cbd-hair-mask-creambath-HD.png", alt: "GGS Beauty CBD Hair Mask & Creambath: rambut sehat, lembut dan berkilau; tangan memegang CBD Keratin Pro Daily Hair Mask di atas rambut cokelat panjang, manfaat menutrisi, melembutkan, melindungi dan mengurangi rambut rusak, Creambath start 80.000, logo bulat dan tulisan Beauty, pita footer asli tanpa kepang" },
  { label: "Hair Curly We Are Open", src: hairDuo, file: "ggs-beauty-hair-curly-we-are-open-HD.png", alt: "GGS Beauty Hair: tulisan We are open, setiap hari 09.00 – 21.00, di atas dua foto berdampingan, rambut panjang cokelat ber-highlight karamel dan rambut panjang hitam berkilau dengan ujung curly, logo bulat dan tulisan Beauty, pita footer asli berisi Instagram dan nomor WhatsApp" },
  { label: "Perkenalkan Ku Kuku", src: perkenalkanKuKuku, file: "ggs-beauty-perkenalkan-ku-kuku-HD.png", alt: "GGS Beauty: tulisan Perkenalkan di atas logo Ku Kuku berbentuk kuku mengilap warna ungu, merah muda dan oranye, pill Nail Art by GGS Beauty, logo bulat dan tulisan Beauty, pita footer asli berisi Instagram dan nomor WhatsApp" },
  { label: "Treat Your Nails", src: treatNails, file: "ggs-beauty-treat-your-nails-HD.png", alt: "GGS Beauty Treat Your Nails: cari nail art yang pas untuk kamu, percayakan pada ahlinya; foto penuh kuku pink mengilap, label Hasil Tahan Lama, Trendy Design dan Suasana Relaks, promo mulai 35.000, logo bulat dan tulisan Beauty, pita footer asli tanpa kepang" },
  { label: "Nail Art 1", src: nailArt1, file: "ggs-beauty-nail-art-01-HD.png", alt: "GGS Beauty Nail Art slide 1: dua tangan berkuku merah marun berkilau memegang kartu Press on Nails GGS Beauty berisi sepuluh kuku tempel campuran lima model maroon polkadot dan nude dengan permata kecil dan garis perak, foto penuh sampai tepi dengan logo dan footer GGS Beauty" },
  { label: "Nail Art 2", src: nailArt2, file: "ggs-beauty-nail-art-02-HD.png", alt: "GGS Beauty Nail Art slide 2: dua tangan dengan kuku pink lembut bermotif polka dot putih pada kuku telunjuk dan manis, memegang nampan resin GGS Studio Beauty berserpihan emas di atas alas manik pink, foto penuh sampai tepi, logo bulat dan tulisan Beauty, pita footer asli" },
  { label: "Nail Art 4", src: nailArt4, file: "ggs-beauty-nail-art-04-HD.png", alt: "GGS Beauty Nail Art slide 4: dua tangan dengan kuku pink metalik berkilau di atas nampan Beauty, foto penuh sampai tepi, tulisan We are open 09.00–21.00 di ruang kosong sebelah kiri tangan, logo bulat HD dan tulisan Beauty dengan garis tepi putih, pita footer asli" },
  { label: "We Are Open Natal", src: nailNatal, file: "ggs-beauty-we-are-open-natal-HD.png", alt: "GGS Beauty We are open versi Natal: dua tangan dengan kuku nude pink berujung French merah bermotif Natal (rusa, pohon Natal, candy cane, bola Natal, pita emas) di atas nampan GGS Studio Beauty berserpihan emas, foto penuh sampai tepi, rangkaian cemara dengan bola Natal merah dan emas di tepi atas, tulisan We are open 09.00–21.00 dengan kepingan salju di sebelah kiri tangan, logo bulat dan tulisan Beauty, pita footer asli" },
  { label: "Video Grid", src: videoMajalah, file: "ggs-beauty-hari-ini-grid.mp4", alt: "Video Hari Ini di GGS Beauty gaya grid: halaman Nail, Hair, Pedicure & Massage dan Suasana Salon berisi beberapa foto, bergeser seperti carousel dan berulang, dengan header dan footer GGS Beauty", video: { poster: dokumentasi } },
  { label: "Majalah 1: Nail", src: majalah1, file: "ggs-beauty-majalah-1-nail-HD.png", alt: "GGS Beauty gaya majalah, halaman 01 Nail: tiga foto dokumentasi layanan nail di salon, dengan header dan footer GGS Beauty" },
  { label: "Majalah 2: Hair", src: majalah2, file: "ggs-beauty-majalah-2-hair-HD.png", alt: "GGS Beauty gaya majalah, halaman 02 Hair: foto dokumentasi hair treatment dan hair styling, dengan header dan footer GGS Beauty" },
  { label: "Majalah 3: Pedicure & Massage", src: majalah3, file: "ggs-beauty-majalah-3-pedicure-massage-HD.png", alt: "GGS Beauty gaya majalah, halaman 03 Pedicure & Massage: foto dokumentasi pedicure dan massage, dengan header dan footer GGS Beauty" },
  { label: "Majalah 4: Suasana Salon", src: majalah4, file: "ggs-beauty-majalah-4-suasana-salon-HD.png", alt: "GGS Beauty gaya majalah, halaman 04 Suasana Salon: foto ruang tunggu dan meja nail, dengan header dan footer GGS Beauty" },
  { label: "Dokumentasi Hari Ini", src: dokumentasi, file: "ggs-beauty-dokumentasi-hari-ini-HD.png", alt: "Hari Ini di GGS Beauty, Sabtu, 12 Desember 2026: header dan footer GGS Beauty dengan enam foto dokumentasi salon tanpa bingkai, nail, hair treatment, hair styling, pedicure, massage, dan ruang tunggu" },
];

const CONTACT: Poster[] = [
  { label: "Jam Buka", src: jamBuka, file: "ggs-jam-buka-beauty-barber-HD.png", alt: "We Are Open, jam buka GGS Beauty dan GGS Barber: foto ruang salon GGS Beauty, setiap hari 09.00 – 21.00, dan foto ruang GGS Barber, Minggu 08.00 – 22.00, dengan header dan footer gabungan" },
  { label: "Contact Center", src: contactCenter, file: "ggs-contact-center-beauty-barber-HD.png", alt: "Contact Center GGS Beauty dan GGS Barber: kode QR WhatsApp, GGS Beauty WA 0823-4277-7723 Instagram @ggsbeauty.hair.co, GGS Barber WA 0813-3335-9200 Instagram @hairstudio.ggs.grt" },
];

const PAPAN: Poster[] = [
  { label: "Ruang Terapis 1", src: papan1, file: "ggs-beauty-papan-ruang-terapis-1-HD.png", width: 3543, height: 1417, alt: "Papan pintu GGS Beauty Salon & Spa: Ruang Terapis 1, ukuran cetak 30 × 12 cm, logo Beauty di kiri dan nomor ruangan dalam lingkaran di kanan" },
  { label: "Ruang Terapis 2", src: papan2, file: "ggs-beauty-papan-ruang-terapis-2-HD.png", width: 3543, height: 1417, alt: "Papan pintu GGS Beauty Salon & Spa: Ruang Terapis 2, ukuran cetak 30 × 12 cm, logo Beauty di kiri dan nomor ruangan dalam lingkaran di kanan" },
  { label: "Ruang Terapis 3", src: papan3, file: "ggs-beauty-papan-ruang-terapis-3-HD.png", width: 3543, height: 1417, alt: "Papan pintu GGS Beauty Salon & Spa: Ruang Terapis 3, ukuran cetak 30 × 12 cm, logo Beauty di kiri dan nomor ruangan dalam lingkaran di kanan" },
  { label: "Ruang Nail Art", src: papanNail, file: "ggs-beauty-papan-ruang-nail-art-HD.png", width: 3543, height: 1417, alt: "Papan pintu GGS Beauty Salon & Spa: Ruang Nail Art, ukuran cetak 30 × 12 cm, logo Beauty di kiri dan ilustrasi tangan berkuku merah muda di kanan" },
  { label: "Ruang MeniPedi", src: papanMeniPedi, file: "ggs-beauty-papan-ruang-menipedi-HD.png", width: 3543, height: 1417, alt: "Papan pintu GGS Beauty Salon & Spa: Ruang MeniPedi, ukuran cetak 30 × 12 cm, logo Beauty di kiri dan ilustrasi tangan berkuku merah di kanan" },
];

const SOP: Poster[] = [
  { label: "Aturan Umum Karyawan", src: sopAturan, file: "ggs-sop-karyawan-aturan-umum-A4.png", width: 2480, height: 3508, alt: "SOP karyawan GGS Beauty dan GGS Barber ukuran A4: aturan umum salon, ruang terapis wajib steril (dilarang tidur dan menunggu di ruang terapis), tempat menunggu di ruang tengah atau di depan, dan kebersihan" },
  { label: "Menyambut Pelanggan", src: sopSambut, file: "ggs-sop-karyawan-menyambut-pelanggan-A4.png", width: 2480, height: 3508, alt: "SOP menyambut pelanggan GGS Beauty dan GGS Barber ukuran A4: langkah untuk semua karyawan, lalu per divisi Resepsionis/Kasir, Capster, Terapis, Hairstylist dan Nail Artist, serta salam saat pelanggan pulang" },
  { label: "Kata-kata Sapaan", src: sopSapaan, file: "ggs-sop-karyawan-kata-sapaan-A4.png", width: 2480, height: 3508, alt: "SOP kata-kata sapaan GGS ukuran A4: terapis sebelum memulai terapi; nail artist menanyakan model, cat, dan memastikan harga promo atau tidak sebelum pasang kuku; hairstylist menanyakan model dan memastikan sudah sesuai; colouring menanyakan warna dan contoh, tes di ujung rambut dulu, baru dicat keseluruhan bila sudah sesuai" },
  { label: "Tanggung Jawab & Sanksi", src: sopTanggung, file: "ggs-sop-karyawan-tanggung-jawab-sanksi-A4.png", width: 2480, height: 3508, alt: "SOP karyawan GGS Beauty dan GGS Barber ukuran A4: tanggung jawab pekerjaan (tugas sesuai posisi, tidak memilih-milih pekerjaan, membantu rekan kerja, peralatan dan area kerja bersih, tidak membiarkan pelanggan menunggu tanpa kepastian, karyawan shift yang hari itu belum melayani tamu wajib melayani tamu yang datang setengah jam sebelum jam pulang dan dihitung lembur), larangan selama jam kerja (main HP saat melayani, tidur atau bermalas-malasan, bergosip atau bertengkar), serta sanksi bertahap: teguran lisan, teguran tertulis, denda berupa nominal uang sesuai kesalahan bila teguran masih diabaikan, surat peringatan, evaluasi dan pembinaan, tindakan lanjutan" },
];

const NOTA: Poster[] = [
  { label: "Formulir Customer", src: formulirCustomer, file: "ggs-beauty-formulir-customer-A4.png", width: 3508, height: 2480, alt: "Formulir customer GGS Beauty Salon & Spa untuk admin, lembar A4 mendatar untuk banyak customer: hari dan tanggal, admin, lembar ke, lalu tabel kosong 14 baris, satu baris per customer, dengan kolom nama customer, nomor HP, layanan, ditangani, harga, diskon persen dan total yang diisi tangan, kotak centang cara bayar tunai, QRIS, transfer atau debit, serta kotak jumlah tunai, QRIS, transfer, debit dan total hari ini di bawah tabel" },
  { label: "Nota Nail Art", src: notaNail, file: "ggs-beauty-nota-nail-art-A4.png", width: 3508, height: 2480, alt: "Nota nail art GGS Beauty untuk kasir, lembar A4 mendatar berisi dua nota yang dipotong di tengah: No. Nota, tanggal, pelanggan, nail artist, daftar layanan nail dengan kotak centang, kolom harga, diskon persen, jumlah dan total dikosongkan untuk diisi tangan, promo ya atau tidak, total bayar, serta tanda tangan nail artist dan kasir" },
];

const KALENDER: Poster[] = [
  { label: "Kalender 2027", src: kalender2027, file: "ggs-kalender-2027-31x47cm.png", width: 3661, height: 5551, alt: "Kalender dinding GGS Beauty dan GGS Barber tahun 2027, ukuran cetak 31 × 47 cm: logo Beauty dan Barber di atas latar polos, tagline Grooming is Better, ilustrasi tim GGS bersama owner saat family gathering di kebun teh di samping daftar layanan Beauty dan layanan Barber, dua belas bulan berukuran kecil empat per baris berselang warna merah muda Beauty dan hitam-emas Barber dengan hari Minggu dan hari libur nasional berwarna merah muda, daftar hari libur nasional, footer gabungan berisi @ggsbeauty.hair.co WA 0823-4277-7723 dan @hairstudio.ggs.grt WA 0813-3335-9200 serta alamat Jalan Cimanuk – Garut" },
];

const OVERLAY: Poster[] = [
  { label: "Promo Akhir Tahun", src: overlayAkhirTahun, file: "ggs-overlay-teks-promo-akhir-tahun.png", width: 1431, height: 612, overlay: true, alt: "Teks overlay video berlatar transparan untuk ditempel di pinggir kiri frame: tiga pita rata kiri, hitam bertulisan emas Masa akhir tahun caludi, merah muda bertulisan putih harus gaya bareng GGS, hitam bertulisan emas Promo 30%" },
];

const GROUPS = [
  { label: "Promo Bersama", posters: PROMO },
  { label: "Harga Beauty", posters: HARGA_BEAUTY },
  { label: "Harga Cowok", posters: HARGA_COWOK },
  { label: "Hari Ini Libur", posters: LIBUR },
  { label: "Pakem Cowok", posters: [] },
  { label: "Cewek Terbaru", posters: CEWEK_TERBARU },
  { label: "Contact Center", posters: CONTACT },
  { label: "Papan Ruangan", posters: PAPAN },
  { label: "SOP Karyawan", posters: SOP },
  { label: "Nota Kasir", posters: NOTA },
  { label: "Kalender", posters: KALENDER },
  { label: "Overlay Video", posters: OVERLAY },
];

const selectClass =
  "w-full appearance-none rounded-xl border border-rose/25 bg-paper bg-[url('data:image/svg+xml;charset=utf-8,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 12 8%22%3E%3Cpath d=%22M1 1l5 5 5-5%22 fill=%22none%22 stroke=%22%23b4536b%22 stroke-width=%221.6%22 stroke-linecap=%22round%22/%3E%3C/svg%3E')] bg-[length:12px] bg-[right_14px_center] bg-no-repeat py-2.5 pl-4 pr-10 text-sm font-semibold text-ink shadow-sm outline-none transition focus:border-rose";

function Index() {
  const [group, setGroup] = useState(0);
  const [slide, setSlide] = useState(0);
  const posters = GROUPS[group]?.posters ?? PROMO;
  const p = posters[slide] ?? posters[0];
  const isPakem = group === 4;
  const groupVideo = posters.find((x) => x.video);
  const imageSrc = p && !isPakem ? p.src : null;
  useEffect(() => {
    // Phones save through the share sheet, which needs the file ready before the tap.
    if (imageSrc && window.matchMedia("(pointer: coarse)").matches) siapkanUnduhan(imageSrc).catch(() => {});
  }, [imageSrc]);
  if (!p && !isPakem) return null;
  return (
    <main className="flex min-h-screen flex-col items-center gap-4 bg-background p-4 py-6">
      <div className="flex w-full max-w-[540px] flex-col gap-2 sm:flex-row">
        <label className="flex-1">
          <span className="mb-1 block text-[11px] font-semibold uppercase tracking-wide text-ink/50">Jenis poster</span>
          <select
            aria-label="Jenis poster"
            value={group}
            onChange={(e) => { setGroup(Number(e.target.value)); setSlide(0); }}
            className={selectClass}
          >
            {GROUPS.map((g, i) => (
              <option key={g.label} value={i}>{g.label}</option>
            ))}
          </select>
        </label>
        {!isPakem && <label className="flex-1">
          <span className="mb-1 block text-[11px] font-semibold uppercase tracking-wide text-ink/50">Slide</span>
          <select
            aria-label="Slide"
            value={slide}
            onChange={(e) => setSlide(Number(e.target.value))}
            className={selectClass}
          >
            {posters.map((x, i) => (
              <option key={x.label} value={i}>{x.label}</option>
            ))}
          </select>
        </label>}
      </div>
      {isPakem ? <PakemCowok /> : p && <section className="flex w-full max-w-[540px] flex-col items-center gap-4">
        {p.video ? (
          <video key={p.src} src={p.src} poster={p.video.poster} aria-label={p.alt} controls loop playsInline preload="metadata" className="aspect-[3/4] w-full bg-paper shadow-poster" />
        ) : (
          <img key={p.src} src={p.src} alt={p.alt} width={p.width ?? 2160} height={p.height ?? 2880} fetchPriority="high" className={p.overlay ? "h-auto w-full rounded-xl bg-[repeating-conic-gradient(#d4d4d8_0_25%,#f4f4f5_0_50%)] bg-[length:24px_24px] p-4" : "h-auto w-full shadow-poster"} />
        )}
        <button
          type="button"
          onClick={() => unduh(p.src, p.file)}
          className="rounded-full bg-rose px-7 py-3 font-semibold text-paper shadow-poster transition hover:opacity-90"
        >
          {p.video ? `Download ${p.label} (MP4${p.label.includes("Nataru") ? ", 2160 × 2880 HD" : ""})` : `Download PNG ${p.label} (${p.width ?? 2160} × ${p.height ?? 2880}, HD)`}
        </button>
        <p className="hidden text-center text-xs text-ink/60 [@media(pointer:coarse)]:block">
          Di HP: tekan tombol, lalu pilih <b>{p.video ? "Simpan Video" : "Simpan Gambar"}</b> supaya masuk Galeri.
        </p>
        {groupVideo && !p.video && (
          <button
            type="button"
            onClick={() => unduh(groupVideo.src, groupVideo.file)}
            className="rounded-full border border-rose/40 bg-paper px-7 py-3 font-semibold text-rose shadow-sm transition hover:bg-rose/5"
          >
            Download {groupVideo.label} (MP4)
          </button>
        )}
      </section>}
    </main>
  );
}
