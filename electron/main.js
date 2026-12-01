// PariPrompter masaüstü kabuğu: prompter.html'i app:// altında sunar, mikrofon izni verir,
// TV penceresini ikinci ekranda tam ekran açar. Ses tanıma tamamen yerelde (Vosk) çalışır.
const { app, BrowserWindow, protocol, net, screen, session, systemPreferences } = require('electron');
const path = require('path');
const { pathToFileURL } = require('url');

const APP_DIR = path.join(__dirname, '..');
const MODELS_DIR = app.isPackaged ? path.join(process.resourcesPath, 'models') : path.join(APP_DIR, 'models');
const ORIGIN = 'app://pari';

protocol.registerSchemesAsPrivileged([
  { scheme: 'app', privileges: { standard: true, secure: true, supportFetchAPI: true, corsEnabled: true } }
]);

// test için: PARI_FAKE_AUDIO=/yol/ses.wav ile mikrofon yerine bir ses dosyası kullanılır
if (process.env.PARI_FAKE_AUDIO) {
  app.commandLine.appendSwitch('no-sandbox');   // only for this test mode: lets the audio service read the file
  app.commandLine.appendSwitch('use-fake-ui-for-media-stream');
  app.commandLine.appendSwitch('use-fake-device-for-media-stream');
  app.commandLine.appendSwitch('use-file-for-fake-audio-capture', process.env.PARI_FAKE_AUDIO);
}

function serve(request) {
  const p = decodeURIComponent(new URL(request.url).pathname);
  const inModels = p.startsWith('/models/');
  const base = inModels ? MODELS_DIR : APP_DIR;
  const file = path.normalize(path.join(base, inModels ? p.slice('/models/'.length) : p));
  if (!file.startsWith(base + path.sep)) return new Response('forbidden', { status: 403 });
  return net.fetch(pathToFileURL(file).toString());
}

const WEB_PREFS = {
  preload: path.join(__dirname, 'preload.js'),
  contextIsolation: true,
  nodeIntegration: false,
  backgroundThrottling: false,
  autoplayPolicy: 'no-user-gesture-required'   // the microphone starts after the model loads, not inside the click
};

function tvWindowOptions() {
  const primary = screen.getPrimaryDisplay();
  const other = screen.getAllDisplays().find((d) => d.id !== primary.id);
  const b = (other || primary).bounds;
  return {
    x: other ? b.x : b.x + 80, y: other ? b.y : b.y + 80,
    width: other ? b.width : 1280, height: other ? b.height : 720,
    fullscreen: !!other,
    backgroundColor: '#121212',
    autoHideMenuBar: true,
    title: 'PariPrompter · TV',
    webPreferences: WEB_PREFS
  };
}

function createMain() {
  const win = new BrowserWindow({
    width: 1440, height: 960, minWidth: 900, minHeight: 640,
    backgroundColor: '#F5F5F5', autoHideMenuBar: true, title: 'PariPrompter',
    webPreferences: WEB_PREFS
  });
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (url.startsWith(ORIGIN + '/')) return { action: 'allow', overrideBrowserWindowOptions: tvWindowOptions() };
    return { action: 'deny' };
  });
  win.webContents.on('will-navigate', (e, url) => { if (!url.startsWith(ORIGIN + '/')) e.preventDefault(); });
  win.loadURL(ORIGIN + '/prompter.html');
}

app.whenReady().then(() => {
  protocol.handle('app', serve);
  session.defaultSession.setPermissionRequestHandler((wc, perm, cb) => cb(perm === 'media' || perm === 'fullscreen'));
  session.defaultSession.setPermissionCheckHandler((wc, perm) => perm === 'media' || perm === 'fullscreen');
  createMain();
  // macOS asks for microphone access once; the page also triggers it on first use
  if (process.platform === 'darwin') systemPreferences.askForMediaAccess('microphone').catch(() => {});
  app.on('activate', () => { if (BrowserWindow.getAllWindows().length === 0) createMain(); });
});

app.on('window-all-closed', () => app.quit());
