
/* نصوص العناصر التي لا تقبل وسمين (خيارات، تلميحات، أسماء وصول، بدائل الصور) تتبع لغة الواجهة */
(function(){
var d=document.documentElement;
function run(){var l=d.getAttribute('lang')==='en'?'en':'ar';
 document.querySelectorAll('option[data-'+l+']').forEach(function(o){o.textContent=o.getAttribute('data-'+l)});
 [['alt','data-alt-'],['placeholder','data-ph-'],['aria-label','data-al-']].forEach(function(p){document.querySelectorAll('['+p[1]+l+']').forEach(function(e){e.setAttribute(p[0],e.getAttribute(p[1]+l))})})}
new MutationObserver(run).observe(d,{attributes:true,attributeFilter:['lang']});
document.addEventListener('DOMContentLoaded',run);run();
})();
