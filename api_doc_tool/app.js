const DEFAULT_IGNORE_KEYWORDS = [
  "health",
  "ping",
  "test",
  "mock",
  "actuator",
  "internal",
  "debug",
  "swagger",
  "api-docs",
  "error",
  "metrics",
];

const IMAGE_FILE_PATTERN = /\.(png|jpe?g|webp|bmp)$/i;
const OCR_LANGUAGE = "eng";
const MAX_SOURCE_CHAR_COUNT = 100000;

const SUPPORT_INTERFACE_PATTERNS = [
  /\/commoncode\/getcodebyparentid$/i,
  /\/location\/getlist$/i,
  /\/commtgics\/selectgicslistinfo$/i,
  /\/foundation\/location\/selectbyparentid$/i,
  /\/attach\/upload$/i,
  /\/attach\/getfilelist\d*$/i,
  /\/commfile\/savefilebatch$/i,
  /\/commfile\/selectcommfilelist$/i,
  /\/commfile\/selectcommfilepage$/i,
  /\/commfiletype\/selectfiletypetree$/i,
  /\/menuconfig\/getisopen$/i,
  /\/meetingdetail\/isshowadd$/i,
  /\/menupermissions\/menupermissionsdetaillist$/i,
  /\/tenantform\/getformlastversion$/i,
  /\/api\/user\/getuserlistpagebytenantid$/i,
  /\/organ\/getorgantree$/i,
  /\/getentlabelinfo$/i,
  /\/label\/getalabel$/i,
  /\/fundmc\/check$/i,
  /^\/fileserver\//i,
];

