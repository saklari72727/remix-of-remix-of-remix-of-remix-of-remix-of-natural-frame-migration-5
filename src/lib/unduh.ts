// Poster downloads. On phones the file goes through the share sheet ("Simpan Gambar"),
// because a plain browser download lands in the Files app, not in the photo gallery.
const cache = new Map<string, Promise<Blob>>();
const ready = new Map<string, Blob>();

/** Fetch a poster ahead of the tap, so the share sheet can open while the tap still counts. */
export function siapkanUnduhan(src: string): Promise<Blob> {
  let job = cache.get(src);
  if (!job) {
    job = fetch(src).then(async (res) => {
      if (!res.ok) throw new Error(String(res.status));
      const blob = await res.blob();
      ready.set(src, blob);
      return blob;
    });
    job.catch(() => cache.delete(src));
    cache.set(src, job);
  }
  return job;
}

function simpan(blob: Blob, file: string) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = file;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 30_000);
}

/** Returns after the share sheet handled the file; false when sharing is not possible here. */
async function bagikan(blob: Blob, file: string): Promise<boolean> {
  if (!window.matchMedia("(pointer: coarse)").matches) return false;
  const data = { files: [new File([blob], file, { type: blob.type })] };
  if (!navigator.canShare?.(data)) return false;
  try {
    await navigator.share(data);
    return true;
  } catch (e) {
    return (e as DOMException).name === "AbortError";
  }
}

export async function unduh(src: string, file: string) {
  const framed = window.self !== window.top;
  try {
    const blob = ready.get(src) ?? (await siapkanUnduhan(src));
    if (await bagikan(blob, file)) return;
    // Inside the editor preview (an iframe) browsers often block downloads: open the HD file instead.
    if (framed) window.open(src, "_blank", "noopener");
    else simpan(blob, file);
  } catch {
    window.open(src, "_blank", "noopener");
  }
}
