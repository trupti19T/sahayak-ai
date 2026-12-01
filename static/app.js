const config={jana:{name:'JanaSahayak',intro:'Understand public-service forms and prepare before you visit an office.',suggestions:['Explain a government form','Prepare a document checklist']},dukaan:{name:'DukaanDost',intro:'Keep simple voice-first records for sales, credit and stock.',suggestions:['Record a sale','Track customer udhaar','Check low stock']},namma:{name:'NammaCare',intro:'Make everyday digital information easier to understand and act on.',suggestions:['Explain a message','Make a reminder','Guide me through a phone task']}};

let active='jana';
const $=s=>document.querySelector(s);
const messages=$('#messages');

function addBubble(text,kind){const el=document.createElement('div');
el.className='bubble '+kind;
el.textContent=text;
messages.appendChild(el);
messages.scrollTop=messages.scrollHeight;
}
function selectPillar(key){active=key;
document.querySelectorAll('.pillar').forEach(b=>b.classList.toggle('selected',b.dataset.pillar===key));
$('#helper-title').textContent=config[key].name;
$('#helper-intro').textContent=config[key].intro;
$('#chat-name').textContent=config[key].name;
messages.innerHTML='';
addBubble(key==='jana'?'ನಮಸ್ಕಾರ! ನಿಮಗೆ ಯಾವ ಸಹಾಯ ಬೇಕು?':key==='dukaan'?'ನಮಸ್ಕಾರ! ನಿಮ್ಮ ಅಂಗಡಿಯ ಕೆಲಸದಲ್ಲಿ ಹೇಗೆ ಸಹಾಯ ಮಾಡಲಿ?':'ನಮಸ್ಕಾರ! ಯಾವ ಡಿಜಿಟಲ್ ಕೆಲಸದಲ್ಲಿ ಸಹಾಯ ಬೇಕು?','bot');
const s=$('#suggestions');
s.innerHTML='';
config[key].suggestions.forEach(t=>{const b=document.createElement('button');
b.textContent=t;
b.onclick=()=>send(t);
s.appendChild(b);
});
}
document.querySelectorAll('.pillar').forEach(b=>b.addEventListener('click',()=>{selectPillar(b.dataset.pillar);$('#how').scrollIntoView({behavior:'smooth',block:'start'});}));

async function send(value){const text=(value||$('#question').value).trim();
if(!text)return;
$('#question').value='';
addBubble(text,'user');
try{const r=await fetch('/api/assist',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({pillar:active,text})});
const data=await r.json();
if(!r.ok)throw new Error(data.error||'Request failed');
addBubble(data.answer,'bot');
speak(data.answer);
}catch(e){addBubble('Sorry, I could not process that. Please try again.','bot');
}}
$('#send').addEventListener('click',()=>send());
$('#question').addEventListener('keydown',e=>{if(e.key==='Enter')send();
});

function speak(text){if(!('speechSynthesis'in window))return;
const u=new SpeechSynthesisUtterance(text);
u.lang='kn-IN';
speechSynthesis.cancel();
speechSynthesis.speak(u);
}
$('#mic').addEventListener('click',()=>{const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
if(!SR){$('#mic-status').textContent='Speech recognition is not supported in this browser. You can type your question instead.';
return;
}const rec=new SR();
rec.lang='kn-IN';
rec.interimResults=false;
rec.onstart=()=>$('#mic-status').textContent='Listening…';
rec.onerror=()=>$('#mic-status').textContent='Microphone or Kannada speech recognition unavailable. Please type instead.';
rec.onresult=e=>{const said=e.results[0][0].transcript;
$('#question').value=said;
$('#mic-status').textContent='Heard: '+said;
send(said);
};
rec.onend=()=>{};
rec.start();
});
