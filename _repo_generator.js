const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { execSync } = require('child_process');

const REPO_DIR = __dirname;
const ZIPS_DIR = path.join(REPO_DIR, 'zips');
const IGNORE_DIRS = ['.git', 'zips', 'node_modules'];

if (!fs.existsSync(ZIPS_DIR)) {
    fs.mkdirSync(ZIPS_DIR);
}

let addonsXmlContent = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>', '<addons>'];

const folders = fs.readdirSync(REPO_DIR);

folders.forEach(folder => {
    const folderPath = path.join(REPO_DIR, folder);
    if (!fs.statSync(folderPath).isDirectory() || IGNORE_DIRS.includes(folder)) {
        return;
    }

    const addonXmlPath = path.join(folderPath, 'addon.xml');
    if (!fs.existsSync(addonXmlPath)) {
        return;
    }

    const xmlContent = fs.readFileSync(addonXmlPath, 'utf-8');
    const idMatch = xmlContent.match(/<addon[^>]*id="([^"]+)"/);
    const versionMatch = xmlContent.match(/<addon[^>]*version="([^"]+)"/);

    if (!idMatch || !versionMatch) {
        console.log(`Skipping ${folder}: Missing id or version in addon.xml`);
        return;
    }

    const addonId = idMatch[1];
    const version = versionMatch[1];

    console.log(`Processing: ${addonId} v${version}`);

    let cleanXml = xmlContent.replace(/<\?xml.*?\?>/, '').trim();
    addonsXmlContent.push(cleanXml);

    const addonZipDir = path.join(ZIPS_DIR, addonId);
    if (!fs.existsSync(addonZipDir)) {
        fs.mkdirSync(addonZipDir);
    }

    const zipFilename = `${addonId}-${version}.zip`;
    const zipFilepath = path.join(addonZipDir, zipFilename);

    // Use zip command to compress
    try {
        execSync(`zip -r "${zipFilepath}" "${folder}"`, { cwd: REPO_DIR, stdio: 'ignore' });
    } catch (e) {
        console.error(`Failed to zip ${folder}`);
    }

    ['icon.png', 'fanart.jpg'].forEach(img => {
        const imgPath = path.join(folderPath, img);
        if (fs.existsSync(imgPath)) {
            fs.copyFileSync(imgPath, path.join(addonZipDir, img));
        }
    });
});

addonsXmlContent.push('</addons>');

const finalXml = addonsXmlContent.join('\n');
const addonsXmlPath = path.join(ZIPS_DIR, 'addons.xml');
fs.writeFileSync(addonsXmlPath, finalXml);

const md5 = crypto.createHash('md5').update(finalXml).digest('hex');
fs.writeFileSync(path.join(ZIPS_DIR, 'addons.xml.md5'), md5);

console.log("Repository generation complete!");
