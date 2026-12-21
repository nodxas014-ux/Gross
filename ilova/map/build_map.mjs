// AQSh xaritasi ma'lumotini yasaydi: ../us_map.json
// Manbalar: us-atlas (US Census asosida, Albers USA proyeksiyasi 975×610) va geo-tz (IANA vaqt mintaqalari chegaralari).
// Har bir okrug (county) markazi qaysi vaqt mintaqasiga tushishiga qarab bo'yaladi.
// Ishga tushirish:  cd ilova/map && npm install && npm run build
import { readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { geoAlbersUsa, geoCentroid, geoPath } from 'd3-geo';
import { feature, merge, mesh } from 'topojson-client';
import { presimplify, simplify } from 'topojson-simplify';
import { find as findTz } from 'geo-tz';

const require = createRequire(import.meta.url);
const atlas = name => JSON.parse(readFileSync(require.resolve(`us-atlas/${name}`), 'utf8'));
const albers = atlas('counties-albers-10m.json');   // proyeksiyalangan (px)
const geo = atlas('counties-10m.json');             // uzunlik/kenglik (markaz hisobi uchun)

const FIPS = {
  '01': 'AL', '02': 'AK', '04': 'AZ', '05': 'AR', '06': 'CA', '08': 'CO', '09': 'CT', '10': 'DE', '11': 'DC',
  '12': 'FL', '13': 'GA', '15': 'HI', '16': 'ID', '17': 'IL', '18': 'IN', '19': 'IA', '20': 'KS', '21': 'KY',
  '22': 'LA', '23': 'ME', '24': 'MD', '25': 'MA', '26': 'MI', '27': 'MN', '28': 'MS', '29': 'MO', '30': 'MT',
  '31': 'NE', '32': 'NV', '33': 'NH', '34': 'NJ', '35': 'NM', '36': 'NY', '37': 'NC', '38': 'ND', '39': 'OH',
  '40': 'OK', '41': 'OR', '42': 'PA', '44': 'RI', '45': 'SC', '46': 'SD', '47': 'TN', '48': 'TX', '49': 'UT',
  '50': 'VT', '51': 'VA', '53': 'WA', '54': 'WV', '55': 'WI', '56': 'WY',
};
// Shtat bo'yicha zaxira (markaz dengizga tushsa yoki geo-tz javob bermasa)
const PRIMARY = { AL: 'C', AK: 'AK', AZ: 'AZ', AR: 'C', CA: 'P', CO: 'M', CT: 'E', DE: 'E', DC: 'E', FL: 'E', GA: 'E',
  HI: 'H', ID: 'M', IL: 'C', IN: 'E', IA: 'C', KS: 'C', KY: 'E', LA: 'C', ME: 'E', MD: 'E', MA: 'E', MI: 'E', MN: 'C',
  MS: 'C', MO: 'C', MT: 'M', NE: 'C', NV: 'P', NH: 'E', NJ: 'E', NM: 'M', NY: 'E', NC: 'E', ND: 'C', OH: 'E', OK: 'C',
  OR: 'P', PA: 'E', RI: 'E', SC: 'E', SD: 'C', TN: 'C', TX: 'C', UT: 'M', VT: 'E', VA: 'E', WA: 'P', WV: 'E', WI: 'C', WY: 'M' };

function zoneOfIana(tz) {
  if (!tz || tz.startsWith('Etc/')) return null;
  if (tz === 'America/Phoenix') return 'AZ';
  if (tz === 'Pacific/Honolulu' || tz === 'America/Adak') return 'H';
  if (/^America\/(Anchorage|Juneau|Sitka|Nome|Yakutat|Metlakatla)$/.test(tz)) return 'AK';
  if (tz === 'America/Los_Angeles') return 'P';
  if (tz === 'America/Denver' || tz === 'America/Boise') return 'M';
  if (/^America\/(Chicago|Menominee|North_Dakota\/|Indiana\/(Knox|Tell_City))/.test(tz)) return 'C';
  if (/^America\/(New_York|Detroit|Indiana\/|Kentucky\/)/.test(tz)) return 'E';
  return null;
}

// 1) Har bir okrug uchun mintaqa
const centroids = new Map(feature(geo, geo.objects.counties).features.map(f => [f.id, geoCentroid(f)]));
const zoneById = new Map();
const unknown = [];
for (const g of albers.objects.counties.geometries) {
  const state = FIPS[g.id.slice(0, 2)];
  if (!state) continue;
  let zone = state === 'AZ' ? 'AZ' : state === 'HI' ? 'H' : null;   // Arizona: butun shtat DST'siz (Navajo izohda)
  if (!zone) {
    const [lon, lat] = centroids.get(g.id) || [];
    zone = lon == null ? null : zoneOfIana(findTz(lat, lon)[0]);
  }
  if (!zone) { zone = PRIMARY[state]; unknown.push(g.id); }
  zoneById.set(g.id, zone);
}

// 2) Soddalashtirish (hajmni kamaytirish), keyin mintaqalarni birlashtirish
const topo = simplify(presimplify(albers), 0.35);
const path = geoPath().digits(1);
const zoneKeys = ['P', 'M', 'AZ', 'C', 'E', 'AK', 'H'];
const zones = zoneKeys.map(key => ({
  key,
  d: path(merge(topo, topo.objects.counties.geometries.filter(g => zoneById.get(g.id) === key))) || '',
})).filter(z => z.d);
const zoneLines = path(mesh(topo, topo.objects.counties, (a, b) => a !== b && zoneById.get(a.id) !== zoneById.get(b.id)));
const borders = path(mesh(topo, topo.objects.states, (a, b) => a !== b));
const nation = path(mesh(topo, topo.objects.nation));

// 3) Shtatlar (bosish uchun) va yozuvlar
const SMALL = { VT: [948, 108], NH: [948, 128], MA: [948, 148], RI: [948, 168], CT: [948, 188], NJ: [948, 212], DE: [948, 236], MD: [948, 258], DC: [948, 280] };
const states = feature(topo, topo.objects.states).features.filter(f => FIPS[f.id]).map(f => {
  const code = FIPS[f.id];
  const [cx, cy] = path.centroid(f).map(v => Math.round(v * 10) / 10);
  const state = { code, d: path(f), x: cx, y: cy };
  if (code === 'FL') { state.x = cx + 18; state.y = cy + 8; }       // yarim orol markazi
  if (code === 'MI') { state.x = cx + 8; state.y = cy + 18; }       // pastki yarim orol
  if (code === 'LA') { state.x = cx - 8; }
  if (SMALL[code]) { state.lx = SMALL[code][0]; state.ly = SMALL[code][1]; }
  return state;
});

// 4) Shaharlar (qidiruv va xaritadagi belgi uchun): GeoNames, aholisi 25 000+, mahalla (PPLX) emas.
// us-atlas'ning albers fayllari aynan shu proyeksiyada: scale 1300, translate [487.5, 305].
const project = geoAlbersUsa().scale(1300).translate([487.5, 305]);
const best = new Map();
for (const c of require('all-the-cities')) {
  if (c.country !== 'US' || c.population < 25000 || c.featureCode === 'PPLX' || !PRIMARY[c.adminCode]) continue;
  const key = c.name + '|' + c.adminCode;
  if (!best.has(key) || best.get(key).population < c.population) best.set(key, c);
}
const tzList = [];
const cities = [...best.values()].sort((a, b) => b.population - a.population).flatMap(c => {
  const [lon, lat] = c.loc.coordinates;
  const xy = project([lon, lat]);
  const tz = findTz(lat, lon)[0];
  if (!xy || !zoneOfIana(tz)) return [];
  if (!tzList.includes(tz)) tzList.push(tz);
  return [[c.name, c.adminCode, Math.round(xy[0] * 10) / 10, Math.round(xy[1] * 10) / 10, tzList.indexOf(tz)]];
});

// O'ng tomonda kichik shtatlarning to'liq nomlari uchun joy qoldiramiz (975 → 1070)
const out = { viewBox: '0 0 1070 610', zones, zoneLines, borders, nation, states, tzList, cities };
writeFileSync(new URL('../us_map.json', import.meta.url), JSON.stringify(out));
const size = JSON.stringify(out).length;
console.log(`✓ ilova/us_map.json: ${zones.length} mintaqa, ${states.length} shtat, ${cities.length} shahar, ${(size / 1024).toFixed(0)} KB`);
const check = ['El Paso|TX', 'Dallas|TX', 'Pensacola|FL', 'Tallahassee|FL', 'Knoxville|TN', 'Nashville|TN', 'Boise|ID', "Coeur d'Alene|ID", 'Evansville|IN', 'Gary|IN', 'Rapid City|SD', 'Phoenix|AZ'];
console.log('  Tekshiruv:', check.map(k => { const c = cities.find(x => x[0] + '|' + x[1] === k); return c ? k.split('|')[0] + '=' + tzList[c[4]].split('/').pop() : k + '=YO‘Q'; }).join(', '));
console.log(`  geo-tz aniqlay olmagan okruglar (shtat bo'yicha olindi): ${unknown.length}`);
const splitCounts = {};
for (const [id, z] of zoneById) { const s = FIPS[id.slice(0, 2)]; if (z !== PRIMARY[s]) splitCounts[s] = (splitCounts[s] || 0) + 1; }
console.log('  Asosiy mintaqasidan farq qiladigan okruglar:', JSON.stringify(splitCounts));
