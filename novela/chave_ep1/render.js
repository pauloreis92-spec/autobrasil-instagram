function lucas(x,y,s,o){o=o||{};const t=o.t||0,bob=o.walk?Math.abs(Math.sin(t*7))*-10:0,lg=o.walk?Math.sin(t*7)*14:0;return `<g transform="translate(${x},${y+bob}) scale(${s})">
<ellipse cx="0" cy="430" rx="110" ry="18" fill="rgba(0,0,0,.18)"/>
<g transform="rotate(${lg} -29 250)"><rect x="-46" y="250" width="34" height="170" rx="16" fill="#1E3A8A"/><rect x="-56" y="410" width="50" height="22" rx="10" fill="#F8FAFC"/></g>
<g transform="rotate(${-lg} 29 250)"><rect x="12" y="250" width="34" height="170" rx="16" fill="#1E3A8A"/><rect x="6" y="410" width="50" height="22" rx="10" fill="#F8FAFC"/></g>
<path d="M-85 95 Q0 65 85 95 L95 285 Q0 300 -95 285Z" fill="#334155"/><path d="M-40 90 Q0 130 40 90" stroke="#1E293B" stroke-width="8" fill="none"/>
<rect x="-35" y="190" width="70" height="40" rx="10" fill="#1E293B"/>
<rect x="-18" y="40" width="36" height="40" fill="#E0B48C"/><circle cx="0" cy="0" r="62" fill="#E0B48C"/>
<path d="M-64 -5 Q-66 -72 0 -72 Q66 -72 64 -5 Q58 -42 20 -46 Q-10 -30 -30 -46 Q-56 -40 -64 -5Z" fill="#1F1A17"/>
${o.blink?'<rect x="-30" y="-6" width="18" height="4" rx="2" fill="#1F2937"/><rect x="12" y="-6" width="18" height="4" rx="2" fill="#1F2937"/>':'<circle cx="-21" cy="-4" r="7" fill="#1F2937"/><circle cx="21" cy="-4" r="7" fill="#1F2937"/>'}
${o.confuso?'<path d="M-34 -24 L-10 -20" stroke="#1F1A17" stroke-width="6" stroke-linecap="round"/><path d="M10 -30 L34 -24" stroke="#1F1A17" stroke-width="6" stroke-linecap="round"/><ellipse cx="4" cy="30" rx="9" ry="11" fill="#7C2D12"/>':
o.decidido?'<path d="M-34 -20 L-10 -14" stroke="#1F1A17" stroke-width="7" stroke-linecap="round"/><path d="M34 -20 L10 -14" stroke="#1F1A17" stroke-width="7" stroke-linecap="round"/><path d="M-18 24 Q0 38 18 24" stroke="#7C2D12" stroke-width="5" fill="none" stroke-linecap="round"/>':
'<path d="M-20 22 Q0 44 20 22" stroke="#7C2D12" stroke-width="5" fill="none" stroke-linecap="round"/>'}
${o.chave?`<g transform="translate(110,150) rotate(-20)">${chave(0,0,0.5,t)}</g>`:''}
</g>`}
function chave(x,y,s,t){const g=0.5+0.5*Math.sin(t*3);return `<g transform="translate(${x},${y}) scale(${s})">
<circle cx="0" cy="0" r="${150+g*30}" fill="rgba(251,191,36,${0.12+g*0.1})"/>
<circle cx="-90" cy="0" r="70" fill="none" stroke="#D4A017" stroke-width="30"/><circle cx="-90" cy="0" r="28" fill="none" stroke="#B8860B" stroke-width="10"/>
<rect x="-25" y="-16" width="220" height="32" rx="8" fill="#D4A017"/><rect x="150" y="10" width="20" height="50" fill="#D4A017"/><rect x="110" y="10" width="20" height="38" fill="#D4A017"/>
<rect x="-25" y="-16" width="220" height="10" fill="#F5D76E" opacity=".7"/>
<g transform="translate(-160,40) rotate(25)"><rect x="-60" y="-10" width="120" height="80" rx="8" fill="#F1E3C6" stroke="#B8860B" stroke-width="4"/><text x="0" y="40" font-family="Inter" font-weight="700" font-size="36" fill="#7C2D12" text-anchor="middle">?</text></g>
</g>`}
function brilhos(t,n){let s='';for(let i=0;i<n;i++){const a=(t*0.8+i*0.37)%1,x=(i*173)%1080,y=(i*311)%1600+150;s+=`<circle cx="${x}" cy="${y}" r="${3+(i%3)*2}" fill="rgba(253,224,71,${(1-a)*0.8})"/>`}return s}
function dor2(x,y,s,o){const wink=o.wink;return dorival(x,y,s,{smile:1}).replace('<circle cx="24" cy="-4" r="5" fill="#1F2937"/>',wink?'<path d="M14 -4 h20" stroke="#1F2937" stroke-width="5" stroke-linecap="round"/>':'<circle cx="24" cy="-4" r="5" fill="#1F2937"/>')}
const T=[0,8.0,16.2,25.0,31.0,34.6,43.6,47];window.TOTAL=47;
const TALK=[[0.3,7.7],[8.2,15.9],[25.3,30.6],[34.8,43.0]];
function talking(t){return TALK.some(([a,b])=>t>=a&&t<=b)}
const CAPS=[[0.3,"Essa chave... mudou a vida de um rapaz de Lages."],[3.8,"E até hoje, pouca gente sabe o que ela abre."],[8.2,"18 anos do Lucas! Bolo, festa, a família toda..."],[12.2,"...e um presente meio estranho do vô Dorival."],[16.4,"Uma chave? Vô... é chave de quê?"],[19.7,"Ah, meu neto... isso aí só descobre quem seguir as pistas."],[25.3,"No bilhete, a primeira pista:"],[27.3,"\"Começa onde a cidade inteira se encontra.\""],[31.2,"Beleza, vô. Desafio aceito!"],[34.8,"E você? Sabe que lugar é esse?"],[37.2,"Comenta aí o seu palpite!"],[39.4,"Episódio 2 na quinta que vem. Segue a gente!"],[43.6,""]];
function mini(t){return aguia(930,560,0.42,{t,talk:talking(t)})}
window.render=function(t){let sc=0;while(sc<6&&t>=T[sc+1])sc++;const lt=t-T[sc];let g='';const fade=Math.min(1,lt/0.35,(T[sc+1]-t)/0.35);
if(sc==0){const z=0.9+lt*0.04;g=`<rect width="1080" height="1920" fill="#0F172A"/>${brilhos(t,30)}<g transform="translate(540,880) rotate(${Math.sin(t*0.8)*6}) scale(${z})">${chave(0,0,1.3,t)}</g>${aguia(170,1420,0.5,{t,talk:talking(t),curious:1,look:10})}`}
if(sc==1){g=`<rect width="1080" height="1920" fill="#FEF3C7"/><rect y="1180" width="1080" height="740" fill="#E7C9A0"/>
${[[160,420,'#2563EB'],[300,360,'#93C5FD'],[820,400,'#2563EB'],[940,470,'#BFDBFE']].map(([x,y,c],i)=>`<g transform="translate(${x},${y+Math.sin(t*2+i)*10})"><ellipse rx="60" ry="72" fill="${c}"/><path d="M0 72 q10 80 -6 160" stroke="#64748B" stroke-width="3" fill="none"/></g>`).join('')}
<text x="540" y="420" font-family="Inter" font-weight="700" font-size="70" fill="#2563EB" text-anchor="middle">PARABÉNS, LUCAS!</text>
<rect x="190" y="1180" width="700" height="34" rx="8" fill="#8B5E3C"/>
<g transform="translate(540,1080)"><rect x="-130" y="0" width="260" height="100" rx="14" fill="#F9A8D4"/><rect x="-130" y="0" width="260" height="26" rx="10" fill="#fff"/>
<text x="0" y="-20" font-family="Inter" font-weight="700" font-size="90" fill="#2563EB" text-anchor="middle">18</text>${[-40,40].map(x=>`<ellipse cx="${x}" cy="${-110+Math.sin(t*12+x)*3}" rx="10" ry="18" fill="#FBBF24"/>`).join('')}</g>
${lucas(330,780,1.1,{t,blink:(lt%3)<0.12})}${dor2(800,790,1.05,{})}
<g transform="translate(680,1020) rotate(${lt>5?-8:0})"><rect x="-55" y="-50" width="110" height="100" rx="10" fill="#2563EB"/><rect x="-10" y="-50" width="20" height="100" fill="#FBBF24"/><rect x="-55" y="-10" width="110" height="20" fill="#FBBF24"/></g>${mini(t)}`}
if(sc==2){g=`<rect width="1080" height="1920" fill="#FEF3C7"/><rect y="1180" width="1080" height="740" fill="#E7C9A0"/>${brilhos(t,12)}
${lucas(340,760,1.25,{t,confuso:lt<3.4,chave:1,blink:(lt%3)<0.12})}${dor2(800,770,1.15,{wink:lt>3.6&&(lt%1.6)<0.8})}
${lt>3.4?`<g opacity="${Math.min(1,(lt-3.4)/0.3)}"><rect x="420" y="430" width="600" height="190" rx="30" fill="#fff"/><path d="M780 618 l20 40 l25 -40Z" fill="#fff"/><text x="720" y="510" font-family="Inter" font-weight="600" font-size="40" fill="#0F172A" text-anchor="middle">Só descobre quem</text><text x="720" y="565" font-family="Inter" font-weight="600" font-size="40" fill="#2563EB" text-anchor="middle">seguir as pistas.</text></g>`:''}${mini(t)}`}
if(sc==3){const r=Math.min(1,lt/0.8);g=`<rect width="1080" height="1920" fill="#3B2F2A"/><g transform="translate(540,880) rotate(${-4+r*2}) scale(${0.85+r*0.15})">
<rect x="-380" y="-300" width="760" height="560" rx="10" fill="#FBF3DF"/>${[...Array(8)].map((_,i)=>`<line x1="-340" x2="340" y1="${-200+i*60}" y2="${-200+i*60}" stroke="#E8D9B5" stroke-width="3"/>`).join('')}
<text x="-320" y="-200" font-family="Inter" font-style="italic" font-weight="600" font-size="44" fill="#7C2D12">Pista 1:</text>
<text x="-320" y="-90" font-family="Inter" font-style="italic" font-size="50" fill="#1F2937">"Começa onde</text><text x="-320" y="-20" font-family="Inter" font-style="italic" font-size="50" fill="#1F2937">a cidade inteira</text><text x="-320" y="50" font-family="Inter" font-style="italic" font-size="50" fill="#1F2937">se encontra."</text>
<text x="300" y="200" font-family="Inter" font-style="italic" font-size="36" fill="#7C2D12" text-anchor="end">— Vô Dorival</text></g>
<g transform="translate(760,1230) rotate(-15)">${chave(0,0,0.45,t)}</g>${mini(t)}`}
if(sc==4){g=`<rect width="1080" height="1920" fill="#1E293B"/>${[0,1,2,3].map(i=>`<g><rect x="${120+i*260}" y="520" width="14" height="680" fill="#475569"/><circle cx="${127+i*260}" cy="510" r="26" fill="#FDE68A"/><circle cx="${127+i*260}" cy="510" r="90" fill="rgba(253,230,138,.12)"/></g>`).join('')}
<rect y="1200" width="1080" height="720" fill="#334155"/>${[...Array(6)].map((_,i)=>`<rect x="${((i*220-lt*300)%1320+1320)%1320-120}" y="1500" width="120" height="14" fill="#FDE68A" opacity=".6"/>`).join('')}
${lucas(540,780,1.3,{t,walk:1,decidido:1})}${mini(t)}`}
if(sc==5){g=`<rect width="1080" height="1920" fill="#F6F5F2"/><circle cx="540" cy="860" r="420" fill="#DBEAFE"/>${aguia(540,840,1.6,{t,talk:talking(t),curious:1,look:lt<4?10:-6,wave:lt>4.6&&lt<6.5})}
<text x="540" y="400" font-family="Inter" font-weight="700" font-size="58" fill="#0F172A" text-anchor="middle">Onde fica a</text><text x="540" y="470" font-family="Inter" font-weight="700" font-size="58" fill="#2563EB" text-anchor="middle">Pista 1?</text>`}
if(sc==6){g=`<rect width="1080" height="1920" fill="#F6F5F2"/><text x="540" y="720" font-family="Inter" font-weight="600" font-size="34" letter-spacing="6" fill="#2563EB" text-anchor="middle">CONTINUA NO EPISÓDIO 2</text>
<text x="540" y="850" font-family="Inter" font-weight="600" font-size="96" fill="#0F172A" text-anchor="middle">A Chave</text><text x="540" y="960" font-family="Inter" font-weight="600" font-size="96" fill="#2563EB" text-anchor="middle">Misteriosa</text>
<text x="540" y="1070" font-family="Inter" font-size="38" fill="#475569" text-anchor="middle">Comenta seu palpite e segue a gente.</text><image href="LOGO" x="430" y="1160" width="220"/>`}
S.innerHTML=`<g opacity="${sc==6?1:fade}">${g}</g>`;TAG.style.display=sc==6?'none':'block';TAG.textContent='A CHAVE MISTERIOSA · EP. 1';
let c='';for(const [a,b] of CAPS)if(t>=a)c=b;C.innerHTML=c&&sc<6?`<span>${c}</span>`:'';}
