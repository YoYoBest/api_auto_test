const http = require("http");
const fs = require("fs");
const path = require("path");
const os = require("os");

const DEFAULT_HOST = process.env.HOST || "0.0.0.0";
const DEFAULT_PORT = Number(process.env.PORT || 5445);
const DEFAULT_DOMAIN = process.env.DOMAIN_NAME || "";
const ROOT_DIR = __dirname;

const MIME_TYPES = {
  ".html": "text/html; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".txt": "text/plain; charset=utf-8",
  ".md": "text/markdown; charset=utf-8",
  ".ico": "image/x-icon",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".svg": "image/svg+xml",
};

function createAppServer(rootDir = ROOT_DIR) {
  return http.createServer((request, response) => {
    const url = new URL(request.url || "/", "http://127.0.0.1");
    const requestedPath = decodeURIComponent(url.pathname === "/" ? "/index.html" : url.pathname);
    const safePath = path.normalize(requestedPath).replace(/^(\.\.[/\\])+/, "");
    const filePath = path.join(rootDir, safePath);

    if (!filePath.startsWith(rootDir)) {
      sendText(response, 403, "Forbidden");
      return;
    }

    fs.stat(filePath, (statError, stats) => {
      if (statError) {
        sendText(response, 404, "Not Found");
        return;
      }

      const resolvedFile = stats.isDirectory() ? path.join(filePath, "index.html") : filePath;
      fs.readFile(resolvedFile, (readError, content) => {
        if (readError) {
          sendText(response, 404, "Not Found");
          return;
        }

        const extension = path.extname(resolvedFile).toLowerCase();
        response.writeHead(200, {
          "Content-Type": MIME_TYPES[extension] || "application/octet-stream",
          "Cache-Control": "no-store, no-cache, must-revalidate, max-age=0",
          Pragma: "no-cache",
          Expires: "0",
          "Access-Control-Allow-Origin": "*",
        });
        response.end(content);
      });
    });
  });
}

function sendText(response, statusCode, message) {
  response.writeHead(statusCode, {
    "Content-Type": "text/plain; charset=utf-8",
    "Cache-Control": "no-store, no-cache, must-revalidate, max-age=0",
  });
  response.end(message);
}

function listLocalUrls(port) {
  const interfaces = os.networkInterfaces();
  const urls = [`http://127.0.0.1:${port}`];

  Object.values(interfaces).forEach((entries) => {
    (entries || []).forEach((entry) => {
      if (!entry || entry.internal || entry.family !== "IPv4") {
        return;
      }
      urls.push(`http://${entry.address}:${port}`);
    });
  });

  return Array.from(new Set(urls));
}

function listPreferredUrls(port, domainName) {
  if (!domainName) {
    return [];
  }
  return [`http://${domainName}:${port}`];
}

function startServer({ host = DEFAULT_HOST, port = DEFAULT_PORT, rootDir = ROOT_DIR, domainName = DEFAULT_DOMAIN } = {}) {
  const server = createAppServer(rootDir);
  return new Promise((resolve, reject) => {
    server.once("error", reject);
    server.listen(port, host, () => {
      resolve({
        server,
        host,
        port,
        domainName,
        preferredUrls: listPreferredUrls(port, domainName),
        urls: listLocalUrls(port),
      });
    });
  });
}

if (require.main === module) {
  startServer()
    .then(({ urls, preferredUrls, port, domainName }) => {
      console.log(`接口文档一键整理器_SJH 已启动，端口 ${port}`);
      if (domainName) {
        console.log(`本地域名: http://${domainName}:${port}`);
      }
      preferredUrls.forEach((url) => console.log(url));
      urls.forEach((url) => console.log(url));
    })
    .catch((error) => {
      console.error("启动失败:", error.message);
      process.exit(1);
    });
}

module.exports = {
  createAppServer,
  listLocalUrls,
  listPreferredUrls,
  startServer,
};
