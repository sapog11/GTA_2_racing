// Desktop wrapper: always loads the live game (auto-updates), prefers the dedicated GPU.
const { app, BrowserWindow, shell } = require('electron');
const path = require('path');
const URL = 'https://gta-2-racing.web.app/?exe=1';
app.commandLine.appendSwitch('force_high_performance_gpu'); // laptops: use the dedicated GPU, not the integrated one
app.commandLine.appendSwitch('use-angle', 'd3d11'); // Windows: fastest, most stable WebGL backend
app.commandLine.appendSwitch('enable-gpu-rasterization');
app.commandLine.appendSwitch('enable-zero-copy');
app.commandLine.appendSwitch('disable-renderer-backgrounding');
app.commandLine.appendSwitch('disable-background-timer-throttling');
app.commandLine.appendSwitch('autoplay-policy', 'no-user-gesture-required');
function create() {
  const w = new BrowserWindow({ width: 1600, height: 900, backgroundColor: '#07080c', autoHideMenuBar: true, icon: path.join(__dirname, 'icon.png'), title: 'ÚSTÍ – Město andělů', webPreferences: { backgroundThrottling: false } });
  w.setMenuBarVisibility(false);
  w.maximize();
  w.loadURL(URL);
  w.webContents.on('did-fail-load', (e, code, desc, url, main) => { if (main) w.loadFile(path.join(__dirname, 'offline.html')); });
  w.webContents.setWindowOpenHandler(({ url }) => { shell.openExternal(url); return { action: 'deny' }; });
  w.webContents.on('before-input-event', (e, i) => {
    if (i.type !== 'keyDown') return;
    if (i.key === 'F11' || (i.alt && i.key === 'Enter')) { w.setFullScreen(!w.isFullScreen()); e.preventDefault(); }
    if (i.key === 'F5') { w.loadURL(URL); e.preventDefault(); }
  });
}
app.whenReady().then(create);
app.on('window-all-closed', () => app.quit());
