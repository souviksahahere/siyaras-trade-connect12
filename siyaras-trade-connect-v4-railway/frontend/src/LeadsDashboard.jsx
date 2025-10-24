import React, {useState, useEffect} from 'react';
export default function LeadsDashboard(){
  const [hs, setHs] = useState('100630');
  const [leads, setLeads] = useState([]);
  const [linkedin, setLinkedin] = useState(false);
  const [hslist, setHslist] = useState({});
  useEffect(()=>{ fetch('/api/hslist').then(r=>r.json()).then(j=>setHslist(j)); },[]);
  const fetchLeads = async ()=>{ const q = `/api/enrich?hs=${hs}&linkedin=${linkedin?1:0}`; const res = await fetch(q); const data = await res.json(); setLeads(data || []); };
  const exportCSV = ()=>{ if(!leads.length) return; const keys = Object.keys(leads[0]); const rows = [keys.join(',')].concat(leads.map(l=>keys.map(k=>('"'+(l[k]||'')+'"')).join(','))); const blob = new Blob([rows.join('\n')], {type:'text/csv'}); const url = URL.createObjectURL(blob); const a = document.createElement('a'); a.href = url; a.download = 'siyaras_leads.csv'; a.click(); };
  return (<div className='container'><div className='controls'><label>HS Code:<select value={hs} onChange={e=>setHs(e.target.value)}>{Object.keys(hslist).length===0 ? <option>Loading...</option> : Object.entries(hslist).map(([code,desc])=> <option key={code} value={code}>{code} - {desc}</option>)}</select></label><label><input type='checkbox' checked={linkedin} onChange={e=>setLinkedin(e.target.checked)} /> Suggest LinkedIn URLs</label><button onClick={fetchLeads}>Fetch Leads</button><button onClick={exportCSV}>Export CSV</button></div><div className='table-wrapper'><table><thead><tr><th>Company</th><th>City</th><th>Website</th><th>Source</th><th>LinkedIn</th></tr></thead><tbody>{leads.map((l,i)=>(<tr key={i}><td>{l.Company}</td><td>{l.City}</td><td>{l.Website}</td><td>{l.Source}</td><td>{l.linkedin_url ? <a href={l.linkedin_url} target='_blank' rel='noreferrer'>Open</a> : ''}</td></tr>))}</tbody></table></div></div>); }
