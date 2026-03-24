import http from "k6/http";
import { check, sleep } from "k6";

const baseUrl = __ENV.BASE_URL || "http://localhost:8015";

export const options = {
  stages: [
    { duration: "20s", target: 10 },
    { duration: "40s", target: 30 },
    { duration: "20s", target: 0 }
  ],
  thresholds: {
    http_req_failed: ["rate<0.01"],
    http_req_duration: ["p(95)<800"]
  }
};

export default function () {
  const payload = JSON.stringify({
    task_type: "rewrite",
    prompt: "请将这段话改写为更正式表达",
    context: "业务背景：开源模型路由重构。"
  });
  const params = { headers: { "Content-Type": "application/json" } };
  const response = http.post(`${baseUrl}/api/v1/models/generate`, payload, params);
  check(response, {
    "status is 200": (r) => r.status === 200,
    "has model": (r) => !!r.json("model"),
    "has provider": (r) => !!r.json("provider")
  });
  sleep(0.2);
}
