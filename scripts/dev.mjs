import { spawn, spawnSync } from "node:child_process";
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { randomBytes } from "node:crypto";

const rootDir = resolve(process.cwd());
const frontendDir = resolve(rootDir, "frontend");
const envPath = resolve(rootDir, ".env");
const envExamplePath = resolve(rootDir, ".env.example");
const overridePath = resolve(rootDir, "config", "user.override.yaml");
const overrideExamplePath = resolve(rootDir, "config", "user.override.example.yaml");

const args = new Set(process.argv.slice(2));
const checkOnly = args.has("--check");
const prepareOnly = args.has("--prepare-only");
const backendMode = getBackendMode();

main().catch((error) => {
  console.error(`\n启动失败: ${error.message}`);
  process.exit(1);
});

async function main() {
  assertPath(frontendDir, "缺少 frontend 目录");
  ensureFile(envPath, envExamplePath);
  ensureFile(overridePath, overrideExamplePath);
  normalizeEnvSecrets(envPath);

  verifyCommand("node", ["--version"], "未检测到 Node.js");
  verifyCommand("docker", ["--version"], "未检测到 Docker");
  verifyCommand("docker", ["compose", "version"], "未检测到 docker compose");

  const packageManager = detectPackageManager();
  verifyCommand(packageManager, ["--version"], `未检测到 ${packageManager}`);

  await installFrontendDependencies(packageManager);

  if (checkOnly) {
    printSummary(packageManager, false);
    return;
  }

  if (backendMode !== "none") {
    const services = backendMode === "full"
      ? ["postgres", "redis", "qdrant", "gateway", "user-service", "knowledge-service", "writing-service", "review-service", "model-hub", "collab-service"]
      : ["postgres", "redis", "qdrant", "gateway"];
    await run("docker", ["compose", "up", "-d", ...services], { cwd: rootDir });
    await waitForGateway();
  }

  if (prepareOnly) {
    printSummary(packageManager, backendMode !== "none");
    return;
  }

  printSummary(packageManager, backendMode !== "none");
  await startFrontendDev(packageManager);
}

function getBackendMode() {
  const explicit = process.env.RFW_BACKEND_MODE?.trim().toLowerCase();
  if (explicit === "none" || explicit === "minimal" || explicit === "full") {
    return explicit;
  }
  return "minimal";
}

function assertPath(pathValue, message) {
  if (!existsSync(pathValue)) {
    throw new Error(message);
  }
}

function ensureFile(target, source) {
  if (existsSync(target)) {
    return;
  }
  const dir = dirname(target);
  if (!existsSync(dir)) {
    mkdirSync(dir, { recursive: true });
  }
  copyFileSync(source, target);
  console.log(`已生成 ${relativeToRoot(target)}`);
}

function normalizeEnvSecrets(filePath) {
  const raw = readFileSync(filePath, "utf-8");
  const replacements = {
    "__CHANGE_ME__": randomToken(16),
    "__CHANGE_ME_TO_A_LONG_RANDOM_SECRET__": randomToken(32),
    "__CHANGE_ME_TO_A_SECURE_VALUE__": randomToken(24),
  };
  let next = raw;
  for (const [needle, value] of Object.entries(replacements)) {
    if (next.includes(needle)) {
      next = next.split(needle).join(value);
    }
  }
  if (next !== raw) {
    writeText(filePath, next);
    console.log("已补全 .env 中的默认占位密钥");
  }
}

function detectPackageManager() {
  const explicit = process.env.RFW_PACKAGE_MANAGER?.trim().toLowerCase();
  if (explicit && ["npm", "yarn", "pnpm"].includes(explicit)) {
    return explicit;
  }

  const userAgent = process.env.npm_config_user_agent || "";
  if (userAgent.startsWith("yarn/")) {
    return "yarn";
  }
  if (userAgent.startsWith("pnpm/")) {
    return "pnpm";
  }
  if (userAgent.startsWith("npm/")) {
    return "npm";
  }

  if (existsSync(resolve(frontendDir, "yarn.lock"))) {
    return "yarn";
  }
  if (existsSync(resolve(frontendDir, "pnpm-lock.yaml"))) {
    return "pnpm";
  }
  return "npm";
}

async function installFrontendDependencies(packageManager) {
  const nodeModules = resolve(frontendDir, "node_modules");
  const manifest = resolve(frontendDir, "package.json");
  const lockFiles = [
    resolve(frontendDir, "package-lock.json"),
    resolve(frontendDir, "yarn.lock"),
    resolve(frontendDir, "pnpm-lock.yaml"),
  ].filter((filePath) => existsSync(filePath));

  const lockNewestMtime = lockFiles.length
    ? Math.max(...lockFiles.map((filePath) => statSync(filePath).mtimeMs))
    : statSync(manifest).mtimeMs;
  const installed = existsSync(nodeModules) && statSync(nodeModules).mtimeMs >= lockNewestMtime;

  if (installed) {
    console.log("frontend 依赖已就绪，跳过安装");
    return;
  }

  await run(packageManager, ["install"], { cwd: frontendDir });
}

