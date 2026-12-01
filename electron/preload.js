const { contextBridge } = require('electron');

contextBridge.exposeInMainWorld('pariApp', { desktop: true, platform: process.platform });
