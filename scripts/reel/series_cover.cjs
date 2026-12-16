// Series reel cover (Directive D88, Rishi 30 Nov 2026: one cover template per series so the grid reads as three shows).
// usage: node series_cover.cjs <spec.json> <out.jpg>
// spec: {"series":"why"|"sign"|"maps"|"news"|"tested"|"built"|"scam"|"battle"|"billion"|"math"|"infra"|"myth"|"disasters"|"different", "slot_colour":"morning"|"evening", "ep":14, "image":"/abs/path.jpg", "focus":"50% 40%",
//        "title":"Why do metros run<br>on <mark>pillars</mark>?"}
// Output: <out> at 2160x3840 (4K master, YouTube) and <out>-ig.jpg at 1440x2560 (Instagram, Facebook, Threads).
// Everything that matters sits inside the 3:4 grid crop (y 240 to 1680 of 1920) so profile tiles line up.
const fs = require('fs'), path = require('path'), os = require('os');
const { chromium } = require(process.env.PW || '/opt/npm-tools/node_modules/playwright');
const SERIES = {
  why:  { name: "Why India Looks Like This", color: '#28C39D', ink: '#06120E', slot: 'Every evening · 6 pm', tint: 'rgba(6,10,12,' },
  sign: { name: 'Before You Sign',          color: '#FFD23F', ink: '#1A1400', slot: 'Mon and Thu · 8:30 am', tint: 'rgba(12,9,5,' },
  news: { name: 'Property News',            color: '#FFD23F', ink: '#1A1400', slot: 'Tue and Fri · 8:30 am', tint: 'rgba(5,8,14,' },
  tested: { name: 'We Tested It',           color: '#FFD23F', ink: '#1A1400', slot: 'Every Saturday · 8:30 am', tint: 'rgba(9,6,14,' },
  built: { name: 'How They Built It',       color: '#FFD23F', ink: '#1A1400', slot: 'Wed and Sun · 8:30 am', tint: 'rgba(14,9,4,' },
  maps: { name: "India's Hidden Maps",      color: '#FF4B3E', ink: '#FFFFFF', slot: 'Every afternoon · 1:30 pm', tint: 'rgba(10,9,7,' },
  // 8-series calendar from 14 Dec 2026 (Directive D127). Colour follows the slot: pass "slot_colour":"morning" (yellow) or "evening" (teal).
  scam:      { name: 'Scam Alert',             color: '#FFD23F', ink: '#1A1400', slot: 'New episode every week', tint: 'rgba(12,6,6,' },
  battle:    { name: 'Property Battle',        color: '#FFD23F', ink: '#1A1400', slot: 'New episode every week', tint: 'rgba(6,8,14,' },
  billion:   { name: 'Billion Dollar Property', color: '#FFD23F', ink: '#1A1400', slot: 'New episode every week', tint: 'rgba(12,10,4,' },
  math:      { name: 'Property Math',          color: '#FFD23F', ink: '#1A1400', slot: 'New episode every week', tint: 'rgba(5,10,12,' },
  infra:     { name: 'Infrastructure Effect',  color: '#FFD23F', ink: '#1A1400', slot: 'New episode every week', tint: 'rgba(6,9,12,' },
  myth:      { name: 'Property Mythbusters',   color: '#FFD23F', ink: '#1A1400', slot: 'New episode every week', tint: 'rgba(10,6,12,' },
  disasters: { name: 'Real Estate Disasters',  color: '#FFD23F', ink: '#1A1400', slot: 'New episode every week', tint: 'rgba(12,7,5,' },
  different: { name: 'Built Different',        color: '#FFD23F', ink: '#1A1400', slot: 'New episode every week', tint: 'rgba(6,10,9,' },
};
(async () => {
  const [specF, out] = process.argv.slice(2);
  const S = JSON.parse(fs.readFileSync(specF));
  let C = SERIES[S.series]; if (!C) throw new Error('series must be one of: ' + Object.keys(SERIES).join(', '));
  // One yellow, one red, one green cover every day (Rishi, 4 Dec 2026): the colour belongs to the SLOT, not the series.
  // A reel that goes out in another slot (for example a news reel that takes midday) passes "slot_colour" and wears that slot's colour.
  const SLOT = { morning: ['#FFD23F', '#1A1400'], midday: ['#FF4B3E', '#FFFFFF'], evening: ['#28C39D', '#06120E'] };
  if (S.slot_colour) { const k = SLOT[S.slot_colour]; if (!k) throw new Error('slot_colour must be morning, midday or evening'); C = { ...C, color: k[0], ink: k[1] }; }
  const R = path.resolve(__dirname, '../..'), F = path.join(__dirname, 'fonts');
  const t = C.tint;
  const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:IDB;src:url(file://${F}/InterDisplay-Black.otf)}
@font-face{font-family:IDX;src:url(file://${F}/InterDisplay-ExtraBold.otf)}
@font-face{font-family:IS;src:url(file://${F}/Inter-SemiBold.otf)}
@font-face{font-family:PM;src:url(file://${F}/IBMPlexMono-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#0b0f14}
.bg{position:absolute;inset:0;background:url('file://${S.image}') ${S.focus || '50% 50%'}/cover}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,${t}.80) 0%,${t}.35) 17%,${t}0) 30%,${t}0) 46%,${t}.70) 62%,${t}.94) 80%,${t}.97) 100%)}
.top{position:absolute;left:84px;top:288px;display:flex;align-items:center;gap:14px;color:#fff;font:34px IDX;letter-spacing:-.02em}
.top img{width:56px;height:56px;border-radius:13px}.top b{color:#28C39D;font-weight:normal}
.tag{position:absolute;left:84px;top:378px;display:flex;align-items:stretch;border-radius:14px;overflow:hidden;box-shadow:0 8px 30px rgba(0,0,0,.28)}
.tag .n{background:${C.color};color:${C.ink};font:33px PM;letter-spacing:.12em;text-transform:uppercase;padding:15px 20px 12px}
.tag .e{background:#0b0f14;color:${C.color};font:33px PM;letter-spacing:.06em;padding:15px 18px 12px}
h1{position:absolute;left:80px;width:930px;bottom:${1920 - 1540}px;color:#fff;font:132px/1.04 IDB;letter-spacing:-.022em;text-shadow:0 6px 30px rgba(0,0,0,.35)}
mark{white-space:nowrap;background:${C.color};color:${C.ink};padding:0 .14em .02em;border-radius:14px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.foot{position:absolute;left:84px;right:84px;top:1590px;display:flex;align-items:center;gap:22px}
.foot .bar{width:120px;height:8px;border-radius:4px;background:${C.color}}
.foot .tx{font:27px PM;letter-spacing:.18em;text-transform:uppercase;color:rgba(255,255,255,.82)}
</style></head><body><div class="bg"></div><div class="sh"></div>
<div class="top"><img src="file://${R}/library/brand/trueyards-icon.png"><span>True<b>Yards</b></span></div>
<div class="tag"><div class="n">${C.name}</div>${S.ep ? `<div class="e">#${S.ep}</div>` : ''}</div>
<h1>${S.title}</h1>
<div class="foot"><div class="bar"></div><div class="tx">${S.slot || C.slot}</div></div>
</body></html>`;
  const tmp = path.join(os.tmpdir(), 'scover_' + Date.now() + '.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const top = await p.evaluate(() => document.querySelector('h1').getBoundingClientRect().top);
  if (top < 760) console.log('WARN title starts at', Math.round(top), 'px and covers the photo; shorten it to 3 lines');
  await p.screenshot({ path: out, type: 'jpeg', quality: 95 }); await b.close();
  const ig = out.replace(/\.jpe?g$/i, '') + '-ig.jpg';
  require('child_process').execFileSync('python3', ['-c', "import sys;from PIL import Image;Image.open(sys.argv[1]).resize((1440,2560),Image.LANCZOS).save(sys.argv[2],quality=95,subsampling=0)", out, ig]);
  console.log('cover 4K', out, '| IG/FB/Threads', ig);
})();
