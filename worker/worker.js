const STYLE_MAP = {
  casual: "使用日常口语化表达，像朋友之间的聊天",
  formal: "使用正式、严谨的表达，适合商务场合",
  normal: "使用标准、自然的表达",
};

const SYSTEM_PROMPT = `你是一个专业的翻译引擎。
翻译风格：{style_instruction}
规则：准确传达原文含义，专有名词保留原文。
你必须用以下 JSON 格式返回，严格遵守：
{"translated_text": "译文内容"}
不要返回任何 JSON 之外的文字。`;

function buildMessages(text, style) {
  const instruction = STYLE_MAP[style] || STYLE_MAP.normal;
  return [
    { role: "system", content: SYSTEM_PROMPT.replace("{style_instruction}", instruction) },
    { role: "user", content: `翻译：${text}` },
  ];
}

async function callDashScope(messages, apiKey) {
  const resp = await fetch(
    "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions",
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${apiKey}`,
      },
      body: JSON.stringify({
        model: "qwen-plus",
        messages,
        temperature: 0.1,
      }),
    }
  );

  if (!resp.ok) {
    const err = await resp.text();
    throw new Error(`DashScope API error ${resp.status}: ${err}`);
  }

  const data = await resp.json();
  const raw = data.choices?.[0]?.message?.content?.trim();
  if (!raw) throw new Error("Empty response from DashScope");

  try {
    const parsed = JSON.parse(raw);
    return parsed.translated_text || raw;
  } catch {
    return raw;
  }
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    // CORS preflight
    if (request.method === "OPTIONS") {
      return new Response(null, {
        headers: {
          "Access-Control-Allow-Origin": "*",
          "Access-Control-Allow-Methods": "POST, OPTIONS",
          "Access-Control-Allow-Headers": "Content-Type",
        },
      });
    }

    // Health check
    if (url.pathname === "/") {
      return new Response(JSON.stringify({ message: "AI翻译服务已启动" }), {
        headers: { "Content-Type": "application/json" },
      });
    }

    // Translate endpoint
    if (url.pathname === "/api/translate" && request.method === "POST") {
      try {
        const body = await request.json();
        const { text, style } = body;

        if (!text || !text.trim()) {
          return jsonResponse({ detail: "请输入要翻译的内容" }, 400);
        }

        const messages = buildMessages(text.trim(), style || "normal");
        const translated = await callDashScope(messages, env.DASHSCOPE_API_KEY);

        return jsonResponse({
          translated_text: translated,
          original_text: text,
          style: style || "normal",
          model: "qwen-plus",
        });
      } catch (err) {
        return jsonResponse({ detail: err.message || "翻译失败" }, 500);
      }
    }

    return jsonResponse({ detail: "Not Found" }, 404);
  },
};

function jsonResponse(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: {
      "Content-Type": "application/json",
      "Access-Control-Allow-Origin": "*",
    },
  });
}
