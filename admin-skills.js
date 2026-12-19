/* ZEVIA Skills Engine v1 — Research / Sandbox / Fetch / Artifact / Memory / Auto-Router
   -------------------------------------------------------------------------------
   Note: Humari zevia-liquid-glass.html ek simple single-screen chat app hai (koi
   tabs / Artifacts-panel / voice-output nahi hai), isliye ye file us assumption
   pe adapt ki gayi hai — generated HTML/SVG "Artifacts tab" ki bajaye seedha ek
   "Preview kholo" button se naye tab me khulta hai (blob URL). Baaqi logic
   (research/sandbox/fetch/memory, auto-detect router) same hai. */
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  function APP() { return window.ZEVIA_APP || null; }
  function st() { var a = APP(); return a && a.state ? a.state : null; }
  function esc(s) {
    var a = APP();
    if (a && a.escapeHtml) return a.escapeHtml(s);
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]); });
  }
  function now() { var d = new Date(); return (d.getHours() + "").padStart(2, "0") + ":" + (d.getMinutes() + "").padStart(2, "0"); }
  function timeSpan() { return '<span class="msg-time">' + now() + "</span>"; }
  var DOTS = '<span class="typing-dots"><span></span><span></span><span></span></span>';

  function injectCSS() {
    if ($("zeviaSkillsCss")) return;
    var stl = document.createElement("style");
    stl.id = "zeviaSkillsCss";
    stl.textContent = "\n" +
      ".sk-btn{margin-top:8px;padding:6px 12px;border-radius:10px;border:1px solid rgba(255,255,255,.25);background:rgba(34,211,238,.18);color:#cffafe;font-size:12px;font-weight:700;cursor:pointer}\n" +
      ".sk-btn:active{transform:scale(.95)}\n";
    document.head.appendChild(stl);
  }

  /* ---------- Model + worker helpers ---------- */
  async function callChat(messages, opts) {
    opts = opts || {};
    var s = st(), a = APP();
    if (!s) throw new Error("App not ready");
    var body = {
      model: opts.model || s.modelName || "auto",
      messages: messages,
      temperature: opts.temperature != null ? opts.temperature : 0.4,
      max_tokens: opts.max_tokens || 1500,
      stream: false
    };
    if (opts.web) body.plugins = [{ id: "web" }];
    var url, headers;
    if (a.useWorker()) {
      url = s.workerUrl.replace(/\/$/, "") + "/api/chat";
      headers = a.workerHeaders();
      if (opts.web) headers["X-Zevia-Web"] = "1";
    } else {
      url = (s.apiBase || "https://openrouter.ai/api/v1") + "/chat/completions";
      headers = { "Content-Type": "application/json", "Authorization": "Bearer " + s.apiKey, "HTTP-Referer": "https://zevia.local", "X-Title": "ZEVIA" };
    }
    var res = await fetch(url, { method: "POST", headers: headers, body: JSON.stringify(body) });
    if (!res.ok) throw new Error("Model HTTP " + res.status);
    var data = await res.json();
    var msg = (data.choices && data.choices[0] && data.choices[0].message) || {};
    return { text: msg.content || "" };
  }

  async function workerPost(path, body) {
    var a = APP(), s = st();
    if (!a || !a.useWorker()) throw new Error("Worker URL Settings (⚙) mein set karein");
    var res = await fetch(s.workerUrl.replace(/\/$/, "") + path, {
      method: "POST", headers: a.workerHeaders(), body: JSON.stringify(body)
    });
    var data = {};
    try { data = await res.json(); } catch (e) {}
    if (!res.ok) throw new Error(data.error || ("Worker HTTP " + res.status));
    return data;
  }

  /* ---------- Detection ---------- */
  function detect(text) {
    var t = (text || "").trim();
    if (!t) return null;
    if (/^(?:remember(?:\s+that)?|yaad\s+rakho|save\s+note|note\s+save|search\s+(?:my\s+)?(?:memory|notes)|list\s+(?:my\s+)?(?:memory|notes)|show\s+(?:my\s+)?(?:memory|notes)|forget\b|bhool\s+jao|mere\s+notes|memory\s+search|memory\s+dikhao|notes\s+dikhao)/i.test(t)) return "memory";
    if (/\brun\s+(?:this\s+)?code\b|\bexecute\s+(?:this\s+)?code\b|\bcode\s+chala|\bpython\s+run|\bjs\s+run|\brun\s+python|\brun\s+javascript/i.test(t)) return "sandbox";
    if (/```(?:python|py|javascript|js|bash|sh)\s*\n[\s\S]*```/i.test(t) && /\b(run|execute|chala|output|result)/i.test(t)) return "sandbox";
    if (/\b(?:create|make|build|generate|design|bana(?:o|do)?|banao|bana\s+do|banaao)\b[\s\S]{0,40}\b(?:html|webpage|web\s*page|website|landing\s*page|dashboard|ui|svg|poster|artifact|page)\b/i.test(t)) return "artifact";
    if (/```html\s*\n[\s\S]*```/i.test(t) && /\b(artifact|save|preview|dikhao|bana)\b/i.test(t)) return "artifact";
    if (/\bhttps?:\/\/[^\s]+/i.test(t) && /\b(summarize|summarise|padho|read\s+this|fetch|khol\s+ke\s+padho|what\s+is\s+this)\b/i.test(t)) return "fetch";
    if (/\b(?:deep\s+research|research|investigate|find\s+out\s+about|look\s+up)\b/i.test(t)) return "research";
    if (/^(?:search|search\s+karo|dhoondo|khoj\s+karo)\b/i.test(t)) return "research";
    return null;
  }

  /* ---------- Memory (localStorage, via app's saveAll) ---------- */
  function memoryOp(text) {
    var a = APP(), s = st();
    if (!s.memory) s.memory = {};
    var t = text.trim();

    var mSave = t.match(/^(?:remember(?:\s+that)?|yaad\s+rakho(?:\s+ke)?|mujhe\s+yaad\s+rakho(?:\s+ke)?|note\s*save\s*:?|save\s+note\s*:?)\s*[:\-]?\s*([\s\S]+)$/i);
    if (mSave) {
      var val = mSave[1].trim();
      if (!val) { a.addMsg("bot", "🧠 Kya yaad rakhna hai? likhein: yaad rakho <baat>"); return true; }
      var key = val.split(/\s+/).slice(0, 4).join(" ").slice(0, 40) + " #" + Object.keys(s.memory).length;
      s.memory[key] = val;
      if (a.saveAll) a.saveAll();
      a.addMsg("bot", "🧠 Yaad rakh liya: \"" + esc(val.slice(0, 160)) + "\"" + timeSpan());
      return true;
    }

    var mForget = t.match(/^(?:forget|bhool\s+jao|delete\s+note)\s*[:\-]?\s*([\s\S]+)$/i);
    if (mForget) {
      var qd = (mForget[1] || "").trim().toLowerCase();
      var del = 0;
      Object.keys(s.memory).forEach(function (k) {
        if (!qd || k.toLowerCase().includes(qd) || String(s.memory[k]).toLowerCase().includes(qd)) { delete s.memory[k]; del++; }
      });
      if (a.saveAll) a.saveAll();
      a.addMsg("bot", (del ? ("🗑 " + del + " note delete ho gaya.") : "Koi matching note nahi mila.") + timeSpan());
      return true;
    }

    if (/^(?:list|show|dikhao)\s+(?:my\s+)?(?:memory|notes)|memory\s+dikhao|notes\s+dikhao/i.test(t)) {
      var keys = Object.keys(s.memory);
      a.addMsg("bot", (keys.length ? ("🧠 Saved notes:\n" + keys.map(function (k) { return "• " + esc(k) + ": " + esc(String(s.memory[k]).slice(0, 120)); }).join("\n")) : "🧠 Abhi koi note save nahi hai.") + timeSpan());
      return true;
    }

    var mSearch = t.match(/^(?:search\s+(?:my\s+)?(?:memory|notes)|notes?\s+search|mere\s+notes|memory\s+search|yaad\s+se\s+dhoondo)\s*[:\-]?\s*([\s\S]*)$/i);
    if (mSearch) {
      var q = (mSearch[1] || "").trim().toLowerCase();
      var hits = Object.keys(s.memory).filter(function (k) {
        return !q || k.toLowerCase().includes(q) || String(s.memory[k]).toLowerCase().includes(q);
      });
      a.addMsg("bot", (hits.length
        ? ("🧠 Notes:\n" + hits.map(function (k) { return "• " + esc(k) + ": " + esc(String(s.memory[k]).slice(0, 200)); }).join("\n"))
        : "🧠 Koi matching note nahi mila.") + timeSpan());
      return true;
    }

    a.addMsg("bot", "🧠 Memory commands: `yaad rakho <baat>`, `mere notes`, `search memory <word>`, `notes dikhao`, `forget <word>`" + timeSpan());
    return true;
  }

  /* ---------- Direct-open helper (koi Artifacts tab nahi hai, isliye blob se naya tab) ---------- */
  function openBlobBtn(bub, content, mime, label) {
    var btn = document.createElement("button");
    btn.className = "sk-btn";
    btn.textContent = label || "Preview kholo";
    btn.onclick = function () {
      var blob = new Blob([content], { type: mime });
      window.open(URL.createObjectURL(blob), "_blank");
    };
    bub.appendChild(btn);
    return btn;
  }

  async function runResearch(text, bub) {
    var q = text
      .replace(/^\s*(please\s+)?(do\s+)?(deep\s+)?(research|investigate|look\s*up|find\s+out)(\s+(on|about|into))?[:\s]*/i, "")
      .replace(/^(search\s+karo|search|dhoondo|khoj\s+karo)[:\s]*/i, "")
      .trim();
    if (!q) q = text;

    var data;
    if (APP().useWorker()) {
      data = await workerPost("/api/research", { query: q, depth: 1 });
    } else {
      var r = await callChat([
        { role: "system", content: "Do web research and answer in user's language (Roman Urdu/Hindi/English) with bullets and Sources (URLs)." },
        { role: "user", content: q }
      ], { web: true, max_tokens: 1200 });
      data = { summary: r.text, sources: [] };
    }

    var summary = data.summary || "";
    var src = (data.sources && data.sources.length) ? ("\n\n🔗 Sources:\n" + data.sources.map(function (u) { return "• " + u; }).join("\n")) : "";
    var full = "🔎 Research: " + q + "\n\n" + summary + src;
    bub.innerHTML = esc(full) + timeSpan();
  }

  async function pistonDirect(lang, code) {
    var fb = { python: "3.10.0", javascript: "18.15.0", bash: "5.2.0" };
    var version = fb[lang];
    if (!version) throw new Error("Unsupported language: " + lang);
    var res = await fetch("https://emkc.org/api/v2/piston/execute", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ language: lang, version: version, files: [{ content: code }], stdin: "" })
    });
    if (!res.ok) throw new Error("Piston HTTP " + res.status);
    return await res.json();
  }

  async function runSandbox(text, bub) {
    var m = text.match(/```([a-zA-Z0-9_+-]*)\s*\n([\s\S]*?)```/);
    var lang = "python", code = "";
    if (m) {
      lang = (m[1] || "python").toLowerCase() || "python";
      code = m[2].trim();
    } else {
      var m2 = text.match(/(?:run|execute|chala(?:o)?)\s*(?:this|ye|code)?\s*[:\-]?\s*([\s\S]+)$/i);
      if (m2) code = m2[1].trim();
    }
    if (!code) {
      bub.innerHTML = "🧪 Code block (```python ... ```) ke saath likhein: `run this code`" + timeSpan();
      return;
    }
    if (lang === "py") lang = "python";
    if (lang === "js" || lang === "node" || lang === "nodejs") lang = "javascript";
    if (lang === "sh" || lang === "shell") lang = "bash";

    var data;
    if (APP().useWorker()) {
      data = await workerPost("/api/sandbox", { language: lang, code: code });
    } else {
      var raw = await pistonDirect(lang, code);
      var run = raw.run || {};
      data = { stdout: run.stdout || "", stderr: run.stderr || "", output: run.output || "" };
    }

    var out = (data.stdout || "") + (data.stderr ? ("\n[stderr]\n" + data.stderr) : "");
    if (!out.trim()) out = "(no output)";
    var full = "▶ " + lang + " output:\n" + out;
    bub.innerHTML = esc(full) + timeSpan();
  }

  async function runArtifact(text, bub) {
    var m = text.match(/```(html|svg)\s*\n([\s\S]*?)```/i);
    if (m) {
      var typ = m[1].toLowerCase();
      var content = m[2].trim();
      bub.innerHTML = "✅ <b>Artifact ready</b> (" + typ.toUpperCase() + ")" + timeSpan();
      openBlobBtn(bub, content, typ === "svg" ? "image/svg+xml" : "text/html");
      return;
    }

    var sys = "You are ZEVIA Artifact Builder. Create a complete, polished, self-contained HTML file. Return ONLY a single ```html code block. Use inline CSS + vanilla JS, no external resources. Dark glassy neon theme (black background, cyan/blue/pink/orange RGB accents, glass cards) matching ZEVIA app. Make it responsive for mobile.";
    var r = await callChat([
      { role: "system", content: sys },
      { role: "user", content: text }
    ], { max_tokens: 3500, temperature: 0.5 });

    var html = "";
    var mm = r.text.match(/```html\s*\n([\s\S]*?)```/i) || r.text.match(/```\s*\n([\s\S]*?)```/);
    if (mm) html = mm[1].trim();
    if (!html) {
      var i = r.text.search(/<!DOCTYPE|<html|<body|<div/i);
      if (i >= 0) html = r.text.slice(i).trim();
    }
    if (!html) throw new Error("Model ne HTML nahi diya — dobara try karein");

    bub.innerHTML = "✅ <b>Artifact ban gaya</b>" + timeSpan();
    openBlobBtn(bub, html, "text/html");
  }

  async function runFetch(text, bub) {
    var um = text.match(/https?:\/\/[^\s]+/i);
    if (!um) { bub.innerHTML = "Link nahi mila." + timeSpan(); return; }
    var url = um[0].replace(/[),.]+$/, "");

    var page;
    if (APP().useWorker()) {
      page = await workerPost("/api/fetch", { url: url });
    } else {
      throw new Error("Web Fetch ke liye Worker URL Settings mein set karein");
    }
    if (!page || !page.text) throw new Error("Page text nahi mila");

    var r = await callChat([
      { role: "system", content: "Summarize this webpage in user's language (Roman Urdu/Hindi/English) with key points and cite the URL." },
      { role: "user", content: "URL: " + url + "\nTitle: " + (page.title || "") + "\n\n" + page.text.slice(0, 12000) }
    ], { max_tokens: 900, temperature: 0.3 });

    var full = "🌐 " + url + "\n\n" + (r.text || "");
    bub.innerHTML = esc(full) + timeSpan();
  }

  /* ---------- run ---------- */
  async function runSkill(skill, text) {
    var a = APP(), s = st();
    if (!a || !s) return;
    if (s.busy) return;
    s.busy = true;
    var bub = a.addMsg("bot", DOTS);
    try {
      if (skill === "research") await runResearch(text, bub);
      else if (skill === "sandbox") await runSandbox(text, bub);
      else if (skill === "artifact") await runArtifact(text, bub);
      else if (skill === "fetch") await runFetch(text, bub);
    } catch (e) {
      bub.innerHTML = "✗ " + esc(e.message || String(e)) + timeSpan();
    } finally {
      s.busy = false;
    }
  }

  /* ---------- public API ---------- */
  function tryRoute(text) {
    var s = st(), a = APP();
    if (!s || !a) return false;
    var skill = detect(text);
    if (!skill) return false;
    if (skill === "research" && s.search) return false; // user ne already Search mode-pill on kiya hua hai
    if (skill === "memory") {
      if (s.busy) return true;
      a.addMsg("user", esc(text));
      memoryOp(text);
      return true;
    }
    if (s.busy) return true;
    a.addMsg("user", esc(text));
    runSkill(skill, text);
    return true;
  }

  // Normal chat reply ke andar agar koi ```html/svg``` block aa jaye to us bot
  // bubble ke andar hi "Preview kholo" button laga dete hain.
  function afterBot(text, bub) {
    if (!text || !bub) return;
    var m = text.match(/```(html|svg)\s*\n([\s\S]*?)```/i);
    if (!m) return;
    var typ = m[1].toLowerCase();
    var content = (m[2] || "").trim();
    if (content.length < 60) return;
    openBlobBtn(bub, content, typ === "svg" ? "image/svg+xml" : "text/html");
  }

  injectCSS();
  window.ZEVIA_SKILLS = {
    tryRoute: tryRoute,
    afterBot: afterBot,
    run: runSkill,
    memoryOp: memoryOp,
    detect: detect
  };
})();
