/* © 2026 Claude PETINIOT – Tous droits réservés
   Moteur de décor de « Mission Néovia 2050 » : donne vie aux images (img/neovia/) avec WebGL, sans bibliothèque.
   - chaque site a deux images (avant / après) et une carte de relief et de matières (profondeur, végétation, eau, ciel, lumières) ;
   - relief à la souris, nuages, herbes, eau, brume, fumée, éoliennes, tambour du lave-linge, poussières de lumière ;
   - convertir() : la transformation se propage dans la profondeur de l'image ; voyager() : la caméra avance dans la brume jusqu'au site suivant.
   Sans WebGL, ou si l'appareil demande « moins d'animations », les images s'affichent avec un simple fondu. */
import { DECORS, VERSION } from "./decors.js?v=1";

const DOSSIER = new URL("../img/neovia/", import.meta.url).href;
const adresse = (f) => `${DOSSIER}${f}.webp?v=${VERSION}`;
export const calme = () => typeof matchMedia === "function" && matchMedia("(prefers-reduced-motion: reduce)").matches;
const attendre = (ms) => new Promise(r => setTimeout(r, ms));
const doux = (x) => x < 0 ? 0 : x > 1 ? 1 : x * x * x * (x * (x * 6 - 15) + 10);
const lisse = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

const images = new Map();
function charger(f) {
  if (!images.has(f)) images.set(f, new Promise((ok, ko) => {
    const i = new Image(); i.decoding = "async";
    i.onload = () => (i.decode ? i.decode().then(() => ok(i), () => ok(i)) : ok(i));
    i.onerror = () => { images.delete(f); ko(new Error("image-absente:" + f)); };
    i.src = adresse(f);
  }));
  return images.get(f);
}
/* Les matières sont rangées en 6 vignettes grises (proximité, végétation, lumières / ciel, eau, intérieur) : on les regroupe en une seule texture. */
const LM = 640, HM = 360;
function matieres(img) {
  const c = document.createElement("canvas"); c.width = LM * 3; c.height = HM * 2; const x = c.getContext("2d", { willReadFrequently: true }); x.drawImage(img, 0, 0);
  const o = new ImageData(LM, HM * 2), d = o.data;
  for (let k = 0; k < 6; k++) { const s = x.getImageData((k % 3) * LM, (k / 3 | 0) * HM, LM, HM).data, base = (k / 3 | 0) * LM * HM * 4 + k % 3; for (let i = 0; i < LM * HM * 4; i += 4) d[base + i] = s[i]; }
  for (let i = 3; i < d.length; i += 4) d[i] = 255;
  return o;
}
const fichiers = (nom) => {
  const d = DECORS[nom], l = { A: `${nom}-avant`, B: `${nom}-apres`, MA: `${nom}-avant-m`, MB: `${nom}-apres-m` };
  if (d.plume) { l.P = `${nom}-panache`; l.F = `${nom}-flux`; }
  if (d.anim) { l.QA = `${nom}-avant-anim`; l.QB = `${nom}-apres-anim`; }
  if (d.eol && d.eol.length) l.E = "pales";
  return l;
};
export const precharger = (nom) => { if (DECORS[nom]) Object.values(fichiers(nom)).forEach(f => charger(f).catch(() => {})); };

