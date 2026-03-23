import http from "k6/http";
import { check, sleep } from "k6";

export const options = {
  vus: 50,
  duration: "1m"
};

export default function () {
  const response = http.get("http://localhost:8000/health");
  check(response, { "status is 200": (r) => r.status === 200 });
  sleep(1);
}
