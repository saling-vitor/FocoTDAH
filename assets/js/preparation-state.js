/* Optional V4 preparation metadata, validated in the native backup contract. */
window.FocoV4State=(()=>{
 const obj=v=>!!v&&typeof v==='object'&&!Array.isArray(v),str=(v,n=500)=>typeof v==='string'&&v.length<=n,key=v=>str(v,160)&&v.length>0&&!['__proto__','constructor','prototype'].includes(v),date=v=>typeof v==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(v)&&!Number.isNaN(Date.parse(v+'T12:00:00Z'))&&new Date(v+'T12:00:00Z').toISOString().slice(0,10)===v;
 const record=(v,limit,fn)=>obj(v)&&Object.keys(v).length<=limit&&Object.entries(v).every(([k,r])=>key(k)&&fn(r,k));
 const defaults=()=>({reviews:{},context:{},log:[],planIds:[],profile:'normal'});
 function valid(v){if(v===undefined)return true;if(!obj(v)||Object.keys(v).some(k=>!['reviews','context','log','planIds','profile'].includes(k)))return false;return ['normal','low','deep'].includes(v.profile)&&record(v.reviews,100000,(r,k)=>obj(r)&&r.topic===k&&['hard','medium','easy'].includes(r.result)&&Number.isInteger(r.interval)&&r.interval>=1&&r.interval<=30&&date(r.next)&&date(r.date))&&record(v.context,10000,(r)=>obj(r)&&key(r.topic)&&str(r.step,500)&&[5,10,15,25,40,50].includes(r.minutes))&&Array.isArray(v.log)&&v.log.length<=100&&v.log.every(r=>obj(r)&&str(r.date,50)&&Number.isFinite(Date.parse(r.date))&&str(r.type,50)&&str(r.detail,500))&&Array.isArray(v.planIds)&&v.planIds.length<=21&&v.planIds.every(r=>obj(r)&&key(r.id)&&str(r.signature,2000))&&new Set(v.planIds.map(r=>r.id)).size===v.planIds.length}
 return {valid,defaults,read(v){return valid(v)&&v?JSON.parse(JSON.stringify(v)):defaults()}};
})();
