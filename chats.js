const fs = require("fs");
const path = require("path");

const INPUT_DIR = path.join(__dirname, "input", "chats");
const OUTPUT_DIR = path.join(__dirname, "output");
const MERGED_FILE = path.join(OUTPUT_DIR, "chats.txt");

// Ensure output directory exists
if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

function mergeChatFiles() {
  try {
    if (!fs.existsSync(INPUT_DIR)) {
      console.error(`Error: Directory not found at ${INPUT_DIR}`);
      console.log(
        "Please ensure the folder ./input/chats exists and contains .txt files.",
      );
      return;
    }

    // Read all .txt files in the input/chats folder
    const files = fs
      .readdirSync(INPUT_DIR)
      .filter((file) => file.endsWith(".txt"));

    if (files.length === 0) {
      console.log("No .txt files found in ./input/chats");
      return;
    }

    // Sort files alphabetically for consistent ordering
    files.sort();

    let combinedContent = "";

    files.forEach((file) => {
      const filePath = path.join(INPUT_DIR, file);
      const content = fs.readFileSync(filePath, "utf8");

      // Add a distinct header before each conversation
      combinedContent += `================================================================================\n`;
      combinedContent += `FILE: ${file}\n`;
      combinedContent += `================================================================================\n\n`;
      combinedContent += content.trim();
      combinedContent += `\n\n`;
    });

    // Write the combined content to the output file
    fs.writeFileSync(MERGED_FILE, combinedContent, "utf8");

    console.log(`Successfully merged ${files.length} chat file(s)!`);
    console.log(`Combined file output: ${MERGED_FILE}`);
  } catch (error) {
    console.error("Error combining chat files:", error.message);
  }
}

mergeChatFiles();
