export const POSTER_SIZE = { width: 2160, height: 2880 };

export function canExportPoster(photo: string, cut: string, capster: string) {
  return Boolean(photo && cut.trim() && capster.trim());
}

export function coverRect(width: number, height: number, boxWidth: number, boxHeight: number, position = 50) {
  const scale = Math.max(boxWidth / width, boxHeight / height);
  return { width: width * scale, height: height * scale, x: (boxWidth - width * scale) / 2, y: (boxHeight - height * scale) * position / 100 };
}

export function loadPosterImage(src: string): Promise<HTMLImageElement> {
  return new Promise((resolve, reject) => {
    const image = new Image();
    image.crossOrigin = "anonymous";
    image.onload = () => resolve(image);
    image.onerror = () => reject(new Error("Gambar tidak bisa dibuka. Coba foto JPG atau PNG lain."));
    image.src = src;
  });
}

export function savePoster(blob: Blob, filename: string) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 30_000);
}