async function waitForGateway() {
  const timeoutMs = 120000;
  const intervalMs = 2000;
  const started = Date.now();
  while (Date.now() - started < timeoutMs) {
    try {
      const response = await fetch("http://localhost:8000/health");
      if (response.ok) {
        console.log("网关健康检查通过: http://localhost:8000/health");
        return;
      }
    } catch (error) {
      void error;
    }
    await sleep(intervalMs);
  }
  throw new Error("网关在120秒内未通过健康检查");
}

async function startFrontendDev(packageManager) {
  if (packageManager === "npm") {
    await run("npm", ["run", "dev", "--", "--host", "0.0.0.0", "--port", getFrontendPort()], { cwd: frontendDir, inheritSignal: true });
    return;
  }
  await run(packageManager, ["dev", "--host", "0.0.0.0", "--port", getFrontendPort()], { cwd: frontendDir, inheritSignal: true });
}

function getFrontendPort() {
  const envMap = parseEnvFile(envPath);
  const value = envMap.FRONTEND_PORT || "5173";
  const normalized = Number.parseInt(value, 10);
  if (Number.isNaN(normalized) || normalized < 1 || normalized > 65535) {
    return "5173";
  }
  return String(normalized);
}

function parseEnvFile(filePath) {
  const text = readFileSync(filePath, "utf-8");
  const lines = text.split(/\r?\n/);
  const result = {};
  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith("#")) {
      continue;
    }
    const index = trimmed.indexOf("=");
    if (index <= 0) {
      continue;
    }
    const key = trimmed.slice(0, index).trim();
    const value = trimmed.slice(index + 1).trim();
    result[key] = value;
  }
  return result;
}

function verifyCommand(command, versionArgs, errorMessage) {
  const useShell = shouldUseShell(command);
  const result = useShell
    ? spawnSync(buildCommandLine(command, versionArgs), { stdio: "ignore", shell: true })
    : spawnSync(resolveExecutable(command), versionArgs, { stdio: "ignore", shell: false });
  if (result.error || result.status !== 0) {
    throw new Error(errorMessage);
  }
}

function run(command, commandArgs, options = {}) {
  return new Promise((resolvePromise, rejectPromise) => {
    const useShell = shouldUseShell(command);
    const child = useShell
      ? spawn(buildCommandLine(command, commandArgs), {
        cwd: options.cwd || rootDir,
        stdio: "inherit",
        shell: true,
      })
      : spawn(resolveExecutable(command), commandArgs, {
        cwd: options.cwd || rootDir,
        stdio: "inherit",
        shell: false,
      });

    if (options.inheritSignal) {
      const stop = () => {
        child.kill("SIGINT");
      };
      process.on("SIGINT", stop);
      process.on("SIGTERM", stop);
    }

    child.on("error", rejectPromise);
    child.on("close", (code) => {
      if (code === 0) {
        resolvePromise();
        return;
      }
      rejectPromise(new Error(`${command} ${commandArgs.join(" ")} 执行失败，退出码 ${code}`));
    });
  });
}

function printSummary(packageManager, backendStarted) {
  const frontendPort = getFrontendPort();
  console.log("\n准备完成");
  console.log(`前端包管理器: ${packageManager}`);
  console.log(`前端地址: http://localhost:${frontendPort}`);
  if (backendStarted) {
    console.log("网关地址: http://localhost:8000");
  } else {
    console.log("后端模式: none");
  }
  console.log("可选模式: RFW_BACKEND_MODE=none|minimal|full");
}

function randomToken(size) {
  return randomBytes(size).toString("hex");
}

function relativeToRoot(targetPath) {
  return targetPath.replace(`${rootDir}\\`, "").replace(`${rootDir}/`, "");
}

function sleep(ms) {
  return new Promise((resolvePromise) => setTimeout(resolvePromise, ms));
}

function writeText(filePath, text) {
  writeFileSync(filePath, text, "utf-8");
}

function resolveExecutable(command) {
  if (process.platform !== "win32") {
    return command;
  }
  if (command === "npm") {
    return "npm.cmd";
  }
  if (command === "yarn") {
    return "yarn.cmd";
  }
  if (command === "pnpm") {
    return "pnpm.cmd";
  }
  return command;
}

function shouldUseShell(command) {
  return process.platform === "win32" && ["npm", "yarn", "pnpm"].includes(command);
}

function buildCommandLine(command, args) {
  return [command, ...args.map(escapeShellArg)].join(" ");
}

function escapeShellArg(value) {
  if (/^[a-zA-Z0-9_./:=-]+$/.test(value)) {
    return value;
  }
  return `"${value.replace(/"/g, '\\"')}"`;
}
