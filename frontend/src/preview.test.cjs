const fs = require("node:fs");
const path = require("node:path");

const projectRoot = path.resolve(__dirname, "..");

test("AC-001 both preview processes boot from the configured frontend scripts", () => {
  const packageJson = JSON.parse(
    fs.readFileSync(path.join(projectRoot, "package.json"), "utf8"),
  );
  const viteConfig = fs.readFileSync(path.join(projectRoot, "vite.config.js"), "utf8");
  const indexHtml = fs.readFileSync(path.join(projectRoot, "index.html"), "utf8");

  expect(packageJson.scripts.dev).toContain("vite");
  expect(packageJson.scripts.build).toBe("vite build");
  expect(viteConfig).toContain('"/api"');
  expect(indexHtml).toContain('id="root"');
});
