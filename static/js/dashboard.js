
async function loadFinance(){
  const res = await fetch('/api/finance/monthly');
  const data = await res.json();
  const labels = data.map(d => `${d.year}-${String(d.month).padStart(2,'0')}`);
  const amounts = data.map(d => d.amount);
  const ctx = document.getElementById('financeChart').getContext('2d');
  const gradient = ctx.createLinearGradient(0,0,0,180);
  gradient.addColorStop(0, getComputedStyle(document.documentElement).getPropertyValue('--csir-blue').trim());
  gradient.addColorStop(1, 'transparent');
  new Chart(ctx, { type:'line', data:{ labels, datasets:[{ label:'Amount Disbursed (₹)', data:amounts, fill:true, backgroundColor:gradient, borderColor:getComputedStyle(document.documentElement).getPropertyValue('--csir-deep').trim(), tension:0.3 }] }, options:{ responsive:true, plugins:{ legend:{ display:true } }, scales:{ y:{ ticks:{ callback:v=>'₹'+v.toLocaleString() } } } } });
}
loadFinance();
async function loadPensioners(){
  const res = await fetch('/api/pensioners/');
  const rows = await res.json();
  const byStatus = rows.reduce((acc,r)=>{ acc[r.status]=(acc[r.status]||0)+1; return acc; },{});
  const html = `
    <table class="card" aria-label="Pensioners list"><thead><tr><th>Name</th><th>Emp No</th><th>Status</th></tr></thead>
      <tbody>${rows.map(r=>`<tr><td>${r.name}</td><td>${r.emp_no||''}</td><td>${r.status}</td></tr>`).join('')}</tbody>
    </table>
    <p><strong>Summary:</strong> Active: ${byStatus['Active']||0} • Family: ${byStatus['Family']||0} • Stopped: ${byStatus['Stopped']||0}</p>`;
  document.getElementById('pensioners-table').innerHTML = html;
}
loadPensioners();
