// web/app.js
const API_BASE = "http://127.0.0.1:8000";

async function fetchInventory(){
  try{
    const res = await fetch(`${API_BASE}/inventory/all`);
    if(!res.ok) throw new Error("Inventory fetch failed");
    const data = await res.json();
    renderInventory(data);
  }catch(e){
    document.getElementById("inventory-list").innerText = "Failed to load inventory. Is backend running?";
    console.error(e);
  }
}

function renderInventory(items){
  const container = document.getElementById("inventory-list");
  if(!items || items.length === 0){
    container.innerHTML = "<div style='color:#cbd5e1'>No inventory yet. Use API to add items.</div>";
    return;
  }
  container.innerHTML = "";
  items.forEach(it=>{
    const d = document.createElement("div");
    d.className = "inv-card";
    d.innerHTML = `<h3>${escapeHtml(it.name)}</h3>
                   <p>Brand: ${escapeHtml(it.brand || "-")}</p>
                   <p>Qty: ${it.quantity} ${escapeHtml(it.unit||"units")}</p>
                   <p>Batch: ${escapeHtml(it.batch||"-")}</p>`;
    container.appendChild(d);
  });
}

function escapeHtml(s){ if(!s) return ""; return s.replace(/[&<>"']/g, c=>({ '&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;' }[c])) }

async function sendMessage(text){
  appendMessage(text, "user");
  try{
    const res = await fetch(`${API_BASE}/chatbot/query`, {
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body: JSON.stringify({ message: text })
    });
    if(res.status === 422){
      appendMessage("Bad input to chatbot (422). Send non-empty string.", "bot");
      return;
    }
    const data = await res.json();
    appendMessage(data.reply || "No reply (empty).", "bot");
  }catch(e){
    appendMessage("Chatbot error: " + (e.message || e), "bot");
  }
}

function appendMessage(text, who){
  const messages = document.getElementById("messages");
  const el = document.createElement("div");
  el.className = "msg " + (who === "user" ? "user" : "bot");
  el.innerText = text;
  messages.appendChild(el);
  messages.scrollTop = messages.scrollHeight;
}

document.getElementById("sendBtn").addEventListener("click", ()=>{
  const v = document.getElementById("msg").value.trim();
  if(!v) return;
  document.getElementById("msg").value = "";
  sendMessage(v);
});

document.getElementById("msg").addEventListener("keypress", (e)=>{
  if(e.key === "Enter") {
    document.getElementById("sendBtn").click();
  }
});

// initial
fetchInventory();
