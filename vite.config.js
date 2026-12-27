import { defineConfig } from 'vite';

export default defineConfig({
  // Relative asset paths so the build also works from a sub-folder (e.g. GitHub Pages).
  base: './',
  // Two pages: the illustrated site, and the study journal that serves as the Study Space.
  build: { chunkSizeWarningLimit: 600, rollupOptions: { input: { main: 'index.html', study: 'study.html' } } },
});
