import { useState } from "react";
import { useDropzone } from "react-dropzone";
import { uploadDocument } from "../../services/documentService";

function UploadModal({ onUpload }) {
  const [loading, setLoading] = useState(false);

  const onDrop = async (acceptedFiles) => {
    if (!acceptedFiles.length) return;

    setLoading(true);

    try {
      const res = await uploadDocument(acceptedFiles[0]);

      if (onUpload) {
        onUpload(res.document);
      }
    } catch (err) {
      console.error(err);
      alert("Upload failed");
    }

    setLoading(false);
  };

  const { getRootProps, getInputProps } = useDropzone({
    onDrop,
  });

  return (
    <div
      {...getRootProps()}
      className="border-2 border-dashed border-cyan-500 rounded-3xl p-16 text-center cursor-pointer hover:bg-cyan-500/10 transition"
    >
      <input {...getInputProps()} />

      <h2 className="text-5xl">📂</h2>

      <p className="mt-5 text-2xl font-semibold">
        {loading
          ? "Uploading..."
          : "Drag & Drop your industrial documents"}
      </p>

      <p className="text-slate-400 mt-3">
        PDF • DOCX • XLSX • Images
      </p>
    </div>
  );
}

export default UploadModal;