const BRUIT = `
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*n2(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.1;a*=.5;}return s/.9375;}`;
const VS = `attribute vec2 a;varying vec2 v;void main(){v=a*.5+.5;gl_Position=vec4(a,0.,1.);}`;
const FS = `precision highp float;varying vec2 v;
uniform sampler2D A,B,MA,MB,P,F;uniform vec4 cadre;uniform vec2 foyer,pan,soleil;uniform vec3 airA,airB;uniform vec4 zoneP;
uniform float t,front,avance,voile,fumee,mouv,etat,onde;${BRUIT}
vec3 m1(sampler2D M,vec2 u){return texture2D(M,vec2(u.x,.5+clamp(u.y,.002,.998)*.5)).rgb;}
vec3 m2(sampler2D M,vec2 u){return texture2D(M,vec2(u.x,clamp(u.y,.002,.998)*.5)).rgb;}
/* une image animée : nuages, feuillages, eau, lumières */
vec3 vue(sampler2D T,sampler2D M,vec2 u,float cote){
  vec3 a=m1(M,u),b=m2(M,u);float pres=a.r,veg=a.g,lum=a.b,ciel=b.r,eau=b.g;
  vec2 d=vec2(0.);
  float vent=n2(u*vec2(5.,3.)+vec2(-t*.35,0.))-.35;
  d.x+=veg*(.0008+.0042*pres*pres)*(sin(t*1.7+u.x*46.+u.y*21.)*.55+sin(t*2.9+u.x*91.)*.25+vent*1.5)*mouv;
  float vg=n2(vec2(u.x*34.+t*.5,u.y*210.-t*1.5))+n2(vec2(u.x*70.-t*.6,u.y*330.-t*1.1))-1.;
  d+=eau*vec2(.0012,.0034)*(.35+pres*2.2)*vg*mouv;
  vec3 c=texture2D(T,u+d).rgb;
  if(ciel>.02){ /* les nuages glissent : deux phases qui se relaient, sans raccord visible */
    vec2 w=vec2(.030,-.004)*(.6+.8*(u.y))*mouv;float p1=fract(t/38.),p2=fract(p1+.5);
    vec2 q1=u-w*(p1-.5),q2=u-w*(p2-.5);float k1=(1.-abs(2.*p1-1.))*smoothstep(.6,1.,m2(M,q1).r)+.0001,k2=(1.-abs(2.*p2-1.))*smoothstep(.6,1.,m2(M,q2).r)+.0001;
    vec3 n=(texture2D(T,q1).rgb*k1+texture2D(T,q2).rgb*k2)/(k1+k2);
    c=mix(c,n,ciel*smoothstep(0.,.25,k1+k2));
  }
  vec2 g=floor(u*vec2(240.,135.));float s=h(g);
  c*=1.+lum*(.28*sin(t*(.7+2.*s)+s*40.)*step(.55,s)-.10)*mouv;
  c+=eau*pow(max(0.,vg),3.)*(.28+pres*1.6)*c*mouv;
  /* brume qui passe, plus épaisse au loin et près du sol */
  float loin=smoothstep(.30,.0,pres)*(1.-ciel*.85);
  float br=fb(vec2(u.x*3.2-t*.030,u.y*7.+t*.008))*fb(vec2(u.x*1.3+t*.012,u.y*2.2));
  vec3 air=mix(airA,airB,cote);
  c=mix(c,air,clamp(loin*(br*1.35-.12),0.,1.)*mix(.62,.38,cote)*mouv*smoothstep(.02,.10,1.-b.b));
  return c;}
void main(){
  vec2 u=cadre.xy+v*cadre.zw,u0=u;
  /* relief : chaque point se décale selon sa distance */
  float pres=0.;
  for(int i=0;i<5;i++){float a=m1(MA,u).r,b=m1(MB,u).r;pres=mix(a,b,etat);
    vec2 q=u0+pan*(pres-.28)-(u0-foyer)*avance*(.16+pres*.9);u=mix(u,q,.8);}
  float a=length((u-foyer)*vec2(1.78,1.))*.80+(1.-pres)*.30+(fb(u*7.+t*.05)-.5)*.34;
  float w=smoothstep(a,a+.16,front),bord=exp(-pow((front-a-.05)/.055,2.))*onde;
  vec2 dec=normalize(u-foyer+.0001)*bord*.010;
  vec3 c;
  if(w<.004)c=vue(A,MA,u+dec,0.);else if(w>.996)c=vue(B,MB,u+dec,1.);else c=mix(vue(A,MA,u+dec,0.),vue(B,MB,u+dec,1.),w);
  /* fumée : l'image du panache est entraînée le long de son axe */
  float f=fumee*(1.-w);
  if(f>.004&&zoneP.z>0.){vec2 z=(u-zoneP.xy)/zoneP.zw;if(z.x>0.&&z.x<1.&&z.y>0.&&z.y<1.){
    vec2 e=(texture2D(F,z).rg*2.-1.)*vec2(1.,-1.);float vit=.030+.055*z.y*0.+.02;float p1=fract(t*.085),p2=fract(p1+.5);
    vec2 to=(vec2(fb(z*9.+t*.12),fb(z*9.+31.-t*.10))-.5)*.022*mouv;
    vec4 s1=texture2D(P,z-e*vit*(p1-.5)*1.9*mouv+to),s2=texture2D(P,z-e*vit*(p2-.5)*1.9*mouv+to);
    float k=1.-abs(2.*p1-1.);vec4 s=mix(s2,s1,k);float al=s.a*f*smoothstep(0.,.03,z.x)*smoothstep(1.,.97,z.y);
    c=mix(c,s.rgb/max(s.a,.01),clamp(al,0.,1.));}}
  /* onde de conversion */
  c+=bord*mix(vec3(1.,.80,.46),vec3(.72,1.,.66),.45)*.55;
  /* halo du Soleil levant */
  float r=length((u-soleil)*vec2(1.78,1.));c+=mix(vec3(.30,.18,.06),vec3(.34,.23,.10),w)*exp(-r*r*7.)*(.24+.05*sin(t*.35))*mouv;
  /* brume du voyage */
  if(voile>.001){float k=fb(u*3.+vec2(t*.10,-t*.05))*.8+fb(u*9.-t*.16)*.2;float q=smoothstep(1.-voile*1.55,1.45-voile*1.25,k*.72+(1.-pres)*.36);
    vec3 b=mix(vec3(.93,.80,.61),vec3(.99,.93,.82),smoothstep(.1,.9,k));c=mix(c,b,clamp(q,0.,1.));}
  gl_FragColor=vec4(c+(h(v*991.+fract(t))-.5)*.010,1.);}`;
