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
