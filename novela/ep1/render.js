const T=[0,7.5,15.8,25.3,30.5,42.6,50.5,54];window.TOTAL=54;
const TALK=[[0.3,15.3],[20.7,30.1],[30.8,35.7],[42.9,49.9]];
function talking(t){return TALK.some(([a,b])=>t>=a&&t<=b)}
const CAPS=[[0.3,"Oi, gente! Eu sou a Águia da Auto Brasil."],[3.3,"E hoje eu vou contar uma história... de geada!"],[7.7,"Lages, 6h40 da manhã. Geada no telhado."],[12.6,"E a Júlia? Ah... a Júlia já sabe o que vem por aí."],[16.0,"Ai, não... de novo não! Cadê esse ônibus?"],[20.7,"7h15. Spoiler: o ônibus... não veio."],[25.4,"7h40. O celular vibra... ih. É o chefe."],[30.8,"À noite, a Júlia faz as contas. Pela décima vez."],[36.0,"Filha... tá na hora de você ter o teu carro."],[39.7,"Mas pai... será que dá pra mim?"],[42.9,"Será que dá? Hmm... essa eu já sei como termina."],[46.6,"Mas só conto no próximo episódio!"],[50.5,""]];
function mini(t){return aguia(930,560,0.42,{t,talk:talking(t)})}
window.render=function(t){let sc=0;while(sc<6&&t>=T[sc+1])sc++;const lt=t-T[sc];let g='';const fade=Math.min(1,lt/0.4,(T[sc+1]-t)/0.4);
if(sc==0){g=`<rect width="1080" height="1920" fill="#F6F5F2"/><circle cx="540" cy="900" r="420" fill="#DBEAFE"/>${frost(t,40,'rgba(147,197,253,.8)')}${aguia(540,880,1.6,{t,talk:talking(t),wave:lt<2.5,curious:lt>3.3&&lt<5.5,look:lt>3.3&&lt<5.5?8:0})}`}
if(sc==1){g=`<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F9A8D4"/><stop offset="1" stop-color="#BFDBFE"/></linearGradient></defs><rect width="1080" height="1920" fill="#EADBC8"/>
<rect x="140" y="380" width="800" height="620" rx="12" fill="url(#a)"/>${[0,1,2,3].map(i=>`<path d="M${140+i*210} 1000 l100 -150 l100 150Z" fill="#E2E8F0"/><rect x="${160+i*210}" y="900" width="160" height="100" fill="#CBD5E1"/>`).join('')}
<g opacity=".9">${frost(t,40)}</g><rect x="130" y="370" width="820" height="640" rx="14" fill="none" stroke="#8B5E3C" stroke-width="26"/><rect x="530" y="380" width="20" height="620" fill="#8B5E3C"/>
<rect y="1100" width="1080" height="820" fill="#D9C2A5"/>${julia(540,1000+Math.sin(t*2)*3,1.35,{mug:1,t,blink:(lt%3)<0.15})}${mini(t)}`}
if(sc==2){g=`<rect width="1080" height="1920" fill="#CBD5E1"/><rect y="1180" width="1080" height="740" fill="#94A3B8"/><rect y="1160" width="1080" height="30" fill="#E2E8F0"/>
<rect x="800" y="720" width="18" height="480" fill="#475569"/><rect x="720" y="720" width="180" height="110" rx="14" fill="#2563EB"/><text x="810" y="792" font-family="Inter" font-weight="700" font-size="40" fill="#fff" text-anchor="middle">PONTO</text>
${frost(t,60)}${julia(420,800,1.35,{shiver:1,t,sad:1})}
${[0,1].map(i=>{const k=(lt*0.8+i/2)%1;return `<circle cx="${470+k*90}" cy="${790-k*40}" r="${18+k*30}" fill="rgba(255,255,255,${0.6*(1-k)})"/>`}).join('')}
<g transform="translate(300,560)"><circle r="80" fill="#fff" stroke="#0F172A" stroke-width="8"/><line x1="0" y1="0" x2="0" y2="-55" stroke="#0F172A" stroke-width="7" transform="rotate(${90+lt*8})"/><line x1="0" y1="0" x2="40" y2="0" stroke="#0F172A" stroke-width="9" transform="rotate(${lt*2})"/></g>${mini(t)}`}
if(sc==3){const v=lt>0.3&&lt<3?Math.sin(t*60)*6:0;g=`<rect width="1080" height="1920" fill="#1E293B"/>${frost(t,30,'rgba(255,255,255,.25)')}
<g transform="translate(${540+v},860)"><rect x="-230" y="-420" width="460" height="860" rx="60" fill="#0F172A" stroke="#334155" stroke-width="10"/><rect x="-205" y="-380" width="410" height="780" rx="30" fill="#F8FAFC"/>
<text x="0" y="-300" font-family="Inter" font-weight="600" font-size="30" fill="#64748B" text-anchor="middle">7:40</text>
<g opacity="${Math.min(1,Math.max(0,(lt-0.5)/0.4))}"><rect x="-180" y="-220" width="360" height="150" rx="24" fill="#E2E8F0"/><text x="-155" y="-170" font-family="Inter" font-weight="700" font-size="28" fill="#0F172A">Chefe</text><text x="-155" y="-120" font-family="Inter" font-size="30" fill="#334155">Júlia, atrasada de novo?</text></g></g>${mini(t)}`}
if(sc==4){const din=Math.min(1,Math.max(0,(lt-4.6)/0.9));g=`<rect width="1080" height="1920" fill="#3B2F2A"/><circle cx="540" cy="420" r="380" fill="rgba(253,224,71,.16)"/><path d="M500 200 h80 l40 90 h-160Z" fill="#FCD34D"/>
${julia(380,860,1.25,{sad:lt<9,smile:lt>=9.2,blink:(lt%2.5)<0.15})}<rect x="60" y="1250" width="960" height="40" rx="10" fill="#8B5E3C"/><rect x="120" y="1290" width="30" height="400" fill="#6B4226"/><rect x="930" y="1290" width="30" height="400" fill="#6B4226"/>
<g transform="translate(560,1190) rotate(-6)"><rect width="300" height="60" rx="6" fill="#fff"/><text x="20" y="42" font-family="Inter" font-weight="600" font-size="30" fill="#2563EB">R$ ??? / mês</text></g>
${dorival(1180-din*380,830,1.3,{smile:lt>5.4})}${mini(t)}`}
if(sc==5){const z=1+lt*0.02;g=`<rect width="1080" height="1920" fill="#F6F5F2"/><circle cx="540" cy="900" r="430" fill="#DBEAFE"/><g transform="translate(540,900) scale(${z}) translate(-540,-900)">${aguia(540,880,1.7,{t,talk:talking(t),curious:1,look:lt<3?10:-6})}</g>`}
if(sc==6){g=`<rect width="1080" height="1920" fill="#F6F5F2"/><text x="540" y="760" font-family="Inter" font-weight="600" font-size="34" letter-spacing="6" fill="#2563EB" text-anchor="middle">CONTINUA NO EPISÓDIO 2</text>
<text x="540" y="880" font-family="Inter" font-weight="600" font-size="84" fill="#0F172A" text-anchor="middle">O primeiro carro</text><text x="540" y="980" font-family="Inter" font-weight="600" font-size="84" fill="#2563EB" text-anchor="middle">da Júlia</text>
<text x="540" y="1090" font-family="Inter" font-size="38" fill="#475569" text-anchor="middle">Segue a gente pra não perder.</text><image href="LOGO" x="430" y="1180" width="220"/>`}
S.innerHTML=`<g opacity="${sc==6?1:fade}">${g}</g>`;TAG.style.display=sc==6?'none':'block';
let c='';for(const [a,b] of CAPS)if(t>=a)c=b;C.innerHTML=c&&sc<6?`<span>${c}</span>`:'';}
