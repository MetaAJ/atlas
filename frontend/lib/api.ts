const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000/api/v1";

export type ResumeUploadResponse = {
  filename: string;
  size: number;
  preview: string;
  status: string;
};

export type QuerySource = {
  filename: string;
  chunk_index: number;
};

export type QueryResponse = {
  answer: string;
  sources: QuerySource[];
};

export async function uploadResume(file: File): Promise<ResumeUploadResponse> {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${API_BASE_URL}/resume/upload`, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    throw new Error("Failed to upload resume");
  }

  return response.json();
}

export async function askQuestion(
  question: string,
  topK = 5,
): Promise<QueryResponse> {
  const response = await fetch(`${API_BASE_URL}/query/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      question,
      top_k: topK,
    }),
  });

  if (!response.ok) {
    throw new Error("Failed to ask question");
  }

  return response.json();
}