const fs = require("fs");
const path = require("path");

const INPUT_PATH = path.join(__dirname, "input", "postman.json");
const OUTPUT_DIR = path.join(__dirname, "output");
const ENDPOINTS_FILE = path.join(OUTPUT_DIR, "postman_endpoints.md");
const DOCS_FILE = path.join(OUTPUT_DIR, "postman_docs.md");

// Ensure output directory exists
if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

// Helper to flatten nested Postman folders/items
function extractItems(items, folderPath = []) {
  let results = [];

  for (const item of items) {
    if (item.item) {
      results = results.concat(
        extractItems(item.item, [...folderPath, item.name]),
      );
    } else if (item.request) {
      results.push({ ...item, category: folderPath.join(" > ") || "General" });
    }
  }

  return results;
}

// Generates structural schema header for downstream LLM prompts
function getEndpointSchemaHeader() {
  return `<!-- STRUCTURAL_SCHEMA_START
This document contains technical API endpoint specifications formatted for LLM parsing.
Each endpoint follows this exact structure:

### [HTTP_METHOD] [Endpoint Name]
- **Category:** [Folder Hierarchy]
- **Endpoint:** \`[HTTP_METHOD] [URL/Path]\`
- **Headers:** (Optional) List of key-value header parameters
- **Query Parameters:** (Optional) List of URL query parameters
- **Body Mode:** (Optional) Payload type (e.g., raw, urlencoded)
- **Body Payload:** (Optional) Request body schema/JSON sample
- **Responses:** (Optional) Array of recorded example responses:
  - **[Response Name]** (Status: [Code] [Status Text])
    - Headers: Recorded response headers
    - Body: Output response payload (JSON/Text)
STRUCTURAL_SCHEMA_END -->\n\n`;
}

// Format single endpoint spec (including responses) for LLM consumption
function formatEndpointSpec(item) {
  const req = item.request;
  const method = req.method || "GET";

  let rawUrl = "";
  if (typeof req.url === "string") {
    rawUrl = req.url;
  } else if (req.url && req.url.raw) {
    rawUrl = req.url.raw;
  }

  let spec = `### ${method} ${item.name}\n`;
  spec += `- **Category:** ${item.category}\n`;
  spec += `- **Endpoint:** \`${method} ${rawUrl}\` \n`;

  // Headers
  if (req.header && req.header.length > 0) {
    const activeHeaders = req.header.filter((h) => !h.disabled);
    if (activeHeaders.length > 0) {
      spec += `- **Headers:**\n`;
      activeHeaders.forEach((h) => {
        spec += `  - \`${h.key}\`: ${h.value || "N/A"}\n`;
      });
    }
  }

  // Query Params
  if (req.url && req.url.query && req.url.query.length > 0) {
    const activeQueryParams = req.url.query.filter((q) => !q.disabled);
    if (activeQueryParams.length > 0) {
      spec += `- **Query Parameters:**\n`;
      activeQueryParams.forEach((q) => {
        spec += `  - \`${q.key}\`: ${q.value || "N/A"}${q.description ? ` (${q.description.replace(/\n/g, " ")})` : ""}\n`;
      });
    }
  }

  // Body Payload
  if (req.body && req.body.mode) {
    spec += `- **Body Mode:** \`${req.body.mode}\` \n`;
    if (req.body.mode === "raw" && req.body.raw) {
      spec += `- **Body Payload:**\n\`\`\`json\n${req.body.raw.trim()}\n\`\`\`\n`;
    } else if (req.body.mode === "urlencoded" && req.body.urlencoded) {
      const activeBodyParams = req.body.urlencoded.filter((p) => !p.disabled);
      if (activeBodyParams.length > 0) {
        spec += `- **Body Params:**\n`;
        activeBodyParams.forEach((p) => {
          spec += `  - \`${p.key}\`: ${p.value || ""}\n`;
        });
      }
    }
  }

  // Endpoint Responses (Saved Postman Examples)
  if (item.response && item.response.length > 0) {
    spec += `- **Responses:**\n`;
    item.response.forEach((res) => {
      spec += `  - **${res.name || "Sample Response"}** (Status: ${res.code || "N/A"} ${res.status || ""})\n`;

      // Response Headers (if available)
      if (res.header && res.header.length > 0) {
        const keyHeaders = res.header.filter((h) =>
          ["content-type", "authorization"].includes(h.key.toLowerCase()),
        );
        if (keyHeaders.length > 0) {
          spec +=
            `    - **Response Headers:** ` +
            keyHeaders.map((h) => `\`${h.key}: ${h.value}\``).join(", ") +
            `\n`;
        }
      }

      // Response Body
      if (res.body) {
        spec += `    - **Response Body:**\n\`\`\`json\n${res.body.trim()}\n\`\`\`\n`;
      }
    });
  }

  spec += `\n---\n\n`;
  return spec;
}

// Format single endpoint documentation for LLM context
function formatEndpointDoc(item) {
  const req = item.request;
  const method = req.method || "GET";
  const description =
    item.description || req.description || "No description provided.";

  let doc = `### ${item.name} (${method})\n`;
  doc += `- **Category:** ${item.category}\n`;
  doc += `- **Summary & Usage:**\n${description.trim()}\n\n`;

  doc += `\n---\n\n`;
  return doc;
}

function processPostmanCollection() {
  try {
    if (!fs.existsSync(INPUT_PATH)) {
      console.error(`Error: File not found at ${INPUT_PATH}`);
      console.log(
        "Please make sure your Postman collection export is placed at ./input/postman.json",
      );
      return;
    }

    const rawData = fs.readFileSync(INPUT_PATH, "utf8");
    const collection = JSON.parse(rawData);

    const info = collection.info || {};
    const items = extractItems(collection.item || []);

    // Build Specifications Markdown with Schema Header
    let endpointsContent = getEndpointSchemaHeader();
    endpointsContent += `# API Technical Specifications\n`;
    endpointsContent += `**Collection Name:** ${info.name || "API Reference"}\n`;
    endpointsContent += `**Total Endpoints:** ${items.length}\n\n`;
    endpointsContent += `---\n\n`;

    // Build Documentation Markdown
    let docsContent = `# API Documentation & Context\n`;
    docsContent += `**Collection Name:** ${info.name || "API Reference"}\n`;
    if (info.description) {
      docsContent += `**Overview:** ${info.description}\n`;
    }
    docsContent += `\n---\n\n`;

    items.forEach((item) => {
      endpointsContent += formatEndpointSpec(item);
      docsContent += formatEndpointDoc(item);
    });

    // Write files to output folder
    fs.writeFileSync(ENDPOINTS_FILE, endpointsContent, "utf8");
    fs.writeFileSync(DOCS_FILE, docsContent, "utf8");

    console.log("Successfully generated updated LLM files!");
    console.log(` Specs generated:  ${ENDPOINTS_FILE}`);
    console.log(` Docs generated:   ${DOCS_FILE}`);
  } catch (error) {
    console.error("Failed to parse Postman collection:", error.message);
  }
}

processPostmanCollection();
