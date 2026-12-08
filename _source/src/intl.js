/* الجوال الدولي: تعبئة مفتاح الدولة المختارة وإلزامه، وتنبيه غير السعودية */
function mkPhone(v){return v.replace(/[٠-٩]/g,function(c){return c.charCodeAt(0)-1632}).replace(/[\s().-]/g,'').replace(/^00/,'+')}
function mkIntl(sel,input,note){
 var last='';
 function dial(){return sel.options[sel.selectedIndex].getAttribute('data-dial')}
 function sync(){var v=mkPhone(input.value),code='+'+dial();if(!v||v===last)input.value=code;last=code;input.placeholder=code+(dial()==='966'?'5XXXXXXXX':'XXXXXXXXX');if(note)note.hidden=sel.value==='SA'}
 sel.addEventListener('change',sync);sync();
 return {dial:dial,sync:sync,ok:function(v){return /^\+[1-9][0-9]{7,14}$/.test(v)&&!(v.indexOf('+'+dial())===0&&v.length<dial().length+7)}}
}