/* éléments posés sur l'image : pales, tambour, anémomètre */
const VQ = `attribute vec2 a;uniform vec4 pos;uniform vec2 rot,asp;uniform vec4 tuile;varying vec2 v;
void main(){vec2 q=a*pos.zw;q=vec2(q.x*rot.x-q.y*rot.y*asp.y,q.x*rot.y*asp.x+q.y*rot.x);gl_Position=vec4((pos.xy+q)*2.-1.,0.,1.);v=tuile.xy+(a*.5+.5)*tuile.zw;}`;
const FQ = `precision mediump float;varying vec2 v;uniform sampler2D T;uniform vec4 teinte;uniform float op;void main(){vec4 c=texture2D(T,v);gl_FragColor=vec4(mix(c.rgb,teinte.rgb*c.a,teinte.a),c.a)*op;}`;
const VP = `attribute vec4 g;uniform float t,ech,rap;uniform vec2 pan;varying float o;varying float k;
void main(){float z=.35+g.z*1.3;vec2 p=vec2(fract(g.x+t*(.004+.010*g.w)+sin(t*.22+g.w*40.)*.012),fract(g.y+t*(.006+.013*g.z)+cos(t*.17+g.x*30.)*.010));
p+=pan*z*1.6;gl_Position=vec4(p*2.-1.,0.,1.);gl_PointSize=ech*(g.z*g.z*g.z*11.+1.6);o=(.14+.5*pow(.5+.5*sin(t*(.4+g.w)+g.x*50.),2.))*smoothstep(0.,.12,p.y)*smoothstep(1.,.75,p.y)*mix(1.,.32,g.z);k=g.w;}`;
const FP = `precision mediump float;varying float o;varying float k;uniform vec3 c1,c2;uniform float op;void main(){float r=length(gl_PointCoord-.5)*2.;float a=smoothstep(1.,.35,r)*o*op;gl_FragColor=vec4(mix(c1,c2,k)*a,a*.25);}`;