const STATIC_RESOURCE_PATH_PATTERN =
  /\/[^/?#]+\.(?:png|jpe?g|gif|webp|bmp|svg|ico|css|js|map|woff2?|ttf|eot|pdf|docx?|xlsx?|csv|zip|rar|7z)(?:\/?$|[?#])/i;

const HTTP_METHODS = ["get", "post", "put", "patch", "delete", "options", "head"];
const MARKDOWN_FILE_PATTERN = /\.md(?:own)?$/i;

const ACTION_RULES = [
  ["导入", ["导入", "import", "upload"]],
  ["导出", ["导出", "export"]],
  ["下载", ["下载", "download"]],
  ["审核", ["审核", "审批", "approve", "audit", "review", "check"]],
  ["提交", ["提交", "submit", "commit", "apply"]],
  ["启用", ["启用", "enable", "open", "start"]],
  ["停用", ["停用", "disable", "close", "stop", "freeze"]],
  ["删除", ["删除", "移除", "remove", "delete", "cancel"]],
  ["新增", ["新增", "新建", "创建", "添加", "保存", "注册", "create", "add", "save", "insert", "register"]],
  ["修改", ["修改", "编辑", "更新", "变更", "维护", "update", "edit", "modify", "change"]],
  ["详情", ["详情", "明细", "查看", "获取", "detail", "info", "view"]],
  ["查询", ["列表", "分页", "查询", "搜索", "检索", "list", "page", "query", "search", "find", "select", "tree", "count", "sum"]],
];

const DEFAULT_ACTION_BY_METHOD = {
  GET: "查询",
  POST: "新增",
  PUT: "修改",
  PATCH: "修改",
  DELETE: "删除",
};

const GENERIC_SEGMENTS = new Set([
  "api",
  "openapi",
  "rest",
  "service",
  "services",
  "app",
  "admin",
  "system",
  "manager",
  "manage",
  "center",
  "web",
  "biz",
  "platform",
  "prod-api",
  "v1",
  "v2",
  "v3",
  "v4",
]);

const ACTION_SEGMENTS = new Set([
  "add",
  "create",
  "save",
  "insert",
  "update",
  "edit",
  "modify",
  "delete",
  "remove",
  "list",
  "page",
  "query",
  "search",
  "detail",
  "info",
  "get",
  "export",
  "import",
  "download",
  "upload",
  "submit",
  "audit",
  "approve",
]);

const TERM_MAP = {
  fund: "基金",
  funds: "基金",
  management: "管理",
  info: "信息",
  investor: "投资人",
  investors: "投资人",
  user: "用户",
  users: "用户",
  role: "角色",
  roles: "角色",
  menu: "菜单",
  menus: "菜单",
  auth: "认证",
  login: "登录",
  logout: "退出",
  dept: "部门",
  department: "部门",
  departments: "部门",
  org: "机构",
  organization: "机构",
  organizations: "机构",
  tenant: "租户",
  tenants: "租户",
  project: "项目",
  projects: "项目",
  product: "产品",
  products: "产品",
  customer: "客户",
  customers: "客户",
  contract: "合同",
  contracts: "合同",
  order: "订单",
  orders: "订单",
  file: "文件",
  files: "文件",
  report: "报表",
  reports: "报表",
  approval: "审批",
  audit: "审核",
  config: "配置",
  setting: "设置",
  settings: "设置",
  task: "任务",
  tasks: "任务",
  dictionary: "字典",
  dict: "字典",
  notice: "通知",
  notices: "通知",
  message: "消息",
  messages: "消息",
};

const ENGLISH_ACTION_WORDS = new Set([
  "create",
  "add",
  "save",
  "insert",
  "update",
  "edit",
  "modify",
  "change",
  "delete",
  "remove",
  "list",
  "page",
  "query",
  "search",
  "find",
  "get",
  "detail",
  "details",
  "submit",
  "approve",
  "audit",
  "review",
  "check",
  "download",
  "upload",
  "import",
  "export",
  "enable",
  "disable",
]);

const ENGLISH_NOISE_WORDS = new Set(["a", "an", "the", "by", "for", "of", "to", "with", "and", "or"]);

const SAMPLE_OPENAPI = `{
  "openapi": "3.0.1",
  "info": {
    "title": "Fund API",
    "version": "1.0.0"
  },
  "paths": {
    "/fund/investor/add": {
      "post": {
        "tags": ["基金管理/投资人信息"],
        "summary": "新增投资人信息"
      }
    },
    "/fund/investor/page": {
      "get": {
        "tags": ["基金管理/投资人信息"],
        "summary": "分页查询投资人信息"
      }
    },
    "/actuator/health": {
      "get": {
        "summary": "health"
      }
    }
  }
}`;

const elements = {
  fileInput: document.getElementById("fileInput"),
  imageInput: document.getElementById("imageInput"),
  folderInput: document.getElementById("folderInput"),
  pasteImageZone: document.getElementById("pasteImageZone"),
  pasteImageSummary: document.getElementById("pasteImageSummary"),
  pasteImagePreview: document.getElementById("pasteImagePreview"),
  sourceType: document.getElementById("sourceType"),
  ignoreKeywords: document.getElementById("ignoreKeywords"),
  rawInput: document.getElementById("rawInput"),
  analyzeButton: document.getElementById("analyzeButton"),
  sampleButton: document.getElementById("sampleButton"),
  resetButton: document.getElementById("resetButton"),
  copyButton: document.getElementById("copyButton"),
  downloadButton: document.getElementById("downloadButton"),
  uploadList: document.getElementById("uploadList"),
  warnings: document.getElementById("warnings"),
  ocrStatus: document.getElementById("ocrStatus"),
  resultList: document.getElementById("resultList"),
  resultListTitle: document.getElementById("resultListTitle"),
  resultListHint: document.getElementById("resultListHint"),
  markdownOutput: document.getElementById("markdownOutput"),
  usefulStatButton: document.getElementById("usefulStatButton"),
  filteredStatButton: document.getElementById("filteredStatButton"),
  moduleStatButton: document.getElementById("moduleStatButton"),
  usefulCount: document.getElementById("usefulCount"),
  filteredCount: document.getElementById("filteredCount"),
  moduleCount: document.getElementById("moduleCount"),
};

let latestMarkdown = "";
const analysisState = {
  usefulItems: [],
  filteredItems: [],
  groupedModules: [],
  activeDetailView: "useful",
};

const inputState = {
  pastedImageFiles: [],
};

bootstrap();

function bootstrap() {
  if (!elements.sourceType.value) {
    elements.sourceType.value = "auto";
  }
  elements.ignoreKeywords.value = DEFAULT_IGNORE_KEYWORDS.join(",");
  elements.fileInput.addEventListener("change", renderSelectedFiles);
  elements.imageInput.addEventListener("change", renderSelectedFiles);
  elements.folderInput.addEventListener("change", renderSelectedFiles);
  if (elements.pasteImageZone) {
    elements.pasteImageZone.addEventListener("click", () => elements.pasteImageZone.focus());
    elements.pasteImageZone.addEventListener("paste", handlePasteImage);
  }
  if (elements.pasteImagePreview) {
    elements.pasteImagePreview.addEventListener("click", handlePastedImagePreviewClick);
  }
  document.addEventListener("paste", handleDocumentPaste);
  elements.sampleButton.addEventListener("click", loadSample);
  elements.resetButton.addEventListener("click", resetAll);
  elements.analyzeButton.addEventListener("click", analyzeSources);
  elements.copyButton.addEventListener("click", copyMarkdown);
  elements.downloadButton.addEventListener("click", downloadMarkdown);
  elements.usefulStatButton.addEventListener("click", () => setDetailView("useful"));
  elements.filteredStatButton.addEventListener("click", () => setDetailView("filtered"));
  elements.moduleStatButton.addEventListener("click", () => setDetailView("modules"));
  updatePasteImageSummary();
  updateStatButtonState();
  renderSelectedFiles();
}

function renderSelectedFiles() {
  const files = collectFiles();
  if (!files.length) {
    elements.uploadList.innerHTML = '<p class="upload-empty">尚未选择文件</p>';
    return;
  }

  elements.uploadList.innerHTML = files
    .map((file) => {
      const label = escapeHtml(file.webkitRelativePath || file.name);
      const prefix = file.__fromClipboard ? "【粘贴图片】" : "";
      return `<div class="upload-item">${prefix}${label}</div>`;
    })
    .join("");
}

function collectFiles() {
  const merged = [
    ...Array.from(elements.fileInput.files || []),
    ...Array.from(elements.imageInput.files || []),
    ...Array.from(elements.folderInput.files || []),
    ...inputState.pastedImageFiles,
  ];
  const seen = new Set();
  return merged.filter((file) => {
    const key = `${file.webkitRelativePath || ""}::${file.name}::${file.size}::${file.lastModified || ""}`;
    if (seen.has(key)) {
      return false;
    }
    seen.add(key);
    return true;
  });
}

function limitSourceContent(content, sourceName, warnings) {
  const text = String(content || "");
  if (text.length <= MAX_SOURCE_CHAR_COUNT) {
    return text;
  }

  warnings.push(`${sourceName}: 内容超过 ${MAX_SOURCE_CHAR_COUNT} 字，已截取前 ${MAX_SOURCE_CHAR_COUNT} 字参与识别。`);
  return text.slice(0, MAX_SOURCE_CHAR_COUNT);
}

function handleDocumentPaste(event) {
  if (!event || shouldSkipGlobalPaste(event.target)) {
    return;
  }

  handlePasteImage(event);
}

function handlePasteImage(event) {
  const clipboardFiles = extractClipboardImageFiles(event?.clipboardData);
  if (!clipboardFiles.length) {
    return;
  }

  event.preventDefault();
  inputState.pastedImageFiles.push(...clipboardFiles);
  updatePasteImageSummary();
  renderSelectedFiles();
}

function handlePastedImagePreviewClick(event) {
  const removeButton = event.target?.closest?.("[data-remove-pasted-image]");
  if (!removeButton) {
    return;
  }

  event.preventDefault();
  event.stopPropagation();
  removePastedImage(Number(removeButton.dataset.removePastedImage));
}

function shouldSkipGlobalPaste(target) {
  if (!target) {
    return false;
  }

  if (
    elements.pasteImageZone &&
    (target === elements.pasteImageZone ||
      (typeof elements.pasteImageZone.contains === "function" && elements.pasteImageZone.contains(target)))
  ) {
    return true;
  }

  return isEditableElement(target);
}

function isEditableElement(element) {
  if (!element) {
    return false;
  }

  if (element.isContentEditable) {
    return true;
  }

  const tagName = String(element.tagName || "").toLowerCase();
  return tagName === "input" || tagName === "textarea" || tagName === "select";
}

function extractClipboardImageFiles(clipboardData) {
  const items = Array.from(clipboardData?.items || []);
  if (!items.length) {
    return [];
  }

  return items
    .filter((item) => item && item.kind === "file" && String(item.type || "").startsWith("image/"))
    .map((item, index) => {
      const blob = item.getAsFile ? item.getAsFile() : null;
      return blob ? createClipboardImageFile(blob, index) : null;
    })
    .filter(Boolean);
}

function createClipboardImageFile(blob, index) {
  const extension = getImageExtension(blob?.type);
  const timestamp = Date.now();
  const fileName = `clipboard-image-${timestamp}-${index + 1}.${extension}`;

  if (typeof File === "function") {
    const file = new File([blob], fileName, {
      type: blob?.type || "image/png",
      lastModified: timestamp,
    });
    file.__fromClipboard = true;
    return file;
  }

  const fallbackFile = blob;
  fallbackFile.name = fileName;
  fallbackFile.lastModified = timestamp;
  fallbackFile.__fromClipboard = true;
  return fallbackFile;
}

function getImageExtension(mimeType) {
  const normalizedType = String(mimeType || "").toLowerCase();
  if (normalizedType.includes("jpeg") || normalizedType.includes("jpg")) {
    return "jpg";
  }

  if (normalizedType.includes("webp")) {
    return "webp";
  }

  if (normalizedType.includes("bmp")) {
    return "bmp";
  }

  return "png";
}

function updatePasteImageSummary() {
  if (!elements.pasteImageSummary || !elements.pasteImageZone) {
    return;
  }

  const pastedCount = inputState.pastedImageFiles.length;
  elements.pasteImageZone.classList.toggle("has-image", pastedCount > 0);
  elements.pasteImageSummary.textContent =
    pastedCount > 0
      ? `已粘贴 ${pastedCount} 张图片，点击“一键转换”即可识别。`
      : "当前未粘贴图片";
  renderPastedImagePreviews();
}

function renderPastedImagePreviews() {
  if (!elements.pasteImagePreview) {
    return;
  }

  const pastedFiles = inputState.pastedImageFiles;
  elements.pasteImagePreview.hidden = pastedFiles.length === 0;

  if (!pastedFiles.length) {
    elements.pasteImagePreview.innerHTML = "";
    return;
  }

  elements.pasteImagePreview.innerHTML = pastedFiles
    .map((file, index) => {
      const previewUrl = ensurePastedImagePreviewUrl(file);
      const imageMarkup = previewUrl
        ? `<img src="${escapeHtml(previewUrl)}" alt="${escapeHtml(file.name || `粘贴图片 ${index + 1}`)}" />`
        : "";

      return `
        <div class="pasted-image-card">
          ${imageMarkup}
          <button
            type="button"
            class="pasted-image-delete"
            data-remove-pasted-image="${index}"
            aria-label="删除粘贴图片"
            title="删除"
          >×</button>
          <span class="pasted-image-name">${escapeHtml(file.name || `粘贴图片 ${index + 1}`)}</span>
        </div>
      `;
    })
    .join("");
}

function ensurePastedImagePreviewUrl(file) {
  if (!file || file.__previewUrl) {
    return file?.__previewUrl || "";
  }

  if (typeof URL === "undefined" || typeof URL.createObjectURL !== "function") {
    return "";
  }

  try {
    file.__previewUrl = URL.createObjectURL(file);
    return file.__previewUrl;
  } catch {
    return "";
  }
}

function removePastedImage(index) {
  if (!Number.isInteger(index) || index < 0 || index >= inputState.pastedImageFiles.length) {
    return;
  }

  revokePastedImageUrl(inputState.pastedImageFiles[index]);
  inputState.pastedImageFiles.splice(index, 1);
  updatePasteImageSummary();
  renderSelectedFiles();
}

function revokePastedImageUrl(file) {
  if (!file?.__previewUrl || typeof URL === "undefined" || typeof URL.revokeObjectURL !== "function") {
    return;
  }

  URL.revokeObjectURL(file.__previewUrl);
  file.__previewUrl = "";
}

function revokeAllPastedImageUrls() {
  inputState.pastedImageFiles.forEach((file) => revokePastedImageUrl(file));
}

async function buildSourcesFromFiles(files, warnings) {
  const sources = [];
  const imageFiles = files.filter((file) => isImageFile(file));
  const textFiles = files.filter((file) => !isImageFile(file));

  for (const file of textFiles) {
    const content = limitSourceContent(await file.text(), file.webkitRelativePath || file.name, warnings);
    sources.push({
      name: file.webkitRelativePath || file.name,
      content,
    });
  }

  if (!imageFiles.length) {
    return sources;
  }

  if (!window.Tesseract || typeof window.Tesseract.createWorker !== "function") {
    warnings.push("当前页面未加载 OCR 引擎，无法识别上传图片。");
    return sources;
  }

  const worker = await createOcrWorker();

  try {
    for (const file of imageFiles) {
      setOcrStatus(`正在识别图片：${file.name}`);
      const result = await worker.recognize(file);
      const recognizedText = normalizeOcrText(result?.data?.text || "");

      if (!recognizedText.trim()) {
        warnings.push(`${file.name}: 图片中未识别到可用接口文本。`);
        continue;
      }

      sources.push({
        name: file.webkitRelativePath || file.name,
        content: limitSourceContent(recognizedText, file.webkitRelativePath || file.name, warnings),
        fromImage: true,
        typeHint: "text",
      });
    }
  } finally {
    setOcrStatus("");
    await worker.terminate();
  }

  return sources;
}

async function analyzeSources() {
  const sources = [];
  const warnings = [];
  const files = collectFiles();
  const originalAnalyzeLabel = elements.analyzeButton.textContent;

  elements.analyzeButton.disabled = true;
  elements.analyzeButton.textContent = "识别中...";
  setOcrStatus("");
  try {
    const fileSources = await buildSourcesFromFiles(files, warnings);
    sources.push(...fileSources);

    if (elements.rawInput.value.trim()) {
      sources.push({
        name: "粘贴内容.txt",
        content: limitSourceContent(elements.rawInput.value.trim(), "粘贴内容.txt", warnings),
      });
    }

    if (!sources.length) {
      renderWarnings(["请先选择文件、目录，或粘贴原始内容。"]);
      return;
    }

    const forcedType = elements.sourceType.value;
    const allItems = [];

    for (const source of sources) {
      const parsedItems = parseSource(source, forcedType, warnings);
      allItems.push(...parsedItems);
    }

    if (!allItems.length) {
      renderWarnings(warnings.length ? warnings : ["未识别到接口，请检查输入格式。"]);
      setAnalysisState({
        usefulItems: [],
        filteredItems: [],
        groupedModules: [],
        activeDetailView: "useful",
      });
      renderMarkdown("# 未识别到有效接口");
      updateStats(0, 0, 0);
      return;
    }

    const ignoreKeywords = parseIgnoreKeywords(elements.ignoreKeywords.value);
    const usefulItems = [];
    const filteredItems = [];

    for (const item of allItems) {
      const ignoreReason = getIgnoreReason(item, ignoreKeywords);
      if (ignoreReason) {
        filteredItems.push({
          ...item,
          ignoreReason,
        });
        continue;
      }
      usefulItems.push(enrichItem(item));
    }

    const deduped = dedupeItems(usefulItems);
    const grouped = groupItems(deduped);
    const markdown = buildMarkdown(grouped);

    setAnalysisState({
      usefulItems: deduped,
      filteredItems,
      groupedModules: grouped,
      activeDetailView: analysisState.activeDetailView,
    });
    renderWarnings(warnings);
    renderMarkdown(markdown);
    updateStats(deduped.length, filteredItems.length, grouped.length);
  } catch (error) {
    renderWarnings([`识别失败：${error.message}`]);
  } finally {
    elements.analyzeButton.disabled = false;
    elements.analyzeButton.textContent = originalAnalyzeLabel;
  }
}

function parseSource(source, forcedType, warnings) {
  if (source.fromImage && forcedType === "auto") {
    return parseGenericTextSource(source, warnings);
  }

  const type = forcedType === "auto" ? detectSourceType(source) : forcedType;

  switch (type) {
    case "openapi":
      return parseOpenApiSource(source, warnings);
    case "postman":
      return parsePostmanSource(source, warnings);
    case "java":
      return parseJavaControllerSource(source);
    case "markdown":
      return parseMarkdownSource(source, warnings);
    case "text":
      return parseGenericTextSource(source, warnings);
    default:
      return parseUnknownSource(source, warnings);
  }
}

function detectSourceType(source) {
  if (source.typeHint) {
    return source.typeHint;
  }

  if (source.fromImage) {
    return "text";
  }

  const text = source.content.trim();
  const jsonValue = safeJsonParse(text);
  const name = String(source.name || "");

  if (MARKDOWN_FILE_PATTERN.test(name)) {
    return "markdown";
  }

  if (jsonValue && jsonValue.paths) {
    return "openapi";
  }

  if (jsonValue && Array.isArray(jsonValue.item)) {
    return "postman";
  }

  if (jsonValue && isPostmanRequestObject(jsonValue)) {
    return "postman";
  }

  if (Array.isArray(jsonValue) && jsonValue.some((entry) => isPostmanRequestObject(entry))) {
    return "postman";
  }

  if (/\.java$/i.test(source.name) || /@(RestController|Controller)\b/.test(text)) {
    return "java";
  }

  if (/postman/i.test(name) || /"request"\s*:\s*\{|"url"\s*:\s*\{|"info"\s*:\s*\{|"item"\s*:\s*\[/i.test(text)) {
    return "postman";
  }

  if (looksLikeMarkdownContent(text)) {
    return "markdown";
  }

  if (/^\s*(GET|POST|PUT|PATCH|DELETE)\b/im.test(text)) {
    return "text";
  }

  if (text.startsWith("{") || text.startsWith("[")) {
    return jsonValue ? "text" : "unknown";
  }

  if (/\b(openapi|swagger)\s*:/.test(text) || /\.ya?ml$/i.test(source.name)) {
    return "openapi";
  }

  return "text";
}

function parseUnknownSource(source, warnings) {
  const fallbackWarnings = [];
  const items = parseGenericTextSource(source, fallbackWarnings);
  if (items.length) {
    warnings.push(`${source.name}: 未识别标准结构，已按文本中的 URL/接口行兜底提取。`);
    return items;
  }

  warnings.push(`${source.name}: 无法识别来源类型。`);
  return [];
}

function parseOpenApiSource(source, warnings) {
  const doc = safeJsonParse(source.content.trim());
  if (!doc) {
    warnings.push(`${source.name}: 当前版本仅内置 OpenAPI JSON 解析，YAML 可后续补上。`);
    return [];
  }

  const items = [];
  const paths = doc.paths || {};

  Object.entries(paths).forEach(([path, operationMap]) => {
    if (!operationMap || typeof operationMap !== "object") {
      return;
    }

    HTTP_METHODS.forEach((method) => {
      const operation = operationMap[method];
      if (!operation || typeof operation !== "object") {
        return;
      }

      items.push({
        sourceName: source.name,
        sourceType: "openapi",
        method: method.toUpperCase(),
        path,
        summary: operation.summary || operation.operationId || operation.description || "",
        description: operation.description || "",
        tags: Array.isArray(operation.tags) ? operation.tags : [],
        controller: operation["x-controller-name"] || "",
        operationId: operation.operationId || "",
      });
    });
  });

  return items;
}

function parsePostmanSource(source, warnings) {
  const doc = safeJsonParse(source.content.trim());
  if (!doc) {
    return parseUnknownSource(source, warnings);
  }

  const items = [];

  if (isPostmanRequestObject(doc)) {
    const singleItem = convertPostmanEntryToItem(doc, source.name, []);
    return singleItem ? [singleItem] : [];
  }

  if (!Array.isArray(doc.item)) {
    if (Array.isArray(doc)) {
      doc.forEach((entry) => {
        const converted = convertPostmanEntryToItem(entry, source.name, []);
        if (converted) {
          items.push(converted);
        }
      });

      if (items.length) {
        return items;
      }
    }

    return parseUnknownSource(source, warnings);
  }

  function walk(collectionItems, trail = []) {
    collectionItems.forEach((entry) => {
      if (Array.isArray(entry.item)) {
        walk(entry.item, [...trail, entry.name].filter(Boolean));
        return;
      }

      const converted = convertPostmanEntryToItem(entry, source.name, trail);
      if (converted) {
        items.push(converted);
      }
    });
  }

  walk(doc.item);
  return items;
}

function isPostmanRequestObject(value) {
  if (!value || typeof value !== "object") {
    return false;
  }

  return Boolean(
    value.request &&
      typeof value.request === "object" &&
      (typeof value.request.method === "string" || value.request.url || value.url)
  );
}

function convertPostmanEntryToItem(entry, sourceName, trail) {
  if (!entry || typeof entry !== "object") {
    return null;
  }

  const request = entry.request && typeof entry.request === "object" ? entry.request : entry;
  const rawUrl = request.url || entry.url;
  const path = extractPostmanPath(rawUrl);
  const rawUrlText = typeof rawUrl === "string" ? rawUrl : rawUrl?.raw || "";

  if (!path || path === "/") {
    return null;
  }

  return {
    sourceName,
    sourceType: "postman",
    method: String(request.method || entry.method || "GET").toUpperCase(),
    path,
    summary: normalizePostmanName(entry.name, path, rawUrlText),
    description: normalizeMetadataText(request.description || entry.description || ""),
    tags: Array.isArray(trail) ? trail : [],
    controller: "",
    operationId: extractOperationIdFromPath(path),
  };
}

function normalizePostmanName(name, path, rawUrlText) {
  const text = String(name || "").trim();
  if (!text) {
    return humanizeIdentifier(extractOperationIdFromPath(path)) || "";
  }

  if (/^https?:\/\//i.test(text)) {
    return extractUrlLineSummary("", rawUrlText || text);
  }

  const sanitized = normalizeMetadataText(text);
  if (sanitized) {
    return sanitized;
  }

  return humanizeIdentifier(extractOperationIdFromPath(path)) || "";
}

function parseJavaControllerSource(source) {
  const text = source.content;
  const classMatch = text.match(/\bclass\s+([A-Za-z0-9_]+)/);
  const className = classMatch ? classMatch[1] : "";
  const header = classMatch ? text.slice(0, classMatch.index) : text;
  const classBasePaths = extractRequestPaths(header);
  const classTag = extractClassTag(header);
  const methodRegex =
    /((?:@\w+(?:\([^)]*\))?\s*)+)\s*(?:public|protected|private)\s+[^{;=]+\s+([A-Za-z0-9_]+)\s*\([^)]*\)/gms;
  const items = [];

  let match;
  while ((match = methodRegex.exec(text))) {
    const annotations = match[1];
    const methodName = match[2];
    const mappings = extractJavaMethodMappings(annotations);

    mappings.forEach((mapping) => {
      items.push({
        sourceName: source.name,
        sourceType: "java",
        method: mapping.method,
        path: joinJavaPaths(classBasePaths[0] || "", mapping.path || ""),
        summary: extractJavaSummary(annotations) || methodName,
        description: "",
        tags: [classTag, extractMethodTag(annotations)].filter(Boolean),
        controller: className,
        operationId: methodName,
      });
    });
  }

  return items;
}

function parseMarkdownSource(source, warnings) {
  const lines = source.content.split(/\r?\n/);
  const items = [];
  let inferredMethodCount = 0;
  const isAllApiMapSource = isAllApiMapMarkdownSource(source.name);
  let headingLevel1 = "";
  let headingLevel2 = "";
  let headingLevel3 = "";
  let pendingMethod = "";
  let pendingSummary = "";
  let pendingDescription = "";
  let inCodeFence = false;

  lines.forEach((line) => {
    const cleanLine = line.trim();
    if (!cleanLine) {
      return;
    }

    if (/^```/.test(cleanLine)) {
      inCodeFence = !inCodeFence;
      return;
    }

    if (!inCodeFence) {
      const heading1Match = cleanLine.match(/^#\s+(.+)$/);
      if (heading1Match) {
        const headingText = normalizeMetadataText(heading1Match[1].replace(/[`*_]/g, " "));
        headingLevel1 = isAllApiMapSource ? stripMarkdownHeadingAnnotation(headingText) : headingText;
        headingLevel2 = "";
        headingLevel3 = "";
        pendingMethod = "";
        pendingSummary = "";
        pendingDescription = "";
        return;
      }

      const heading2Match = cleanLine.match(/^##\s+(.+)$/);
      if (heading2Match) {
        headingLevel2 = normalizeMetadataText(heading2Match[1].replace(/[`*_]/g, " "));
        if (!isAllApiMapSource) {
          headingLevel3 = "";
        }
        pendingMethod = "";
        pendingSummary = "";
        pendingDescription = "";
        return;
      }

      const heading3Match = cleanLine.match(/^###\s+(.+)$/);
      if (heading3Match) {
        headingLevel3 = normalizeMetadataText(heading3Match[1].replace(/[`*_]/g, " "));
        pendingSummary = headingLevel3;
        const methodFromHeading = extractMarkdownMethod(heading3Match[1]);
        if (methodFromHeading) {
          pendingMethod = methodFromHeading;
        }
      }

      const methodFieldMatch = cleanLine.match(
        /^[-*+]\s*(?:method|http method|request method|\u8BF7\u6C42\u65B9\u6CD5)\s*[:：]\s*`?([A-Z]+)`?/i
      );
      if (methodFieldMatch) {
        pendingMethod = methodFieldMatch[1].toUpperCase();
        return;
      }

      const summaryFieldMatch = cleanLine.match(
        /^[-*+]\s*(?:summary|description|desc|\u63CF\u8FF0|\u8BF4\u660E)\s*[:：]\s*(.+)$/i
      );
      if (summaryFieldMatch) {
        pendingDescription = normalizeMetadataText(summaryFieldMatch[1].replace(/[`*_]/g, " "));
        return;
      }

      const pathFieldMatch = cleanLine.match(
        /^[-*+]\s*(?:path|url|\u8DEF\u5F84|\u63A5\u53E3\u8DEF\u5F84)\s*[:：]\s*(.+)$/i
      );
      if (pathFieldMatch) {
        const path = extractMarkdownPath(pathFieldMatch[1]);
        if (!path || isStaticResourcePath(path)) {
          return;
        }

        const method =
          extractMarkdownMethod(pathFieldMatch[1]) ||
          pendingMethod ||
          inferMethodFromUrl(path, `${pendingSummary} ${pendingDescription} ${cleanLine}`);

        if (!method) {
          return;
        }

        if (!pendingMethod) {
          inferredMethodCount += 1;
        }

        items.push(
          createMarkdownItemFromContext(
            {
              sourceName: source.name,
              sourceType: "markdown",
              method,
              path,
              summary: pendingSummary || pendingDescription,
              description: pendingDescription,
              tags: [],
              controller: "",
              operationId: extractOperationIdFromPath(path),
              actionHint: buildAllApiMapOperationName(isAllApiMapSource, cleanLine, ""),
            },
            headingLevel1,
            headingLevel2,
            headingLevel3,
            isAllApiMapSource
          )
        );
        return;
      }

      const genericFieldMatch = cleanLine.match(/^[-*+]\s*[^:：]{1,30}\s*[:：]\s*(.+)$/);
      if (genericFieldMatch) {
        const path = extractStrictMarkdownPath(genericFieldMatch[1]);
        if (path && !isStaticResourcePath(path)) {
          const method =
            extractMarkdownMethod(genericFieldMatch[1]) ||
            pendingMethod ||
            inferMethodFromUrl(path, `${pendingSummary} ${pendingDescription} ${cleanLine}`);

          if (!method) {
            return;
          }

          if (!pendingMethod) {
            inferredMethodCount += 1;
          }

          items.push(
            createMarkdownItemFromContext(
              {
                sourceName: source.name,
                sourceType: "markdown",
                method,
                path,
                summary: pendingSummary || pendingDescription,
                description: pendingDescription,
                tags: [],
                controller: "",
                operationId: extractOperationIdFromPath(path),
                actionHint: buildAllApiMapOperationName(isAllApiMapSource, cleanLine, ""),
              },
              headingLevel1,
              headingLevel2,
              headingLevel3,
              isAllApiMapSource
            )
          );
          return;
        }
      }
    }

    const parsed = parseMarkdownMethodPathLine(cleanLine, source.name);
    if (!parsed) {
      return;
    }

    if (parsed.inferredMethod) {
      inferredMethodCount += 1;
    }

    items.push(
      createMarkdownItemFromContext(
        {
          ...parsed.item,
          summary: parsed.item.summary || pendingSummary,
          description: parsed.item.description || pendingDescription,
        },
        headingLevel1,
        headingLevel2,
        headingLevel3,
        isAllApiMapSource
      )
    );
  });

  if (!items.length) {
    const fallbackWarnings = [];
    const fallbackItems = parseGenericTextSource(source, fallbackWarnings).map((item) => ({
      ...item,
      sourceType: "markdown",
    }));

    if (fallbackItems.length) {
      warnings.push(`${source.name}: markdown parser fallback to generic text parser.`);
      return fallbackItems;
    }

    warnings.push(`${source.name}: no API entries matched in markdown content.`);
    return [];
  }

  if (inferredMethodCount > 0) {
    warnings.push(`${source.name}: inferred HTTP method for ${inferredMethodCount} markdown entries.`);
  }

  return items;
}

function parseMarkdownMethodPathLine(line, sourceName) {
  const normalized = normalizeLineForEndpointMatch(line);
  if (!normalized) {
    return null;
  }
  const isAllApiMapSource = isAllApiMapMarkdownSource(sourceName);

  const standardMatch = normalized.match(/(?:^|\|)\s*(GET|POST|PUT|PATCH|DELETE)\s*(?:\||\s)\s*([^\s|`]+)\s*(?:\||\s)*(.*)$/i);
  if (standardMatch) {
    const endpointMeta = parseEndpointToken(standardMatch[2]);
    const path = endpointMeta.path;
    if (!path || isStaticResourcePath(path)) {
      return null;
    }
    return {
      inferredMethod: false,
      item: {
        sourceName,
        sourceType: "markdown",
        method: standardMatch[1].toUpperCase(),
        path,
        summary: cleanLineSummary(standardMatch[3]),
        description: "",
        tags: [],
        controller: "",
        operationId: extractOperationIdFromPath(path),
        actionHint: buildAllApiMapOperationName(isAllApiMapSource, normalized, endpointMeta.actionHint),
      },
    };
  }

  const reverseMatch = normalized.match(/([^\s|`]+)\s+(GET|POST|PUT|PATCH|DELETE)\s+(.*)$/i);
  if (reverseMatch) {
    const endpointMeta = parseEndpointToken(reverseMatch[1]);
    const path = endpointMeta.path;
    if (!path || isStaticResourcePath(path)) {
      return null;
    }
    return {
      inferredMethod: false,
      item: {
        sourceName,
        sourceType: "markdown",
        method: reverseMatch[2].toUpperCase(),
        path,
        summary: cleanLineSummary(reverseMatch[3]),
        description: "",
        tags: [],
        controller: "",
        operationId: extractOperationIdFromPath(path),
        actionHint: buildAllApiMapOperationName(isAllApiMapSource, normalized, endpointMeta.actionHint),
      },
    };
  }

  const urlOnlyMatch = normalized.match(/https?:\/\/[^\s)>"']+/i);
  if (!urlOnlyMatch) {
    return null;
  }

  const rawUrl = urlOnlyMatch[0];
  const path = normalizeUrlPath(rawUrl);
  if (isStaticResourcePath(path)) {
    return null;
  }

  const method = inferMethodFromUrl(rawUrl, normalized);
  if (!method) {
    return null;
  }

  return {
    inferredMethod: true,
    item: {
      sourceName,
      sourceType: "markdown",
      method,
      path,
      summary: extractUrlLineSummary(normalized, rawUrl),
      description: normalizeMetadataText(normalized),
      tags: [],
      controller: "",
      operationId: extractOperationIdFromPath(path),
      actionHint: buildAllApiMapOperationName(isAllApiMapSource, normalized, ""),
    },
  };
}

function normalizeLineForEndpointMatch(line) {
  return String(line || "")
    .replace(/^[-*+]\s+/, "")
    .replace(/^\d+\.\s+/, "")
    .replace(/`([^`]+)`/g, "$1")
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, "$1 $2")
    .replace(/<([^>]+)>/g, "$1")
    .trim();
}

function createMarkdownItemFromContext(item, headingLevel1, headingLevel2, headingLevel3 = "", isAllApiMapSource = false) {
  const tags = [];
  const primaryHeading = isAllApiMapSource ? stripMarkdownHeadingAnnotation(headingLevel1) : headingLevel1;
  const secondaryHeading = isAllApiMapSource
    ? headingLevel3 || headingLevel2
    : isMarkdownMetaHeading(headingLevel2) && headingLevel3
      ? headingLevel3
      : headingLevel2;
  const headingOperationName = isAllApiMapSource ? extractOperationFromMarkdownApiName(headingLevel3 || headingLevel2) : "";

  if (primaryHeading && !isMarkdownMetaHeading(primaryHeading)) {
    tags.push(primaryHeading);
  }
  if (secondaryHeading && !isMarkdownMetaHeading(secondaryHeading)) {
    tags.push(secondaryHeading);
  }

  return {
    ...item,
    tags: item.tags && item.tags.length ? item.tags : tags,
    forcedModule1: isAllApiMapSource ? primaryHeading : item.forcedModule1,
    forcedModule2: isAllApiMapSource ? secondaryHeading : item.forcedModule2,
    actionHint: item.actionHint || headingOperationName,
  };
}

function isAllApiMapMarkdownSource(sourceName) {
  return /(^|[\\/])all_api_map\.md$/i.test(String(sourceName || "").trim());
}

function isGeneratedApiDocToolInputSource(sourceName) {
  return /(^|[\\/])(?:all_api_doc_tool_input|.+_api_doc_tool_input)\.txt$/i.test(String(sourceName || "").trim());
}

function parseGeneratedToolInputSummary(summary, sourceName) {
  if (!isGeneratedApiDocToolInputSource(sourceName)) {
    return {};
  }

  const parts = String(summary || "").trim().split(/\s+/).filter(Boolean);
  if (parts.length < 3) {
    return {};
  }

  return {
    forcedModule1: normalizeMetadataText(parts[0]),
    forcedModule2: normalizeMetadataText(parts[1]),
    actionHint: normalizeActionHint(parts.slice(2).join(" ")),
    summary: normalizeMetadataText(parts.slice(2).join(" ")),
  };
}

function stripMarkdownHeadingAnnotation(value) {
  return normalizeMetadataText(
    String(value || "")
      .replace(/\s*[（(][^（）()]*[）)]\s*/g, " ")
      .replace(/\s*(接口总清单|接口清单)\s*$/g, " ")
  ).trim();
}

function buildAllApiMapOperationName(isAllApiMapSource, markdownLine, endpointActionHint) {
  if (!isAllApiMapSource) {
    return endpointActionHint || "";
  }

  // all_api_map.md 是二次整理来源：生成的新接口名要优先沿用 md 里已经写好的接口名，
  // 这样“【方法】-【模块】-【功能】-操作”里的“操作”不会再被路径关键字重新推断。
  return (
    extractAllApiMapInlineApiName(markdownLine) ||
    extractOperationFromMarkdownApiName(markdownLine) ||
    normalizeActionHint(endpointActionHint) ||
    ""
  );
}

function extractAllApiMapInlineApiName(markdownLine) {
  const text = normalizeMarkdownInlineApiNameText(markdownLine);
  if (!text) {
    return "";
  }

  // 支持 all_api_map.md 单行接口里显式写出的接口名字段，例如：
  // - POST /xxx | 接口名：新增基金 | 函数：save
  const fieldMatch = text.match(
    /(?:^|\|)\s*(?:接口名|接口名称|接口标题|API名称|api名称|名称|操作)\s*[:：]\s*([^|]+)/i
  );
  if (!fieldMatch) {
    return "";
  }

  return normalizeAllApiMapOperationName(fieldMatch[1]);
}

function extractOperationFromMarkdownApiName(value) {
  const text = normalizeMarkdownInlineApiNameText(value);
  if (!text) {
    return "";
  }

  // 兼容 api_doc_tool 自己导出的标题：### 【POST】-【模块】-【功能】-新增
  // 只取最后的“操作”部分，不把整个标题当作操作名。
  const standardNameMatch = text.match(/^【(?:GET|POST|PUT|PATCH|DELETE)】(?:-\s*【[^】]*】){1,2}-\s*(.+)$/i);
  if (standardNameMatch) {
    return normalizeAllApiMapOperationName(standardNameMatch[1]);
  }

  return "";
}

function normalizeMarkdownInlineApiNameText(value) {
  // 这里只做轻量清洗，不能调用 normalizeMetadataText。
  // all_api_map.md 的接口行常带 `${id}` 这类占位符，整行清洗会被误判成 payload dump，导致接口名字段丢失。
  return String(value || "")
    .replace(/`([^`]+)`/g, "$1")
    .replace(/\s+/g, " ")
    .trim();
}

function normalizeAllApiMapOperationName(value) {
  return normalizeActionHint(
    String(value || "")
      .replace(/\s*\|\s*.*$/g, " ")
      .replace(/\s*(?:函数|function|func|API文件|api file|来源组件|source component)\s*[:：].*$/i, " ")
      .replace(/^[-*+]\s*/, " ")
      .replace(/^#+\s*/, " ")
      .replace(/[`*_]/g, " ")
  );
}

function extractMarkdownMethod(value) {
  const methodMatch = String(value || "").match(/\b(GET|POST|PUT|PATCH|DELETE)\b/i);
  return methodMatch ? methodMatch[1].toUpperCase() : "";
}

function extractMarkdownPath(value) {
  const text = String(value || "").trim();
  if (!text) {
    return "";
  }

  const urlInLinkMatch = text.match(/\((https?:\/\/[^)\s`]+|\/[^)\s`]+)\)/i);
  if (urlInLinkMatch) {
    return normalizeMarkdownPathCandidate(urlInLinkMatch[1]);
  }

  const codeSpanMatch = text.match(/`([^`]+)`/);
  if (codeSpanMatch) {
    const codeSpanPathMatch = codeSpanMatch[1].match(/https?:\/\/[^\s)>"']+|\/[^\s|`]+/i);
    if (codeSpanPathMatch) {
      return normalizeMarkdownPathCandidate(codeSpanPathMatch[0]);
    }
  }

  const urlMatch = text.match(/https?:\/\/[^\s)>"']+/i);
  if (urlMatch) {
    return normalizeMarkdownPathCandidate(urlMatch[0]);
  }

  const pathMatch = text.match(/\/[^\s|`)>]+/);
  if (pathMatch) {
    return normalizeMarkdownPathCandidate(pathMatch[0]);
  }

  return "";
}

function extractStrictMarkdownPath(value) {
  const text = String(value || "").trim();
  if (!text) {
    return "";
  }

  const codeSpanMatch = text.match(/`([^`]+)`/);
  const target = (codeSpanMatch ? codeSpanMatch[1] : text).trim();
  if (!target) {
    return "";
  }

  const urlMatch = target.match(/^https?:\/\/[^\s)>"']+/i);
  if (urlMatch) {
    return normalizeMarkdownPathCandidate(urlMatch[0]);
  }

  const directPathMatch = target.match(/^\/[^\s|`)>]+/);
  if (directPathMatch) {
    return normalizeMarkdownPathCandidate(directPathMatch[0]);
  }

  const inlinePathMatch = target.match(/\s(\/[^\s|`)>]+)/);
  if (inlinePathMatch) {
    return normalizeMarkdownPathCandidate(inlinePathMatch[1]);
  }

  return "";
}

function normalizeMarkdownPathCandidate(rawValue) {
  const value = String(rawValue || "").trim().replace(/[),.;]+$/, "");
  if (!value) {
    return "";
  }

  if (/^https?:\/\//i.test(value)) {
    return normalizeUrlPath(value);
  }

  if (value.startsWith("/")) {
    return value;
  }

  return "";
}

function normalizeEndpointPathToken(rawValue) {
  const value = String(rawValue || "").trim().replace(/[),.;]+$/, "");
  if (!value) {
    return "";
  }

  if (/^https?:\/\//i.test(value)) {
    return normalizeUrlPath(value);
  }

  if (value.startsWith("/")) {
    return value;
  }

  if (/^[a-z0-9._${}-]+(?:\/[a-z0-9._${}-]+)+(?:\?[^\s|`]+)?$/i.test(value)) {
    return `/${value.replace(/^\/+/, "")}`;
  }

  return "";
}

function parseEndpointToken(rawValue) {
  const value = String(rawValue || "").trim();
  if (!value) {
    return {
      path: "",
      actionHint: "",
    };
  }

  let pathValue = value;
  let actionHint = "";
  const bracketMatch = value.match(/^(.*?)[（(]([^（）()]*)[）)]$/);
  if (bracketMatch) {
    pathValue = bracketMatch[1].trim();
    actionHint = normalizeActionHint(bracketMatch[2]);
  }

  return {
    path: normalizeEndpointPathToken(pathValue),
    actionHint,
  };
}

function normalizeActionHint(value) {
  let text = normalizeMetadataText(String(value || ""));
  while (/^操作\s*[:：]\s*/i.test(text)) {
    text = text.replace(/^操作\s*[:：]\s*/i, "").trim();
  }

  return text;
}

function isMarkdownMetaHeading(label) {
  const normalized = String(label || "").trim().toLowerCase();
  if (!normalized) {
    return true;
  }

  return [
    "\u8BF4\u660E",
    "\u5165\u53E3\u6587\u4EF6",
    "\u6A21\u5757\u63A5\u53E3",
    "\u8F93\u5165\u6E90",
    "\u8F6C\u6362\u7ED3\u679C",
    "result",
    "notes",
  ].includes(normalized);
}

function looksLikeMarkdownContent(text) {
  const value = String(text || "");
  if (!value) {
    return false;
  }

  if (/^\s{0,3}#{1,6}\s+\S+/m.test(value)) {
    return true;
  }

  if (/```[\s\S]*```/m.test(value)) {
    return true;
  }

  if (/^\s*\|[^|\n]+\|[^|\n]+\|/m.test(value)) {
    return true;
  }

  if (/^\s*[-*+]\s+(?:path|url|method|\u8DEF\u5F84|\u8BF7\u6C42\u65B9\u6CD5)\s*[:：]/im.test(value)) {
    return true;
  }

  return false;
}

function parseGenericTextSource(source, warnings) {
  const lines = source.content.split(/\r?\n/);
  const items = [];
  let inferredMethodCount = 0;

  lines.forEach((line) => {
    const cleanLine = line.trim();
    if (!cleanLine) {
      return;
    }

    const standardMatch = cleanLine.match(/(?:^|\|)\s*(GET|POST|PUT|PATCH|DELETE)\s*(?:\||\s)\s*([^\s|]+)\s*(?:\||\s)*(.*)$/i);
    if (standardMatch) {
      const endpointMeta = parseEndpointToken(standardMatch[2]);
      const path = endpointMeta.path;
      if (!path || isStaticResourcePath(path)) {
        return;
      }
      const generatedMeta = parseGeneratedToolInputSummary(standardMatch[3], source.name);

      items.push({
        sourceName: source.name,
        sourceType: "text",
        method: standardMatch[1].toUpperCase(),
        path,
        summary: cleanLineSummary(generatedMeta.summary || standardMatch[3]),
        description: "",
        tags: [],
        controller: "",
        operationId: extractOperationIdFromPath(path),
        actionHint: generatedMeta.actionHint || endpointMeta.actionHint,
        forcedModule1: generatedMeta.forcedModule1,
        forcedModule2: generatedMeta.forcedModule2,
      });
      return;
    }

    const reverseMatch = cleanLine.match(/([^\s|]+)\s+(GET|POST|PUT|PATCH|DELETE)\s+(.*)$/i);
    if (reverseMatch) {
      const endpointMeta = parseEndpointToken(reverseMatch[1]);
      const path = endpointMeta.path;
      if (!path || isStaticResourcePath(path)) {
        return;
      }
      const generatedMeta = parseGeneratedToolInputSummary(reverseMatch[3], source.name);

      items.push({
        sourceName: source.name,
        sourceType: "text",
        method: reverseMatch[2].toUpperCase(),
        path,
        summary: cleanLineSummary(generatedMeta.summary || reverseMatch[3]),
        description: "",
        tags: [],
        controller: "",
        operationId: extractOperationIdFromPath(path),
        actionHint: generatedMeta.actionHint || endpointMeta.actionHint,
        forcedModule1: generatedMeta.forcedModule1,
        forcedModule2: generatedMeta.forcedModule2,
      });
      return;
    }

    const urlOnlyMatch = cleanLine.match(/https?:\/\/[^\s)>"']+/i);
    if (urlOnlyMatch) {
      const rawUrl = urlOnlyMatch[0];
      const path = normalizeUrlPath(rawUrl);
      if (isStaticResourcePath(path)) {
        return;
      }

      const method = inferMethodFromUrl(rawUrl, cleanLine);
      if (!method) {
        return;
      }

      items.push({
        sourceName: source.name,
        sourceType: "text",
        method,
        path,
        summary: extractUrlLineSummary(cleanLine, rawUrl),
        description: normalizeMetadataText(cleanLine),
        tags: [],
        controller: "",
        operationId: extractOperationIdFromPath(path),
        actionHint: "",
      });
      inferredMethodCount += 1;
    }
  });

  if (!items.length) {
    warnings.push(`${source.name}: 文本中未匹配到接口行。当前支持 METHOD + PATH、PATH + METHOD，以及纯 URL 行。`);
  } else if (inferredMethodCount) {
    warnings.push(`${source.name}: 识别到 ${inferredMethodCount} 行纯 URL，已按路径关键字自动推断请求方法。`);
  }

  return items;
}

function enrichItem(item) {
  const action = inferAction(item);
  const { module1, module2 } = inferModules(item, action);

  return {
    ...item,
    action,
    module1,
    module2,
    standardName: `【${item.method}】-【${module1}】-【${module2}】-${action}`,
  };
}

function inferAction(item) {
  const explicitAction = normalizeActionHint(item.actionHint);
  if (explicitAction) {
    return explicitAction;
  }

  if (isAllApiMapMarkdownSource(item.sourceName)) {
    // 兜底处理：部分 markdown 形态会把 `接口名：xxx` 保留在 summary/description 中。
    // 只要 md 明确写了接口名，就用它作为操作名，避免又回退成“查询/新增/处理”。
    const markdownApiName = extractAllApiMapInlineApiName([item.summary, item.description].filter(Boolean).join(" | "));
    if (markdownApiName) {
      return markdownApiName;
    }
  }

  const method = String(item.method || "").toUpperCase();
  const rawActionSegment = extractActionPathSegment(item.path);
  const pathAction = findActionByHaystack(normalizeForSearch(rawActionSegment));
  if (pathAction) {
    return pathAction;
  }

  const operationAction = findActionByHaystack(normalizeForSearch(item.operationId));
  if (operationAction) {
    return operationAction;
  }

  const secondaryHaystack = normalizeForSearch(
    [stripActionInferenceNoise(item.summary), stripActionInferenceNoise(item.description)].filter(Boolean).join(" ")
  );
  const secondaryAction = findActionByHaystack(secondaryHaystack);
  if (secondaryAction) {
    return secondaryAction;
  }

  return DEFAULT_ACTION_BY_METHOD[method] || "处理";
}

function findActionByHaystack(haystack) {
  if (!haystack) {
    return "";
  }

  for (const [action, tokens] of ACTION_RULES) {
    if (tokens.some((token) => haystack.includes(normalizeForSearch(token)))) {
      return action;
    }
  }

  return "";
}

function stripActionInferenceNoise(value) {
  return String(value || "")
    .split("|")
    .map((segment) => segment.trim())
    .filter(Boolean)
    .map((segment) => {
      const functionMatch = segment.match(/^(?:函数|function|func)\s*[:：]\s*`?([^`]+?)`?$/i);
      if (functionMatch) {
        return functionMatch[1];
      }

      if (/^(?:API文件|来源组件|组件文件|api file|source component|component file)\s*[:：]/i.test(segment)) {
        return "";
      }

      return segment
        .replace(/`src\/[^`]+`/gi, " ")
        .replace(/\bsrc\/[^\s|`]+/gi, " ")
        .replace(/\b[a-z]:\\[^\s|`]+/gi, " ")
        .trim();
    })
    .filter(Boolean)
    .join(" ");
}

function extractActionPathSegment(path) {
  const segments = String(path || "")
    .split("?")[0]
    .split("/")
    .map((segment) => segment.trim())
    .filter(Boolean)
    .filter((segment) => !/^\{.+\}$/.test(segment))
    .filter((segment) => !/^\d+$/.test(segment));

  return segments.length ? segments[segments.length - 1] : "";
}

function inferModules(item, action) {
  const splitTags = flattenTags(item.tags);
  const pathSegments = extractMeaningfulPathSegments(item.path);
  const controllerLabel = humanizeIdentifier(item.controller);
  const summaryEntity = extractEntityFromSummary(item.summary, action);
  const forcedModule1 = normalizeMetadataText(item.forcedModule1 || "");
  const forcedModule2 = normalizeMetadataText(item.forcedModule2 || "");

  let module1 = forcedModule1 || splitTags[0] || controllerLabel || humanizeIdentifier(pathSegments[0]) || "未分类模块";
  let module2 =
    forcedModule2 ||
    splitTags[1] ||
    summaryEntity ||
    humanizeIdentifier(pathSegments[1]) ||
    humanizeIdentifier(pathSegments[0]) ||
    "通用功能";

  if (!forcedModule1) {
    module1 = beautifyLabel(module1, true);
  }
  if (!forcedModule2) {
    module2 = beautifyLabel(module2, false);
  }

  if (!forcedModule2 && (!module2 || module2 === module1)) {
    module2 = summaryEntity && summaryEntity !== module1 ? summaryEntity : "通用功能";
  }

  return {
    module1,
    module2,
  };
}

function dedupeItems(items) {
  const seen = new Set();
  return items.filter((item) => {
    const key = [
      String(item.method || "").toUpperCase(),
      normalizeEndpointSignature(item.path),
      normalizeForSearch(item.module1 || ""),
      normalizeForSearch(item.module2 || ""),
    ].join("::");
    if (seen.has(key)) {
      return false;
    }
    seen.add(key);
    return true;
  });
}

function groupItems(items) {
  const moduleMap = new Map();

  items.forEach((item) => {
    if (!moduleMap.has(item.module1)) {
      moduleMap.set(item.module1, new Map());
    }

    const featureMap = moduleMap.get(item.module1);
    if (!featureMap.has(item.module2)) {
      featureMap.set(item.module2, []);
    }

    featureMap.get(item.module2).push(item);
  });

  return Array.from(moduleMap.entries()).map(([module1, featureMap]) => ({
    module1,
    features: Array.from(featureMap.entries()).map(([module2, items]) => ({
      module2,
      items,
    })),
  }));
}

function buildMarkdown(groupedModules) {
  if (!groupedModules.length) {
    return "# 未识别到有效接口";
  }

  const lines = [];

  groupedModules.forEach((module, moduleIndex) => {
    lines.push(`# ${module.module1}`);
    lines.push("");

    module.features.forEach((feature) => {
      lines.push(`## ${feature.module2}`);
      lines.push("");

      feature.items.forEach((item) => {
        lines.push(`### ${item.standardName}`);
        lines.push(`- 路径：\`${item.path}\``);
        if (item.summary) {
          lines.push(`- 描述：${item.summary}`);
        }
        if (item.tags && item.tags.length) {
          lines.push(`- 标签：${item.tags.join(" / ")}`);
        }
        lines.push(`- 来源：\`${item.sourceName}\``);
        lines.push("");
      });
    });

    if (moduleIndex !== groupedModules.length - 1) {
      lines.push("");
    }
  });

  return lines.join("\n").trim();
}

function setAnalysisState({ usefulItems, filteredItems, groupedModules, activeDetailView }) {
  analysisState.usefulItems = Array.isArray(usefulItems) ? usefulItems : [];
  analysisState.filteredItems = Array.isArray(filteredItems) ? filteredItems : [];
  analysisState.groupedModules = Array.isArray(groupedModules) ? groupedModules : [];
  analysisState.activeDetailView = resolveDetailView(activeDetailView);
  updateStatButtonState();
  renderActiveDetailList();
}

function resolveDetailView(preferredView) {
  const preferred = String(preferredView || "useful");
  if (preferred === "filtered" && analysisState.filteredItems.length) {
    return "filtered";
  }

  if (preferred === "modules" && analysisState.groupedModules.length) {
    return "modules";
  }

  if (analysisState.usefulItems.length) {
    return "useful";
  }

  if (analysisState.filteredItems.length) {
    return "filtered";
  }

  if (analysisState.groupedModules.length) {
    return "modules";
  }

  return "useful";
}

function setDetailView(view) {
  analysisState.activeDetailView = resolveDetailView(view);
  updateStatButtonState();
  renderActiveDetailList();
}

function updateStatButtonState() {
  const buttonConfigs = [
    ["useful", elements.usefulStatButton, analysisState.usefulItems.length],
    ["filtered", elements.filteredStatButton, analysisState.filteredItems.length],
    ["modules", elements.moduleStatButton, analysisState.groupedModules.length],
  ];

  buttonConfigs.forEach(([view, button, count]) => {
    if (!button) {
      return;
    }

    button.disabled = count === 0;
    button.classList.toggle("is-active", analysisState.activeDetailView === view);
  });
}

function renderActiveDetailList() {
  const detailConfigs = {
    useful: {
      title: "有用接口详情",
      hint: "识别后保留下来的有效接口，按标准命名展示。",
      empty: "当前没有可展示的有用接口。",
    },
    filtered: {
      title: "过滤接口详情",
      hint: "展示本次被过滤的接口，以及对应过滤原因。",
      empty: "当前没有被过滤的接口。",
    },
    modules: {
      title: "一级模块详情",
      hint: "展示一级模块、二级功能数量和包含的接口数量。",
      empty: "当前没有一级模块详情。",
    },
  };

  const currentView = detailConfigs[analysisState.activeDetailView] ? analysisState.activeDetailView : "useful";
  elements.resultListTitle.textContent = detailConfigs[currentView].title;
  elements.resultListHint.textContent = detailConfigs[currentView].hint;

  if (currentView === "filtered") {
    renderFilteredItems(analysisState.filteredItems, detailConfigs[currentView].empty);
    return;
  }

  if (currentView === "modules") {
    renderModuleDetails(analysisState.groupedModules, detailConfigs[currentView].empty);
    return;
  }

  renderUsefulItems(analysisState.usefulItems, detailConfigs[currentView].empty);
}

function renderUsefulItems(items, emptyText) {
  if (!items.length) {
    elements.resultList.innerHTML = `<p class="empty-state">${escapeHtml(emptyText)}</p>`;
    return;
  }

  elements.resultList.innerHTML = items.map((item) => buildUsefulItemCard(item)).join("");
}

function renderFilteredItems(items, emptyText) {
  if (!items.length) {
    elements.resultList.innerHTML = `<p class="empty-state">${escapeHtml(emptyText)}</p>`;
    return;
  }

  elements.resultList.innerHTML = items.map((item) => buildFilteredItemCard(item)).join("");
}

function renderModuleDetails(modules, emptyText) {
  if (!modules.length) {
    elements.resultList.innerHTML = `<p class="empty-state">${escapeHtml(emptyText)}</p>`;
    return;
  }

  elements.resultList.innerHTML = modules.map((module) => buildModuleCard(module)).join("");
}

function buildUsefulItemCard(item) {
  return `
    <article class="api-card">
      <div class="api-card-header">
        <h4 class="api-card-title">${escapeHtml(item.standardName)}</h4>
        <span class="method-badge">${escapeHtml(item.method)}</span>
      </div>
      <div class="path-line">${escapeHtml(item.path)}</div>
      <p class="meta-line">模块：${escapeHtml(item.module1)} / ${escapeHtml(item.module2)}</p>
      <p class="meta-line">描述：${escapeHtml(item.summary || "无")}</p>
      <p class="meta-line">来源：${escapeHtml(item.sourceName)}</p>
    </article>
  `;
}

function buildFilteredItemCard(item) {
  return `
    <article class="api-card">
      <div class="api-card-header">
        <h4 class="api-card-title">${escapeHtml(`【${item.method || "UNKNOWN"}】 ${item.path || "/"}`)}</h4>
        <span class="method-badge">${escapeHtml(item.method || "N/A")}</span>
      </div>
      <div class="path-line">${escapeHtml(item.path || "/")}</div>
      <p class="meta-line">过滤原因：${escapeHtml(item.ignoreReason || "命中过滤规则")}</p>
      <p class="meta-line">描述：${escapeHtml(item.summary || item.description || "无")}</p>
      <p class="meta-line">来源：${escapeHtml(item.sourceName || "未知来源")}</p>
    </article>
  `;
}

function buildModuleCard(module) {
  const featureNames = module.features.map((feature) => feature.module2).filter(Boolean);
  const interfaceCount = module.features.reduce((sum, feature) => sum + feature.items.length, 0);
  const sourceNames = Array.from(
    new Set(
      module.features.flatMap((feature) => feature.items.map((item) => item.sourceName)).filter(Boolean)
    )
  );

  return `
    <article class="api-card">
      <div class="api-card-header">
        <h4 class="api-card-title">${escapeHtml(module.module1)}</h4>
        <span class="method-badge">${escapeHtml(`${interfaceCount} 个接口`)}</span>
      </div>
      <p class="meta-line">二级功能数：${escapeHtml(String(module.features.length))}</p>
      <p class="meta-line">包含功能：${escapeHtml(featureNames.join("、") || "无")}</p>
      <p class="meta-line">来源文件：${escapeHtml(sourceNames.join("、") || "无")}</p>
    </article>
  `;
}

function renderMarkdown(markdown) {
  latestMarkdown = markdown;
  elements.markdownOutput.textContent = markdown;
  elements.copyButton.disabled = !markdown || markdown === "# 未识别到有效接口";
  elements.downloadButton.disabled = !markdown || markdown === "# 未识别到有效接口";
}

function updateStats(usefulCount, filteredCount, moduleCount) {
  elements.usefulCount.textContent = String(usefulCount);
  elements.filteredCount.textContent = String(filteredCount);
  elements.moduleCount.textContent = String(moduleCount);
  updateStatButtonState();
}

function renderWarnings(messages) {
  if (!messages.length) {
    elements.warnings.hidden = true;
    elements.warnings.innerHTML = "";
    return;
  }

  elements.warnings.hidden = false;
  elements.warnings.innerHTML = messages
    .map((message) => `<div class="warning-item">${escapeHtml(message)}</div>`)
    .join("");
}

function parseIgnoreKeywords(rawValue) {
  return rawValue
    .split(/[,\n，]/)
    .map((value) => value.trim().toLowerCase())
    .filter(Boolean);
}

function shouldIgnore(item, ignoreKeywords) {
  return Boolean(getIgnoreReason(item, ignoreKeywords));
}

function getIgnoreReason(item, ignoreKeywords) {
  if (isSupportInterface(item)) {
    return "命中公共支撑接口过滤规则";
  }

  if (isPseudoInterface(item)) {
    return "命中伪接口/静态资源过滤规则";
  }

  const fields = [item.path, item.summary, item.description, ...(item.tags || []), item.controller].filter(Boolean);
  const matchedKeyword = ignoreKeywords.find((keyword) => fields.some((field) => matchesIgnoreKeyword(field, keyword)));
  return matchedKeyword ? `命中过滤关键词：${matchedKeyword}` : "";
}

function isSupportInterface(item) {
  const normalizedPath = normalizeEndpointSignature(item.path);
  return SUPPORT_INTERFACE_PATTERNS.some((pattern) => pattern.test(normalizedPath));
}

function normalizeEndpointSignature(path) {
  return normalizeUrlPath(path)
    .split("?")[0]
    .replace(/\/\d+(?=\/|$)/g, "/{id}")
    .replace(/\/[0-9a-f]{8,}(?=\/|$)/gi, "/{id}")
    .replace(/\/+/g, "/")
    .toLowerCase();
}

function flattenTags(tags) {
  return (tags || [])
    .flatMap((tag) => String(tag || "").split(/[>/｜|]|--|—|:|：|\/|\\|→|⇒|-/))
    .map((part) => String(part || "").trim())
    .filter((part) => part && !ACTION_SEGMENTS.has(part.toLowerCase()));
}

function extractMeaningfulPathSegments(path) {
  return String(path || "")
    .split("?")[0]
    .split("/")
    .map((segment) => segment.trim())
    .filter(Boolean)
    .filter((segment) => !/^\{.+\}$/.test(segment))
    .filter((segment) => !/^\d+$/.test(segment))
    .filter((segment) => !GENERIC_SEGMENTS.has(segment.toLowerCase()))
    .filter((segment) => !ACTION_SEGMENTS.has(segment.toLowerCase()));
}

function extractEntityFromSummary(summary, action) {
  if (!summary) {
    return "";
  }

  if (!/[\u4e00-\u9fa5]/.test(summary)) {
    const englishTokens = String(summary)
      .toLowerCase()
      .replace(/[^a-z0-9\s/_-]/g, " ")
      .split(/[\s/_-]+/)
      .map((token) => token.trim())
      .filter(Boolean)
      .filter((token) => !ENGLISH_ACTION_WORDS.has(token))
      .filter((token) => !ENGLISH_NOISE_WORDS.has(token));

    if (englishTokens.length) {
      return englishTokens.map((token) => TERM_MAP[token] || token.charAt(0).toUpperCase() + token.slice(1)).join("");
    }
  }

  const cleaned = String(summary)
    .replace(/[（(].*?[)）]/g, "")
    .replace(/接口|API|api|功能/g, "")
    .replace(/列表查询|分页查询|分页|查询|查看|获取|详情|新增|创建|添加|保存|修改|编辑|更新|删除|导入|导出|下载|上传|审核|审批|提交/g, "")
    .replace(/通过ID|根据ID|按ID|id|ID/g, "")
    .replace(/\s+/g, "")
    .trim();

  if (!cleaned) {
    return "";
  }

  if (action === "查询" && cleaned.endsWith("列表")) {
    return cleaned.slice(0, -2) || cleaned;
  }

  return cleaned;
}

function beautifyLabel(value, isPrimary) {
  const raw = String(value || "").trim();
  if (!raw) {
    return "";
  }

  const withoutNoise = raw
    .replace(/Controller|controller|Feign|Api|API|Service|service/g, "")
    .replace(/[{}_]/g, " ")
    .replace(/\s+/g, " ")
    .trim();

  if (/[\u4e00-\u9fa5]/.test(withoutNoise)) {
    return withoutNoise;
  }

  const translated = humanizeIdentifier(withoutNoise);
  if (!translated) {
    return "";
  }

  if (isPrimary && translated.length <= 6 && !translated.endsWith("管理")) {
    return `${translated}管理`;
  }

  if (!isPrimary && translated.endsWith("管理")) {
    return translated.replace(/管理$/, "信息");
  }

  return translated;
}

function humanizeIdentifier(rawValue) {
  const raw = String(rawValue || "")
    .replace(/Controller|controller|Feign|Api|API|Service|service/g, "")
    .replace(/[{}]/g, "")
    .trim();

  if (!raw) {
    return "";
  }

  if (/[\u4e00-\u9fa5]/.test(raw)) {
    return raw.replace(/\s+/g, "");
  }

  const tokens = raw
    .replace(/([a-z])([A-Z])/g, "$1 $2")
    .split(/[\s._/-]+/)
    .map((token) => token.trim().toLowerCase())
    .filter(Boolean)
    .filter((token) => !GENERIC_SEGMENTS.has(token));

  if (!tokens.length) {
    return "";
  }

  return tokens
    .map((token) => TERM_MAP[token] || token.charAt(0).toUpperCase() + token.slice(1))
    .join("");
}

function normalizeForSearch(value) {
  return String(value || "")
    .toLowerCase()
    .replace(/\s+/g, "")
    .replace(/[_-]/g, "");
}

function matchesIgnoreKeyword(fieldValue, keyword) {
  const field = String(fieldValue || "");
  const trimmedKeyword = String(keyword || "").trim();
  if (!trimmedKeyword) {
    return false;
  }

  if (/^[a-z0-9-]+$/i.test(trimmedKeyword)) {
    const escaped = trimmedKeyword.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    const boundaryRegex = new RegExp(`(^|[^a-z0-9])${escaped}([^a-z0-9]|$)`, "i");
    return boundaryRegex.test(field.toLowerCase());
  }

  return field.includes(trimmedKeyword);
}

function safeJsonParse(value) {
  try {
    return JSON.parse(value);
  } catch {
    try {
      const normalized = String(value || "")
        .replace(/^\uFEFF/, "")
        .replace(/^\s*\/\/.*$/gm, "")
        .replace(/\/\*[\s\S]*?\*\//g, "")
        .replace(/,\s*([}\]])/g, "$1");
      return JSON.parse(normalized);
    } catch {
      return null;
    }
  }
}

function cleanLineSummary(value) {
  return normalizeMetadataText(String(value || "").replace(/^\|+|\|+$/g, ""));
}

function extractUrlLineSummary(line, rawUrl) {
  const stripped = normalizeMetadataText(String(line || "").replace(rawUrl, " ").replace(/\s+/g, " ").trim());
  if (stripped && !/^(GET|POST|PUT|PATCH|DELETE)$/i.test(stripped)) {
    return stripped;
  }

  const operationId = extractOperationIdFromPath(normalizeUrlPath(rawUrl));
  return humanizeIdentifier(operationId) || "";
}

function extractOperationIdFromPath(path) {
  const segments = extractMeaningfulPathSegments(path);
  if (!segments.length) {
    return "";
  }

  return segments[segments.length - 1];
}

function inferMethodFromUrl(rawUrl, line) {
  const urlPath = normalizeUrlPath(rawUrl);
  if (isStaticResourcePath(urlPath)) {
    return "";
  }

  const pathText = `${urlPath} ${line || ""}`.toLowerCase();

  if (/[?&]/.test(rawUrl) && /\b(get|query|list|page|detail|info|search|find)\b/i.test(pathText)) {
    return "GET";
  }

  const keywordRules = [
    ["DELETE", /\b(delete|remove|cancel|del)\b/i],
    ["PUT", /\b(update|edit|modify|change)\b/i],
    ["POST", /\b(save|add|create|insert|submit|upload|import|batchsave|batchadd)\b/i],
    ["GET", /\b(get|query|list|page|detail|info|search|find|isopen|check)\b/i],
  ];

  for (const [method, regex] of keywordRules) {
    if (regex.test(pathText)) {
      return method;
    }
  }

  if (rawUrl.includes("?")) {
    return "GET";
  }

  return "";
}

function extractPostmanPath(urlValue) {
  if (!urlValue) {
    return "/";
  }

  if (typeof urlValue === "string") {
    return normalizeUrlPath(urlValue);
  }

  if (typeof urlValue.raw === "string") {
    return normalizeUrlPath(urlValue.raw);
  }

  if (Array.isArray(urlValue.path)) {
    return `/${urlValue.path.join("/")}`;
  }

  if (typeof urlValue.path === "string") {
    return normalizeUrlPath(urlValue.path);
  }

  return "/";
}

function normalizeUrlPath(raw) {
  const value = String(raw).trim();
  if (!value) {
    return "/";
  }

  try {
    const url = new URL(value);
    return url.pathname || "/";
  } catch {
    return value.startsWith("/") ? value.split("?")[0] : `/${value.split("?")[0]}`;
  }
}

function isStaticResourcePath(path) {
  const normalizedPath = normalizeUrlPath(path).split("?")[0];
  return STATIC_RESOURCE_PATH_PATTERN.test(normalizedPath);
}

function normalizeMetadataText(value) {
  const text = String(value || "")
    .replace(/^\|+|\|+$/g, "")
    .replace(/\s+/g, " ")
    .trim();

  if (!text) {
    return "";
  }

  if (looksLikePayloadDump(text) || looksLikeJsonFieldFragment(text)) {
    return "";
  }

  return text;
}

function looksLikePayloadDump(value) {
  const text = String(value || "").trim();
  if (!text) {
    return false;
  }

  if (/\\?"raw\\?"\s*:/.test(text)) {
    return true;
  }

  const escapedQuoteCount = (text.match(/\\"/g) || []).length;
  const jsonKeyValueCount =
    (text.match(/"[^"]{1,40}"\s*:\s*("[^"]*"|null|true|false|-?\d+|\{|\[)/g) || []).length +
    (text.match(/\\"[^"]{1,40}\\"\s*:\s*(\\"[^"]*\\"|null|true|false|-?\d+|\{|\[)/g) || []).length;

  if (escapedQuoteCount >= 4 || jsonKeyValueCount >= 3) {
    return true;
  }

  return text.length > 120 && /[{}[\]]/.test(text) && /:\s*("|null|true|false|-?\d+|\{|\[)/i.test(text);
}

function looksLikeJsonFieldFragment(value) {
  const text = String(value || "").trim();
  if (!text || /[\u4e00-\u9fa5]/.test(text)) {
    return false;
  }

  return /^[\\"'\s]*[a-z_][a-z0-9_-]{0,30}[\\"'\s]*:\s*[\\"']?.{0,40}$/i.test(text);
}

function isPseudoInterface(item) {
  if (isStaticResourcePath(item.path)) {
    return true;
  }

  const metadataFields = [item.summary, item.description].filter(Boolean);
  if (!metadataFields.length) {
    return false;
  }

  const payloadLikeCount = metadataFields.filter((field) => looksLikePayloadDump(field)).length;
  if (payloadLikeCount >= 1 && !isLikelyBusinessApiPath(item.path)) {
    return true;
  }

  return false;
}

function isLikelyBusinessApiPath(path) {
  const segments = extractMeaningfulPathSegments(path);
  if (!segments.length) {
    return false;
  }

  return segments.some((segment) => /[a-z\u4e00-\u9fa5]/i.test(segment));
}

async function createOcrWorker() {
  const workerOptions = {
    logger: (message) => {
      if (!message || !message.status) {
        return;
      }

      const progressText =
        typeof message.progress === "number" ? ` ${Math.round(message.progress * 100)}%` : "";
      setOcrStatus(`图片识别中：${translateOcrStatus(message.status)}${progressText}`);
    },
  };

  const createdWorker = window.Tesseract.createWorker(workerOptions);
  const worker = typeof createdWorker?.then === "function" ? await createdWorker : createdWorker;

  if (!worker || typeof worker.recognize !== "function") {
    throw new Error("OCR 引擎初始化失败，未获得可用识别器。");
  }

  if (typeof worker.load === "function") {
    await worker.load();
  }

  if (typeof worker.loadLanguage === "function") {
    await worker.loadLanguage(OCR_LANGUAGE);
  }

  if (typeof worker.initialize === "function") {
    await worker.initialize(OCR_LANGUAGE);
  }

  return worker;
}

function translateOcrStatus(status) {
  const statusMap = {
    loading: "加载引擎",
    "loading tesseract core": "加载核心",
    "initializing tesseract": "初始化引擎",
    "loading language traineddata": "加载语言包",
    "initializing api": "初始化 OCR",
    "recognizing text": "识别文本",
  };

  return statusMap[status] || status;
}

function setOcrStatus(message) {
  if (!elements.ocrStatus) {
    return;
  }

  if (!message) {
    elements.ocrStatus.hidden = true;
    elements.ocrStatus.textContent = "";
    return;
  }

  elements.ocrStatus.hidden = false;
  elements.ocrStatus.textContent = message;
}

function isImageFile(file) {
  return Boolean(file && ((file.type || "").startsWith("image/") || IMAGE_FILE_PATTERN.test(file.name || "")));
}

function normalizeOcrText(text) {
  return String(text || "")
    .replace(/\r/g, "")
    .split("\n")
    .map((line) => normalizeOcrLine(line))
    .filter(Boolean)
    .join("\n");
}

function normalizeOcrLine(line) {
  let value = String(line || "")
    .replace(/[“”]/g, '"')
    .replace(/[‘’]/g, "'")
    .replace(/[：]/g, ":")
    .replace(/[，]/g, ",")
    .replace(/\s+/g, " ")
    .trim();

  if (!value) {
    return "";
  }

  value = value
    .replace(/\bG\s*E\s*T\b/gi, "GET")
    .replace(/\bP\s*O\s*S\s*T\b/gi, "POST")
    .replace(/\bP\s*U\s*T\b/gi, "PUT")
    .replace(/\bP\s*A\s*T\s*C\s*H\b/gi, "PATCH")
    .replace(/\bD\s*E\s*L\s*E\s*T\s*E\b/gi, "DELETE")
    .replace(/h\s*t\s*t\s*p\s*s?\s*:\s*\/\s*\/\s*/gi, (match) =>
      match.toLowerCase().includes("https") ? "https://" : "http://"
    );

  const urlTailMatch = value.match(/https?:\/\/.*$/i);
  if (urlTailMatch) {
    const normalizedTail = urlTailMatch[0]
      .replace(/\s+/g, "")
      .replace(/[|]/g, "/")
      .replace(/，/g, ",");
    value = `${value.slice(0, urlTailMatch.index).trim()} ${normalizedTail}`.trim();
  }

  value = value.replace(/^\W+/, "").trim();
  return value;
}

function extractRequestPaths(annotationBlock) {
  const mappingMatch = annotationBlock.match(/@RequestMapping\s*\(([\s\S]*?)\)/);
  if (!mappingMatch) {
    return [""];
  }

  const paths = extractQuotedPaths(mappingMatch[1]);
  return paths.length ? paths : [""];
}

function extractJavaMethodMappings(annotationBlock) {
  const directMappings = [
    ["GET", /@GetMapping\s*\(([\s\S]*?)\)/g],
    ["POST", /@PostMapping\s*\(([\s\S]*?)\)/g],
    ["PUT", /@PutMapping\s*\(([\s\S]*?)\)/g],
    ["PATCH", /@PatchMapping\s*\(([\s\S]*?)\)/g],
    ["DELETE", /@DeleteMapping\s*\(([\s\S]*?)\)/g],
  ];

  const mappings = [];

  directMappings.forEach(([method, regex]) => {
    let match;
    while ((match = regex.exec(annotationBlock))) {
      const paths = extractQuotedPaths(match[1]);
      if (!paths.length) {
        mappings.push({ method, path: "" });
      } else {
        paths.forEach((path) => mappings.push({ method, path }));
      }
    }
  });

  const requestRegex = /@RequestMapping\s*\(([\s\S]*?)\)/g;
  let requestMatch;
  while ((requestMatch = requestRegex.exec(annotationBlock))) {
    const methods = [...requestMatch[1].matchAll(/RequestMethod\.([A-Z]+)/g)].map((match) => match[1]);
    const paths = extractQuotedPaths(requestMatch[1]);
    const resolvedMethods = methods.length ? methods : ["GET"];
    const resolvedPaths = paths.length ? paths : [""];
    resolvedMethods.forEach((method) => {
      resolvedPaths.forEach((path) => {
        mappings.push({
          method,
          path,
        });
      });
    });
  }

  return mappings.length ? mappings : [{ method: "GET", path: "" }];
}

function extractQuotedPaths(value) {
  const matches = [...String(value || "").matchAll(/"([^"]+)"|'([^']+)'/g)];
  return matches.map((match) => match[1] || match[2]).filter(Boolean);
}

function extractClassTag(annotationBlock) {
  const tagMatch =
    annotationBlock.match(/@Tag\s*\(\s*name\s*=\s*"([^"]+)"/) ||
    annotationBlock.match(/@Api\s*\(\s*tags\s*=\s*"([^"]+)"/);
  return tagMatch ? tagMatch[1].trim() : "";
}

function extractMethodTag(annotationBlock) {
  const tagMatch = annotationBlock.match(/@Tag\s*\(\s*name\s*=\s*"([^"]+)"/);
  return tagMatch ? tagMatch[1].trim() : "";
}

function extractJavaSummary(annotationBlock) {
  const operationMatch =
    annotationBlock.match(/@Operation\s*\(([\s\S]*?)\)/) || annotationBlock.match(/@ApiOperation\s*\(([\s\S]*?)\)/);

  if (!operationMatch) {
    return "";
  }

  const summaryMatch =
    operationMatch[1].match(/summary\s*=\s*"([^"]+)"/) ||
    operationMatch[1].match(/value\s*=\s*"([^"]+)"/) ||
    operationMatch[1].match(/"([^"]+)"/);

  return summaryMatch ? summaryMatch[1].trim() : "";
}

function joinJavaPaths(basePath, methodPath) {
  const base = String(basePath || "").trim();
  const sub = String(methodPath || "").trim();
  return normalizeUrlPath(`${base}/${sub}`.replace(/\/+/g, "/"));
}

async function copyMarkdown() {
  if (!latestMarkdown) {
    return;
  }

  try {
    await navigator.clipboard.writeText(latestMarkdown);
  } catch {
    const fallbackInput = document.createElement("textarea");
    fallbackInput.value = latestMarkdown;
    document.body.appendChild(fallbackInput);
    fallbackInput.select();
    document.execCommand("copy");
    document.body.removeChild(fallbackInput);
  }

  elements.copyButton.textContent = "已复制";
  window.setTimeout(() => {
    elements.copyButton.textContent = "复制 Markdown";
  }, 1600);
}

function downloadMarkdown() {
  if (!latestMarkdown) {
    return;
  }

  const blob = new Blob([latestMarkdown], { type: "text/markdown;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "api-docs.md";
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
}

function loadSample() {
  elements.sourceType.value = "auto";
  elements.rawInput.value = SAMPLE_OPENAPI;
  analyzeSources();
}

function resetAll() {
  elements.fileInput.value = "";
  elements.imageInput.value = "";
  elements.folderInput.value = "";
  elements.rawInput.value = "";
  revokeAllPastedImageUrls();
  inputState.pastedImageFiles = [];
  elements.sourceType.value = "auto";
  elements.ignoreKeywords.value = DEFAULT_IGNORE_KEYWORDS.join(",");
  latestMarkdown = "";
  setOcrStatus("");
  updatePasteImageSummary();
  renderWarnings([]);
  renderSelectedFiles();
  setAnalysisState({
    usefulItems: [],
    filteredItems: [],
    groupedModules: [],
    activeDetailView: "useful",
  });
  renderMarkdown("# 等待转换");
  updateStats(0, 0, 0);
}

function escapeHtml(value) {
  return String(value || "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}
