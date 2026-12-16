// Node.js 20+. Run on a trusted machine, never in the browser.
const key = process.env.TOKANA_KEY?.trim();
const model = process.env.TOKANA_MODEL?.trim();
if (!key || !model) {
  console.error("Set TOKANA_KEY and TOKANA_MODEL first.");
  process.exit(1);
}
try {
  const response = await fetch("https://tokana.ir/v1/chat/completions", {
    method: "POST",
    headers: { Authorization: "Bearer " + key, "Content-Type": "application/json" },
    redirect: "error",
    signal: AbortSignal.timeout(60000),
    body: JSON.stringify({
      model,
      messages: [{ role: "user", content: "در یک جمله بگو توکن چیست." }],
      max_tokens: 128,
    }),
  });
  if (!response.ok) {
    console.error("HTTP " + response.status);
    process.exitCode = 1;
  } else {
    const data = await response.json();
    const text = data.choices?.[0]?.message?.content;
    if (typeof text !== "string" || !text.trim()) {
      console.error("No text returned. Check the model and output limit.");
      process.exitCode = 1;
    } else {
      console.log(text);
    }
  }
} catch {
  console.error("Network error or unexpected response. Check usage before retrying.");
  process.exitCode = 1;
}