export class Decor {
  /* hote : élément qui reçoit le décor (il le remplit) */
  constructor(hote, { calage = 0.5 } = {}) {
    this.hote = hote; this.calage = calage; this.calme = calme(); this.nom = null; this.t0 = performance.now(); this.t = 40;
    this.e = { front: -1, avance: 0, voile: 0, etat: 0, onde: 0 }; this.pan = [0, 0]; this.cible = [0, 0]; this.qualite = 1; this.lent = 0; this.file = Promise.resolve();
    this.toile = document.createElement("canvas"); this.toile.className = "decor-toile"; this.toile.setAttribute("aria-hidden", "true"); hote.append(this.toile);
    if (!this.demarrerGL()) { this.toile.remove(); this.simple = true; return; }
    this.toile.addEventListener("webglcontextlost", (ev) => { ev.preventDefault(); this.perdu = true; });
    this.toile.addEventListener("webglcontextrestored", () => { this.perdu = false; this.demarrerGL(); const n = this.nom; if (n) this.installer(n).catch(() => {}); });
    if (!this.calme) {
      addEventListener("pointermove", (ev) => { if (ev.pointerType !== "touch") this.cible = [ev.clientX / innerWidth - .5, .5 - ev.clientY / innerHeight]; }, { passive: true });
      addEventListener("deviceorientation", (ev) => { if (ev.gamma != null) this.cible = [Math.max(-.5, Math.min(.5, ev.gamma / 50)), Math.max(-.5, Math.min(.5, (ev.beta - 45) / 60))]; }, { passive: true });
    }
    this.visible = true;
    if ("IntersectionObserver" in window) new IntersectionObserver((l) => { this.visible = l[l.length - 1].isIntersecting; }).observe(hote);
    this.boucle = this.boucle.bind(this); requestAnimationFrame(this.boucle);
  }
  demarrerGL() {
    const gl = this.toile.getContext("webgl", { alpha: false, antialias: false, powerPreference: "high-performance", failIfMajorPerformanceCaveat: !location.hash.includes("webgl") });
    if (!gl) return false; this.gl = gl;
    const prog = (vs, fs) => {
      const p = gl.createProgram();
      for (const [ty, s] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) { const o = gl.createShader(ty); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) { console.warn(gl.getShaderInfoLog(o)); return null; } gl.attachShader(p, o); }
      gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) return null;
      const u = {}; for (let i = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS) - 1; i >= 0; i--) { const n = gl.getActiveUniform(p, i).name; u[n] = gl.getUniformLocation(p, n); }
      return { p, u };
    };
    this.p1 = prog(VS, FS); this.p2 = prog(VQ, FQ); this.p3 = prog(VP, FP); if (!this.p1 || !this.p2 || !this.p3) return false;
    this.carre = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, this.carre); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    this.nbP = 70; const g = new Float32Array(this.nbP * 4); let s = 7; for (let i = 0; i < g.length; i++) { s = (s * 16807) % 2147483647; g[i] = s / 2147483647; }
    this.grains = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, this.grains); gl.bufferData(gl.ARRAY_BUFFER, g, gl.STATIC_DRAW);
    this.vide = this.texture(null); this.tex = {}; return true;
  }
  texture(img) {
    const gl = this.gl, t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
    if (img) gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img); else gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([0, 0, 0, 0]));
    for (const [k, v] of [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
    return t;
  }
  async installer(nom) {
    const l = fichiers(nom), cles = Object.keys(l), imgs = await Promise.all(cles.map(k => charger(l[k])));
    const neuf = {}; cles.forEach((k, i) => { neuf[k] = this.texture(k === "MA" || k === "MB" ? matieres(imgs[i]) : imgs[i]); });
    Object.values(this.tex).forEach(x => this.gl.deleteTexture(x)); this.tex = neuf; this.nom = nom; this.d = DECORS[nom];
  }

  /* ───── commandes : elles s'enchaînent, une à la fois ───── */
  enFile(f) { this.file = this.file.then(f, f); return this.file; }
  /* affiche un site ; etat : 0 = à convertir, 1 = converti, valeur intermédiaire = conversion partielle */
  poser(nom, etat = 0) {
    return this.enFile(async () => {
      if (this.simple) return this.poserSimple(nom, etat);
      const premiere = !this.nom; await this.installer(nom); this.regler(etat);
      if (premiere) { this.toile.classList.add("prete"); if (!this.calme) { await this.animer(1800, k => { this.e.voile = (1 - doux(k)) * .85; this.e.avance = .10 * (1 - doux(k)); }); } }
    });
  }
  regler(etat) { this.e.onde = 0; this.e.etat = etat >= .5 ? 1 : 0; this.e.front = etat <= 0 ? -1 : etat >= 1 ? 3 : .15 + etat * 1.0; }
  /* la conversion part du point d'intérêt et gagne toute l'image */
  convertir(ms = 3200, jusqua = 1) {
    return this.enFile(async () => {
      if (this.simple) return this.poserSimple(this.nom, jusqua, true);
      if (this.calme) { this.toile.classList.add("fondu"); await attendre(350); this.regler(jusqua); this.toile.classList.remove("fondu"); return attendre(400); }
      const fin = jusqua >= 1 ? 1.75 : .15 + jusqua * 1.0;
      await this.animer(ms, k => { const q = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; this.e.front = -.25 + (fin + .25) * q; this.e.etat = lisse(.15, .8, k); this.e.avance = .045 * Math.sin(Math.PI * k); this.e.onde = lisse(0, .08, k) * (1 - lisse(.82, 1, k)); });
      this.regler(jusqua);
    });
  }
  /* la caméra avance, la brume dorée se referme, puis s'ouvre sur le site suivant */
  voyager(nom, etat = 0, auMilieu) {
    return this.enFile(async () => {
      const pret = this.simple ? null : Promise.all(Object.values(fichiers(nom)).map(charger));
      if (this.simple) { auMilieu && auMilieu(); return this.poserSimple(nom, etat); }
      if (this.calme) { this.toile.classList.add("fondu"); await attendre(350); await this.installer(nom); this.regler(etat); auMilieu && auMilieu(); this.toile.classList.remove("fondu"); return attendre(300); }
      await this.animer(1500, k => { const q = k * k; this.e.avance = .52 * q; this.e.voile = lisse(.10, .95, k); });
      try { await pret; await this.installer(nom); } finally { this.regler(etat); auMilieu && auMilieu(); }
      await this.animer(2100, k => { const q = 1 - Math.pow(1 - k, 3); this.e.avance = -.16 * (1 - q); this.e.voile = 1 - lisse(.0, .72, k); });
      this.e.avance = 0; this.e.voile = 0;
    });
  }
  /* « vite » (bouton Passer) : le reste de la séquence défile six fois plus vite */
  animer(ms, f) { return new Promise(ok => { let k = 0, av = performance.now(); const pas = () => { const m = performance.now(); k = Math.min(1, k + (m - av) * (this.vite ? 6 : 1) / ms); av = m; f(k); k < 1 ? (document.hidden ? setTimeout(pas, 60) : requestAnimationFrame(pas)) : ok(); }; requestAnimationFrame(pas); }); }
  async poserSimple(nom, etat, onde = false) {
    const i = await charger(`${nom}-${etat >= .5 ? "apres" : "avant"}${etat < .5 && DECORS[nom].plume ? "-fixe" : ""}`), n = i.cloneNode(); n.className = "decor-image" + (onde && !this.calme ? " onde" : ""); n.style.setProperty("--fx", DECORS[nom].foyer[0] * 100 + "%"); n.style.setProperty("--fy", DECORS[nom].foyer[1] * 100 + "%"); n.alt = ""; n.style.objectPosition = `${this.positionX(nom) * 100}% 50%`; this.hote.append(n); void n.offsetWidth; n.classList.add("prete");
    const vieux = [...this.hote.querySelectorAll(".decor-image")].slice(0, -1); await attendre(this.calme ? 0 : onde ? 2600 : 1100); vieux.forEach(x => x.remove()); this.nom = nom;
  }
  positionX(nom) { return DECORS[nom].foyer[0]; }

  /* ───── dessin ───── */
  boucle(m) {
    requestAnimationFrame(this.boucle);
    if (this.perdu || !this.nom || document.hidden || !this.visible) { this.der = m; return; }
    const dt = Math.min(.1, (m - (this.der || m)) / 1000);
    if (dt > 0 && this.economie && dt < (this.tresLent ? .09 : .024)) return;      // appareils tactiles : environ 30 images par seconde ; très lents : une dizaine
    this.der = m; if (!this.calme) this.t += dt;
    if (this.calme && this.dessine === `${this.nom}${this.e.front}${this.hote.clientWidth}x${this.hote.clientHeight}`) return;
    this.mesurer(dt); for (const i of [0, 1]) this.pan[i] += (this.cible[i] - this.pan[i]) * Math.min(1, dt * 2.2);
    this.dessiner(); this.dessine = `${this.nom}${this.e.front}${this.hote.clientWidth}x${this.hote.clientHeight}`;
  }
  mesurer(dt) {   // si l'appareil peine, on réduit la finesse du dessin
    if (dt > .045) this.lent += 1; else this.lent = Math.max(0, this.lent - .25);
    if (this.lent > 24) { this.lent = 0; if (this.qualite > .45) this.qualite *= .75; else this.economie = this.tresLent = true; }
  }
  cadrer() {
    const h = this.hote, L = h.clientWidth || 1, H = h.clientHeight || 1, r = Math.min(devicePixelRatio || 1, 1.5) * this.qualite, w = Math.round(Math.min(1920, L * r)), hh = Math.round(w * H / L);
    this.economie = this.tresLent || matchMedia("(hover: none)").matches;
    if (this.toile.width !== w || this.toile.height !== hh) { this.toile.width = w; this.toile.height = hh; }
    const ri = 16 / 9, rc = L / H, m = .955; let sx = m, sy = m; if (rc > ri) sy = m * ri / rc; else sx = m * rc / ri;
    const fx = this.d.foyer[0], cx = Math.min(1 - .0225 - sx / 2, Math.max(.0225 + sx / 2, rc > ri * .92 ? .5 : fx + (.5 - this.calage) * sx)), fy = 1 - this.d.foyer[1], cy = Math.min(1 - .0225 - sy / 2, Math.max(.0225 + sy / 2, rc > ri ? .5 + (fy - .5) * .3 : .5));
    return [cx - sx / 2, cy - sy / 2, sx, sy];
  }
  dessiner() {
    const gl = this.gl, d = this.d, e = this.e, c = this.cadrer(), u = this.p1.u, T = this.tex, t = this.t;
    const derive = this.calme ? 0 : 1, pan = [(-this.pan[0] * .032 + Math.sin(t * .13) * .0045 * derive), (-this.pan[1] * .018 + Math.cos(t * .10) * .0022 * derive)], fo = [d.foyer[0], 1 - d.foyer[1]];
    gl.viewport(0, 0, this.toile.width, this.toile.height); gl.disable(gl.BLEND); gl.useProgram(this.p1.p); gl.bindBuffer(gl.ARRAY_BUFFER, this.carre); gl.enableVertexAttribArray(0); gl.bindAttribLocation(this.p1.p, 0, "a"); const la = gl.getAttribLocation(this.p1.p, "a"); gl.enableVertexAttribArray(la); gl.vertexAttribPointer(la, 2, gl.FLOAT, false, 0, 0);
    ["A", "B", "MA", "MB", "P", "F"].forEach((k, i) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, T[k] || this.vide); gl.uniform1i(u[k], i); });
    gl.uniform4fv(u.cadre, c); gl.uniform2fv(u.foyer, fo); gl.uniform2fv(u.pan, pan); gl.uniform2f(u.soleil, d.soleil[0], 1 - d.soleil[1]); gl.uniform3fv(u.airA, d.air[0]); gl.uniform3fv(u.airB, d.air[1]);
    const z = d.plume; gl.uniform4f(u.zoneP, z ? z[0] : 0, z ? 1 - z[3] : 0, z ? z[2] - z[0] : 0, z ? z[3] - z[1] : 0);
    gl.uniform1f(u.t, t); gl.uniform1f(u.front, e.front); gl.uniform1f(u.avance, e.avance); gl.uniform1f(u.voile, e.voile); gl.uniform1f(u.fumee, z ? 1 - lisse(-.2, .35, e.front) * 1 : 0); gl.uniform1f(u.mouv, this.calme ? 0 : 1); gl.uniform1f(u.etat, e.etat); gl.uniform1f(u.onde, e.onde);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    /* position à l'écran d'un point de l'image, compte tenu du relief et de l'avancée */
    const ecran = (x, y, pres) => { const k = e.avance * (.16 + pres * .9), q = [x, 1 - y].map((p, i) => (p - pan[i] * (pres - .28) - fo[i] * k) / (1 - k)); return [(q[0] - c[0]) / c[2], (q[1] - c[1]) / c[3], 1 / (1 - k)]; };
    const passe = (x, y, pres) => lisse(0, .22, e.front - (Math.hypot((x - d.foyer[0]) * 1.78, y - d.foyer[1]) * .8 + (1 - pres) * .30));
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); const q = this.p2.u; gl.useProgram(this.p2.p); const lb = gl.getAttribLocation(this.p2.p, "a"); gl.enableVertexAttribArray(lb); gl.vertexAttribPointer(lb, 2, gl.FLOAT, false, 0, 0); gl.activeTexture(gl.TEXTURE0); gl.uniform1i(q.T, 0);
    const clair = 1 - lisse(.25, .75, e.voile);
    if (d.anim && clair > .01) {
      const [x0, y0, x1, y1] = d.anim.zone, pr = d.anim.pres, im = Math.floor(this.calme ? 0 : t * d.anim.ips) % d.anim.n, col = im % d.anim.col, lig = Math.floor(im / d.anim.col), W = 1 / d.anim.col, Hh = 1 / d.anim.lig, [x, y, k] = ecran((x0 + x1) / 2, (y0 + y1) / 2, pr);
      const w = passe((x0 + x1) / 2, (y0 + y1) / 2, pr); gl.uniform4f(q.pos, x, y, (x1 - x0) / 2 / c[2] * k, (y1 - y0) / 2 / c[3] * k); gl.uniform2f(q.rot, 1, 0); gl.uniform2f(q.asp, 1, 1); gl.uniform4f(q.tuile, col * W, 1 - (lig + 1) * Hh, W, Hh); gl.uniform4f(q.teinte, 0, 0, 0, 0);
      for (const [tx, o] of [[T.QA, w < .99 ? 1 : 0], [T.QB, w]]) if (o > .01) { gl.bindTexture(gl.TEXTURE_2D, tx); gl.uniform1f(q.op, o * clair); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); }
    }
    if (T.E && clair > .01) {
      gl.bindTexture(gl.TEXTURE_2D, T.E); gl.uniform4f(q.tuile, 0, 0, 1, 1); const rap = this.toile.width / this.toile.height;
      d.eol.forEach(([ex, ey, r, br, cr, cv, cb], i) => {
        const o = passe(ex, ey, .02) * clair; if (o < .01) return; const [x, y, k] = ecran(ex, ey, .02), a = t * (.85 + (i % 3) * .13) + i * 1.9, rx = r / c[2] * k, ry = r * 16 / 9 / c[3] * k;
        gl.uniform4f(q.pos, x, y, rx, ry); gl.uniform2f(q.rot, Math.cos(a), Math.sin(a)); gl.uniform2f(q.asp, ry / rx, rx / ry); gl.uniform4f(q.teinte, cr, cv, cb, br); gl.uniform1f(q.op, o); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      });
    }
    if (!this.calme) {   // poussières dorées dans la lumière
      const p = this.p3.u; gl.useProgram(this.p3.p); gl.blendFunc(gl.ONE, gl.ONE); gl.bindBuffer(gl.ARRAY_BUFFER, this.grains); const lg = gl.getAttribLocation(this.p3.p, "g"); gl.enableVertexAttribArray(lg); gl.vertexAttribPointer(lg, 4, gl.FLOAT, false, 0, 0);
      gl.uniform1f(p.t, t); gl.uniform1f(p.ech, this.toile.height / 720); gl.uniform2fv(p.pan, pan); const w = lisse(0, 1, e.front); gl.uniform3f(p.c1, 1, .74 + .1 * w, .42 + .1 * w); gl.uniform3f(p.c2, .98 - .25 * w, .82 + .16 * w, .58); gl.uniform1f(p.op, (.42 + .25 * w) * (1 - e.voile * .6)); gl.drawArrays(gl.POINTS, 0, this.nbP);
    }
  }
}
