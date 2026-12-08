// Render video_shell.html frame by frame into silent 9:16 and 4:5 MP4s plus the thumbnail.
// node render.js --shell video_shell.html --name Project_Name [--data video_data.json] [--fit <voice seconds>]
//                [--out folder] [--formats 916,45] [--fps 30] [--chrome <path to chrome.exe>]
// Needs Node, the "playwright" package and ffmpeg on PATH. Works on Windows, macOS and Linux.
const fs = require('fs'), path = require('path'), {spawn} = require('child_process'), {pathToFileURL} = require('url');
const {chromium} = require('playwright');
const A = {}; process.argv.slice(2).forEach((v, i, a) => { if (v.startsWith('--')) A[v.slice(2)] = a[i + 1]; });
if (!A.shell || !A.name) { console.error('usage: node render.js --shell video_shell.html --name Project_Name [--data video_data.json] [--fit seconds]'); process.exit(2); }
const out = A.out || '.', fps = +(A.fps || 30), formats = (A.formats || '916,45').split(',');
fs.mkdirSync(out, {recursive: true});
const data = A.data ? JSON.parse(fs.readFileSync(A.data, 'utf8')) : null;

function ffmpeg(args, feed) {
  return new Promise((res, rej) => {
    const p = spawn('ffmpeg', args, {stdio: [feed ? 'pipe' : 'ignore', 'ignore', 'pipe']});
    let err = ''; p.stderr.on('data', d => err += d);
    p.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg failed: ' + err.slice(-800))));
    if (feed) feed(p.stdin);
  });
}

(async () => {
  const browser = await chromium.launch(A.chrome ? {executablePath: A.chrome} : (fs.existsSync('/usr/bin/google-chrome') ? {executablePath: '/usr/bin/google-chrome'} : {}));
  const url = pathToFileURL(path.resolve(A.shell)).href;
  // Each pass opens a fresh page, with VIDEO_DATA, render mode and TIME_SCALE set before the shell's scripts run
  async function open(query, init) {
    const page = await browser.newPage({viewport: {width: 1080, height: 1920}});
    await page.addInitScript(o => Object.assign(window, o), Object.assign(data ? {VIDEO_DATA_OVERRIDE: data} : {}, init || {}));
    await page.goto(url + query);
    await page.evaluate(() => document.fonts.ready);
    return page;
  }
  // 1) thumbnail (?thumb=1) and contrast report
  let page = await open('?thumb=1');
  const thumbPng = path.join(out, `${A.name}_Thumbnail.png`);
  await page.screenshot({path: thumbPng, clip: {x: 0, y: 0, width: 1080, height: 1920}});
  await ffmpeg(['-y', '-i', thumbPng, '-q:v', '2', path.join(out, `${A.name}_Thumbnail.jpg`)]);
  const contrast = await page.evaluate(() => window.CONTRAST);
  await page.close();
  console.log('contrast', JSON.stringify(contrast));
  if (contrast.text_on_bg < 7 || contrast.text_on_surface < 7) console.warn('WARNING: palette text contrast is under 7:1, fix VIDEO_DATA.palette');
  // 2) TIME_SCALE stretches or shrinks every beat so the video ends with the measured voice (--fit seconds)
  page = await open('?render=1', {RENDER_MODE: true});
  const base = await page.evaluate(() => window.TOTAL);
  await page.close();
  const scale = A.fit ? +A.fit / base : 1;
  if (A.fit) console.log(`beats total ${base.toFixed(2)} s, fitted to ${(+A.fit).toFixed(2)} s (scale ${scale.toFixed(3)})`);
  // 3) videos
  for (const f of formats) {
    page = await open('?render=1', {RENDER_MODE: true, TIME_SCALE: scale});
    const total = await page.evaluate(() => window.TOTAL);
    await page.evaluate(k => window.setFormat(k), f);
    const frames = Math.round(total * fps);
    const file = path.join(out, `${A.name}_${f === '45' ? '4x5' : '9x16'}_silent.mp4`);
    const vf = f === '45' ? ['-vf', 'crop=1080:1350:0:285'] : [];
    console.log(`rendering ${f}: ${total.toFixed(2)} s, ${frames} frames -> ${file}`);
    await ffmpeg(['-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', ...vf,
      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(fps), '-g', String(fps * 2), file],
      async stdin => {
        for (let i = 0; i < frames; i++) {
          await page.evaluate(t => window.render(t), i / fps);
          const buf = await page.screenshot({type: 'jpeg', quality: 92, clip: {x: 0, y: 0, width: 1080, height: 1920}});
          if (!stdin.write(buf)) await new Promise(r => stdin.once('drain', r));
        }
        stdin.end();
      });
    await page.close();
  }
  await browser.close();
  console.log('done');
})().catch(e => { console.error(e); process.exit(1); });
