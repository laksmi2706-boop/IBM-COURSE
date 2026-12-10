const API = "http://127.0.0.1:5000";

const sampleRecords = [
  {duration:1.2,src_bytes:1200,dst_bytes:2400,packet_count:24,failed_logins:0},
  {duration:2.4,src_bytes:900,dst_bytes:1800,packet_count:18,failed_logins:0},
  {duration:0.2,src_bytes:950000,dst_bytes:120,packet_count:9000,failed_logins:18},
  {duration:3.1,src_bytes:1800,dst_bytes:3100,packet_count:32,failed_logins:1},
  {duration:0.1,src_bytes:800000,dst_bytes:80,packet_count:7500,failed_logins:25}
];

async function checkStatus(){
  const label = document.getElementById("connection");
  try{
    const response = await fetch(`${API}/api/status`);
    const data = await response.json();
    label.textContent = data.model_loaded ? "Backend online · AI model loaded" : "Backend online · model missing";
  }catch(error){ label.textContent = "Backend offline · start app.py"; }
}

function clearResults(){
  document.getElementById("total").textContent = "—";
  document.getElementById("normal").textContent = "—";
  document.getElementById("suspicious").textContent = "—";
  document.getElementById("results").innerHTML = '<tr><td colspan="8" class="empty">No analysis results yet.</td></tr>';
  document.getElementById("message").textContent = "Results cleared. Run an analysis to begin.";
}

async function analyze(){
  const button = document.getElementById("analyzeBtn");
  const message = document.getElementById("message");
  button.disabled = true;
  button.textContent = "Analyzing...";
  message.textContent = "Sending sample traffic to the Python AI backend...";
  try{
    const response = await fetch(`${API}/api/analyze`,{
      method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({records:sampleRecords})
    });
    const data = await response.json();
    if(!response.ok) throw new Error(data.error || "Request failed");
    document.getElementById("total").textContent = data.summary.total;
    document.getElementById("normal").textContent = data.summary.normal;
    document.getElementById("suspicious").textContent = data.summary.suspicious;
    document.getElementById("message").textContent = "Analysis completed. Review suspicious records before taking action.";
    document.getElementById("results").innerHTML = data.results.map(item => `
      <tr>
        <td>${item.record}</td><td>${item.duration}</td><td>${item.src_bytes.toLocaleString()}</td>
        <td>${item.dst_bytes.toLocaleString()}</td><td>${item.packet_count.toLocaleString()}</td>
        <td>${item.failed_logins}</td>
        <td><span class="badge ${item.status==="Normal"?"normal-b":"suspicious-b"}">${item.status}</span></td>
        <td>${item.risk}</td>
      </tr>`).join("");
  }catch(error){ message.textContent = `Error: ${error.message}. Check that the backend is running and the model is trained.`; }
  finally{button.disabled=false;button.textContent="▶ Analyze sample traffic";}
}
document.getElementById("analyzeBtn").addEventListener("click",analyze);
document.getElementById("clearBtn").addEventListener("click",clearResults);
checkStatus();
