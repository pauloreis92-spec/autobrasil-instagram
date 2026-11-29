function aguia(x,y,s,o){o=o||{};const t=o.t||0,talk=o.talk?Math.abs(Math.sin(t*13))*16:0,wing=o.wave?Math.sin(t*6)*22:Math.sin(t*1.5)*3,blink=(t%3.2)<0.12,lk=o.look||0,cb=o.curious?-12:0;
const asa=`<path d="M0 0 Q-70 10 -120 70 L-150 150 L-118 128 L-128 185 L-92 150 L-92 205 L-60 160 Q-20 110 0 70Z" fill="#1E3A8A"/><path d="M-30 40 Q-70 60 -100 110" stroke="#3B82F6" stroke-width="8" fill="none" stroke-linecap="round"/>`;
return `<g transform="translate(${x},${y+Math.sin(t*2)*4}) scale(${s})">
<ellipse cx="0" cy="255" rx="125" ry="16" fill="rgba(0,0,0,.15)"/>
<path d="M-45 215 q-5 30 -22 34 h44 q-14 -6 -10 -34z M45 215 q5 30 22 34 h-44 q14 -6 10 -34z" fill="#F59E0B"/>
<g transform="translate(-88,40) rotate(${-wing})">${asa}</g>
<g transform="translate(88,40) scale(-1,1) rotate(${-wing})">${asa}</g>
<path d="M-95 70 Q-110 220 0 235 Q110 220 95 70 Q60 20 0 22 Q-60 20 -95 70Z" fill="#1E40AF"/>
<path d="M-50 90 Q0 70 50 90 Q40 200 0 210 Q-40 200 -50 90Z" fill="#DBEAFE"/>
<path d="M-30 110 q15 10 30 0 q15 10 30 0 M-25 140 q12 10 25 0 q12 10 25 0" stroke="#93C5FD" stroke-width="5" fill="none"/>
<path d="M-90 -10 Q-100 -110 -10 -128 L-30 -150 L5 -132 L10 -160 L35 -128 Q100 -110 92 -10 Q90 50 0 62 Q-88 50 -90 -10Z" fill="#FFFFFF"/>
<path d="M-90 -10 Q-96 -60 -70 -95 Q-78 -50 -60 -30Z" fill="#E2E8F0"/>
<path d="M-62 ${-72+cb} Q-38 ${-84+cb} -14 ${-70+cb}" stroke="#0F172A" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M62 -72 Q38 -84 14 -70" stroke="#0F172A" fill="none" stroke-width="10" stroke-linecap="round"/>
${blink?'<path d="M-52 -38 h32 M20 -38 h32" stroke="#0F172A" stroke-width="7" stroke-linecap="round"/>':
`<ellipse cx="-36" cy="-38" rx="20" ry="22" fill="#FDE68A" stroke="#0F172A" stroke-width="4"/><ellipse cx="36" cy="-38" rx="20" ry="22" fill="#FDE68A" stroke="#0F172A" stroke-width="4"/>
<circle cx="${-33+lk}" cy="-36" r="11" fill="#0F172A"/><circle cx="${39+lk}" cy="-36" r="11" fill="#0F172A"/><circle cx="${-30+lk}" cy="-40" r="4" fill="#fff"/><circle cx="${42+lk}" cy="-40" r="4" fill="#fff"/>`}
<path d="M-30 ${-14+talk*0.3} Q0 ${30+talk} 30 ${-14+talk*0.3} Q0 ${8+talk} -30 ${-14+talk*0.3}Z" fill="#B45309"/>
<path d="M-32 -16 Q-30 -34 0 -36 Q30 -34 32 -16 Q30 10 12 26 Q4 44 -6 50 Q-2 30 -8 26 Q-30 10 -32 -16Z" fill="#F59E0B"/>
<path d="M-14 -24 q6 -3 10 0 M4 -24 q6 -3 10 0" stroke="#B45309" stroke-width="3" fill="none"/>
</g>`}
