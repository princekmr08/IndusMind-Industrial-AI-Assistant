const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

// --------------------
// Mock Documents
// --------------------
let documents = [
  {
    _id: "1",
    filename: "Industrial_Report.pdf",
  },
  {
    _id: "2",
    filename: "Maintenance_Log.xlsx",
  },
];

// --------------------
// Mock Chat
// --------------------
let messages = [
  {
    id: 1,
    user: false,
    text: "👋 Hello! Welcome to IndusMind AI.",
  },
];

// --------------------
// Upload Document
// --------------------
export async function uploadDocument(file) {
  await sleep(1500);

  const newDoc = {
    _id: Date.now().toString(),
    filename: file.name,
  };

  documents.push(newDoc);

  return {
    success: true,
    document: newDoc,
  };
}

// --------------------
// Get Documents
// --------------------
export async function getDocuments() {
  await sleep(500);
  return documents;
}

// --------------------
// Delete Document
// --------------------
export async function deleteDocument(id) {
  await sleep(500);

  documents = documents.filter((doc) => doc._id !== id);

  return true;
}

// --------------------
// Ask Question
// --------------------
export async function askQuestion(question) {
  await sleep(2000);

  messages.push({
    id: Date.now(),
    user: true,
    text: question,
  });

const answer = `
# Industrial AI Analysis

### Summary

The uploaded maintenance report indicates:

- Pump is operational.
- Bearing vibration is above threshold.
- Cooling system requires inspection.

### Recommendation

1. Schedule preventive maintenance.
2. Replace worn bearings.
3. Recheck vibration after maintenance.

| Component | Status |
|-----------|--------|
| Pump | ✅ Good |
| Bearing | ⚠ Replace |
| Cooling | ⚠ Inspect |
`;

  messages.push({
    id: Date.now() + 1,
    user: false,
    text: answer,
  });

  return {
    answer,
    confidence: 96,
    sources: [
      "Industrial_Report.pdf",
      "Maintenance_Log.xlsx",
    ],
  };
}

// --------------------
// Get Chat Messages
// --------------------
export async function getMessages() {
  await sleep(300);
  return messages;
}