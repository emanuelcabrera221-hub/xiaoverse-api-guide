/**
 * Minimal Node.js (v18+) chat example for XiaoVerse API using built-in fetch.
 *
 * Usage:
 *   export XIAOVERSE_API_KEY="sk-your-api-key"
 *   node examples/node_chat.mjs
 */

const apiKey = process.env.XIAOVERSE_API_KEY;
if (!apiKey) {
  console.error("Error: please set the XIAOVERSE_API_KEY environment variable.");
  process.exit(1);
}

const model = process.env.XIAOVERSE_MODEL || "gemini-4-hydrogen-low";

const response = await fetch("https://www.xiaoverse.com/v1/chat/completions", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    Authorization: `Bearer ${apiKey}`,
  },
  body: JSON.stringify({
    model,
    messages: [{ role: "user", content: "你好，请用一句话介绍自己。" }],
    stream: false,
  }),
});

if (!response.ok) {
  const errText = await response.text();
  console.error(`HTTP ${response.status}: ${errText}`);
  process.exit(1);
}

const data = await response.json();
console.log(data.choices?.[0]?.message?.content ?? "");
