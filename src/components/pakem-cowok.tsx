import { useEffect, useRef, useState } from "react";
import cowok from "@/assets/ggs-cowok-libur-latar-foto.png";
import sample from "@/assets/ggs-cowok-contoh-low-fade.png";
import sampleCapster from "@/assets/ggs-cowok-contoh-capster.png";
import { canExportPoster, coverRect, loadPosterImage, POSTER_SIZE, savePoster } from "@/lib/pakem-cowok";

const fieldClass = "mt-1 w-full rounded-xl border border-ink/20 bg-paper px-3 py-2.5 text-sm text-ink focus:outline-rose";

export function PakemCowok() {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const [photo, setPhoto] = useState(sample);
  const [portrait, setPortrait] = useState(sampleCapster);
  const [cut, setCut] = useState("Low Fade");
  const [capster, setCapster] = useState("Budi");
  const [position, setPosition] = useState(0);
  const [blob, setBlob] = useState<Blob | null>(null);
  const [error, setError] = useState("");
  const [ready, setReady] = useState(false);
  const [fileError, setFileError] = useState("");

  useEffect(() => () => { if (photo) URL.revokeObjectURL(photo); }, [photo]);
  useEffect(() => () => { if (portrait) URL.revokeObjectURL(portrait); }, [portrait]);

  useEffect(() => {
    let cancelled = false;
    setReady(false);
    setBlob(null);
    setError("");
    async function render() {
      const [frame, main, person] = await Promise.all([
        loadPosterImage(cowok),
        photo ? loadPosterImage(photo) : null,
        portrait ? loadPosterImage(portrait) : null,
        document.fonts.ready,
      ]);
      if (cancelled) return;
      // Render off-screen, then atomically replace the preview and downloadable PNG.
      const canvas = document.createElement("canvas");
      canvas.width = POSTER_SIZE.width;
      canvas.height = POSTER_SIZE.height;
      const ctx = canvas.getContext("2d");
      if (!ctx) throw new Error("Pratinjau tidak tersedia di browser ini.");
      ctx.fillStyle = "#161716";
      ctx.fillRect(0, 0, 2160, 2880);
      ctx.drawImage(frame, 0, 0, 2160, 575, 0, 0, 2160, 575);
      ctx.fillStyle = "#a07928";
      ctx.fillRect(120, 575, 1920, 5);
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      const text = (value: string, y: number, size: number, color: string, maxWidth = 1900) => {
        let fontSize = size;
        do { ctx.font = `600 ${fontSize}px Inter, sans-serif`; fontSize -= 2; } while (ctx.measureText(value).width > maxWidth && fontSize > 18);
        ctx.fillStyle = color;
        ctx.fillText(value, 1080, y);
      };
      text("H A S I L   P O T O N G A N", 665, 48, "#e4bd61");
      text(cut.trim() || "NAMA POTONGAN", 775, 118, "#f0f0ec");
      ctx.save();
      ctx.beginPath();
      ctx.rect(0, 875, 2160, 1695);
      ctx.clip();
      if (main) {
        const rect = coverRect(main.naturalWidth, main.naturalHeight, 2160, 1695, position);
        ctx.save(); ctx.filter = "blur(50px) brightness(0.45)";
        ctx.drawImage(main, rect.x, 875 + rect.y, rect.width, rect.height);
        ctx.restore();
        // Keep the whole haircut visible, even for tall phone photographs.
        const scale = Math.min(2160 / main.naturalWidth, 1695 / main.naturalHeight);
        const width = main.naturalWidth * scale;
        const height = main.naturalHeight * scale;
        ctx.drawImage(main, (2160 - width) / 2, 875 + (1695 - height) * position / 100, width, height);
      } else {
        ctx.fillStyle = "#252724";
        ctx.fillRect(0, 875, 2160, 1695);
        ctx.strokeStyle = "#a07928";
        ctx.lineWidth = 4;
        ctx.setLineDash([22, 20]);
        ctx.strokeRect(120, 995, 1920, 1040);
        ctx.setLineDash([]);
        text("Unggah foto hasil potongan", 1450, 66, "#f0f0ec");
        text("Foto asli kamu akan tampil di sini", 1550, 42, "#b8b9b2");
      }
      const shade = ctx.createLinearGradient(0, 1920, 0, 2580);
      shade.addColorStop(0, "#16171600"); shade.addColorStop(1, "#161716");
      ctx.fillStyle = shade; ctx.fillRect(0, 1920, 2160, 660);
      ctx.restore();
      ctx.fillStyle = "#161716";
      ctx.strokeStyle = "#e4bd61";
      ctx.lineWidth = 4;
      ctx.beginPath(); ctx.roundRect(180, 2180, 1800, 320, 45); ctx.fill(); ctx.stroke();
      let nameX = 1080;
      if (person) {
        ctx.save(); ctx.beginPath(); ctx.arc(360, 2340, 112, 0, Math.PI * 2); ctx.clip();
        const rect = coverRect(person.naturalWidth, person.naturalHeight, 224, 224);
        ctx.drawImage(person, 248 + rect.x, 2228 + rect.y, rect.width, rect.height); ctx.restore();
        nameX = 1190;
      }
      ctx.save(); ctx.translate(nameX - 1080, 0);
      text("D I P O T O N G   O L E H", 2270, 36, "#e4bd61", person ? 1370 : 1640);
      text(capster.trim() || "Nama capster", 2380, 82, "#f0f0ec", person ? 1370 : 1640);
      ctx.restore();
      // Retain the original gold ribbon, lettering, Instagram and WhatsApp.
      ctx.save(); ctx.beginPath();
      ctx.moveTo(122, 2880); ctx.lineTo(206, 2690); ctx.quadraticCurveTo(230, 2580, 330, 2580);
      ctx.lineTo(1830, 2580); ctx.quadraticCurveTo(1930, 2580, 1954, 2690);
      ctx.lineTo(2038, 2880); ctx.closePath(); ctx.clip();
      ctx.drawImage(frame, 0, 2560, 2160, 320, 0, 2560, 2160, 320); ctx.restore();
      const result = await new Promise<Blob>((resolve, reject) => canvas.toBlob((png) => png ? resolve(png) : reject(new Error("PNG gagal dibuat. Coba lagi.")), "image/png"));
      if (cancelled) return;
      canvasRef.current?.getContext("2d")?.drawImage(canvas, 0, 0);
      setBlob(result); setReady(true);
    }
    render().catch((e: unknown) => { if (!cancelled) setError(e instanceof Error ? e.message : "Poster gagal dibuat. Coba lagi."); });
    return () => { cancelled = true; };
  }, [photo, portrait, cut, capster, position]);

  function upload(file: File | undefined, setter: (src: string) => void) {
    if (!file) return;
    if (!["image/jpeg", "image/png", "image/webp"].includes(file.type)) {
      setFileError("Pilih foto JPG, PNG, atau WebP. Foto HEIC perlu diubah ke JPG terlebih dahulu."); return;
    }
    setFileError(""); setter(URL.createObjectURL(file));
  }

  const complete = canExportPoster(photo, cut, capster);
  return (
    <section className="flex w-full max-w-[540px] flex-col gap-4">
      <div className="rounded-2xl border border-ink/15 bg-paper p-4 shadow-sm">
        <h1 className="text-lg font-semibold text-ink">Pakem hasil potongan Cowok</h1>
        <p className="mt-1 text-xs leading-relaxed text-ink/65">Bingkai GGS Barber tetap. Isi foto, nama potongan, dan capster untuk membuat poster sendiri. Foto hanya diproses di perangkat ini.</p>
        <p className="mt-2 text-xs text-rose">Foto awal dibuat dengan AI. Low Fade dan Budi adalah contoh; ganti dengan hasil potongan dan capster asli.</p>
        <div className="mt-4 grid gap-3 sm:grid-cols-2">
          <label className="text-sm font-semibold text-ink">Foto hasil potongan
            <input type="file" accept="image/jpeg,image/png,image/webp" className={fieldClass} onChange={(e) => upload(e.target.files?.[0], setPhoto)} />
          </label>
          <label className="text-sm font-semibold text-ink">Foto capster (opsional)
            <input type="file" accept="image/jpeg,image/png,image/webp" className={fieldClass} onChange={(e) => upload(e.target.files?.[0], setPortrait)} />
          </label>
          <label className="text-sm font-semibold text-ink">Nama potongan
            <input value={cut} onChange={(e) => setCut(e.target.value)} maxLength={60} placeholder="Contoh: Low Fade" className={fieldClass} />
          </label>
          <label className="text-sm font-semibold text-ink">Nama capster
            <input value={capster} onChange={(e) => setCapster(e.target.value)} maxLength={60} placeholder="Nama yang memotong" className={fieldClass} />
          </label>
        </div>
        {photo && <label className="mt-3 block text-sm text-ink">Posisi foto (atas–bawah)
          <input type="range" min="0" max="100" value={position} onChange={(e) => setPosition(Number(e.target.value))} className="mt-2 w-full accent-rose" />
        </label>}
        {portrait && <button type="button" onClick={() => setPortrait("")} className="mt-2 text-xs font-semibold text-rose underline">Hapus foto capster</button>}
        {(error || fileError) && <p role="alert" className="mt-3 text-sm text-rose">{fileError || error}</p>}
      </div>
      <div className="relative" aria-busy={!ready && !error}>
        <canvas ref={canvasRef} width={2160} height={2880} role="img" aria-label={`Poster hasil potongan ${cut || "Cowok"}, capster ${capster || "belum diisi"}`} className="aspect-[3/4] w-full shadow-poster" />
        {!ready && !error && <p role="status" className="absolute inset-x-0 top-1/2 bg-paper p-3 text-center text-sm text-ink">Menyiapkan poster…</p>}
      </div>
      <button type="button" disabled={!ready || !blob || !complete} onClick={() => { if (blob) savePoster(blob, "ggs-cowok-hasil-potongan-HD.png"); }} className="self-center rounded-full bg-rose px-7 py-3 text-center font-semibold text-paper shadow-poster disabled:cursor-not-allowed disabled:opacity-40">Download PNG (2160 × 2880, HD)</button>
      {!complete && <p className="text-center text-xs text-ink/65">Isi foto hasil potongan, nama potongan, dan nama capster agar bisa diunduh.</p>}
    </section>
  );
}