import vue from '@vitejs/plugin-vue'
import { defineConfig } from 'vite'

// Источник: https://vite.dev/config/
// sw.js, manifest.json и иконки лежат в public/ — Vite копирует их в корень dist при сборке
// (https://vite.dev/guide/assets.html#the-public-directory)
export default defineConfig({
  plugins: [vue()],
})
