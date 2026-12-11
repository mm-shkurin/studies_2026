import { defineConfig, loadEnv } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig(({ command, mode }) => {
  const env = { ...loadEnv(mode, process.cwd(), ""), ...process.env };
  const port = Number(env.FRONTEND_PORT) || 5173;
  const serving = command === "serve";
  return {
    plugins: [react()],
    server: {
      host: "127.0.0.1",
      port,
      strictPort: true,
      proxy: serving
        ? {
            "/api": { target: proxyTarget(env), changeOrigin: true },
            "/health": { target: proxyTarget(env), changeOrigin: true },
          }
        : undefined,
    },
    preview: {
      host: "127.0.0.1",
      port,
      strictPort: true,
    },
  };
});

function proxyTarget(env) {
  return env.VITE_API_PROXY_TARGET || "http://127.0.0.1:8020";
}
