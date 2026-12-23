// Photos attached to note pages. They live in IndexedDB (localStorage is far too small for pictures);
// each note page only keeps the ids.
let opening = null;
function db() {
  opening ||= new Promise((resolve, reject) => {
    const req = indexedDB.open('nook-photos', 1);
    req.onupgradeneeded = () => req.result.createObjectStore('photos');
    req.onsuccess = () => resolve(req.result);
    req.onerror = () => { opening = null; reject(req.error); };
  });
  return opening;
}
async function run(mode, action) {
  const tx = (await db()).transaction('photos', mode);
  const req = action(tx.objectStore('photos'));
  return new Promise((resolve, reject) => {
    tx.oncomplete = () => resolve(req.result);
    tx.onabort = tx.onerror = () => reject(tx.error);
  });
}
export const putPhoto = (id, blob) => run('readwrite', (s) => s.put(blob, id));
export const getPhoto = (id) => run('readonly', (s) => s.get(id));
export const deletePhotos = (ids) => Promise.all(ids.map((id) => run('readwrite', (s) => s.delete(id)))).catch(() => {});

// Shrink large camera pictures, keeping them sharp enough to read handwriting.
export async function shrink(file, max = 2000) {
  const bitmap = await createImageBitmap(file, { imageOrientation: 'from-image' });
  const scale = Math.min(1, max / Math.max(bitmap.width, bitmap.height));
  const canvas = document.createElement('canvas');
  canvas.width = Math.round(bitmap.width * scale);
  canvas.height = Math.round(bitmap.height * scale);
  const ctx = canvas.getContext('2d');
  ctx.fillStyle = '#fff';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.drawImage(bitmap, 0, 0, canvas.width, canvas.height);
  bitmap.close();
  return new Promise((resolve, reject) => canvas.toBlob((b) => (b ? resolve(b) : reject(new Error('Could not convert'))), 'image/jpeg', .86));
}

// Backup and restore: every photo as a data URL, and the reverse.
export async function allPhotos() {
  const store = (await db()).transaction('photos').objectStore('photos');
  const [keys, blobs] = await Promise.all([new Promise((ok, no) => { const r = store.getAllKeys(); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); }),
    new Promise((ok, no) => { const r = store.getAll(); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); })]);
  const out = {};
  await Promise.all(keys.map(async (k, i) => {
    out[k] = await new Promise((ok, no) => { const f = new FileReader(); f.onload = () => ok(f.result); f.onerror = () => no(f.error); f.readAsDataURL(blobs[i]); });
  }));
  return out;
}
export async function replacePhotos(map) {
  const entries = await Promise.all(Object.entries(map).map(async ([id, url]) => [id, await (await fetch(url)).blob()]));
  const tx = (await db()).transaction('photos', 'readwrite');
  const s = tx.objectStore('photos');
  s.clear();
  for (const [id, blob] of entries) s.put(blob, id);
  return new Promise((ok, no) => { tx.oncomplete = ok; tx.onabort = tx.onerror = () => no(tx.error); });
}
