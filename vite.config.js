import { defineConfig } from 'vite';
import { resolve } from 'path';
import fs from 'fs';
import { fileURLToPath } from 'url';

const __dirname = fileURLToPath(new URL('.', import.meta.url));

// Automatically scan root directory for all HTML pages to configure multi-page build input
const input = {};
fs.readdirSync(__dirname).forEach(file => {
  if (file.endsWith('.html') && file !== 'blog-template.html') {
    const name = file.substring(0, file.length - 5);
    input[name] = resolve(__dirname, file);
  }
});

// Custom simple plugin to copy the data folder and destinations.png to dist/ after build
const copyDataAndAssetsPlugin = () => ({
  name: 'copy-data-and-assets',
  closeBundle() {
    // Copy data folder
    const distDataDir = resolve(__dirname, 'dist/data');
    if (!fs.existsSync(distDataDir)) {
      fs.mkdirSync(distDataDir, { recursive: true });
    }
    fs.copyFileSync(resolve(__dirname, 'data/packages.json'), resolve(distDataDir, 'packages.json'));
    fs.copyFileSync(resolve(__dirname, 'data/blogs.json'), resolve(distDataDir, 'blogs.json'));
    
    // Copy destinations.png
    const destImg = resolve(__dirname, 'dist/destinations.png');
    if (fs.existsSync(resolve(__dirname, 'destinations.png'))) {
      fs.copyFileSync(resolve(__dirname, 'destinations.png'), destImg);
    }
    
    console.log('✓ Copied data/ and destinations.png to dist/');
  }
});

export default defineConfig({
  build: {
    outDir: 'dist',
    emptyOutDir: true,
    rollupOptions: {
      input
    }
  },
  plugins: [
    copyDataAndAssetsPlugin()
  ]
});
