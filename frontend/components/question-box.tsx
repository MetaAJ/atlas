"use client";

import { useState } from "react";

type QuestionBoxProps = {
  onAsk: (question: string) => Promise<void>;
  disabled?: boolean;
};

export function QuestionBox({ onAsk, disabled }: QuestionBoxProps) {
  const [question, setQuestion] = useState("");
  const [error, setError] = useState<string | null>(null);

  async function handleAsk() {
    if (!question.trim()) {
      setError("Ask a question about the resume first.");
      return;
    }

    setError(null);

    try {
      await onAsk(question.trim());
    } catch {
      setError("Question request failed. Check the backend query endpoint.");
    }
  }

  return (
    <div className="rounded-3xl border border-white/10 bg-white/5 p-6 shadow-glow backdrop-blur">
      <div className="space-y-2">
        <p className="text-sm font-semibold uppercase tracking-[0.24em] text-atlas-200">Step 2</p>
        <h2 className="text-2xl font-semibold text-white">Ask Questions</h2>
        <p className="text-sm leading-6 text-slate-300">
          Ask Atlas anything about the uploaded resume. This will call your `/query` endpoint.
        </p>
      </div>

      <div className="mt-6 space-y-4">
        <textarea
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          placeholder="For example: What are the strongest skills in this resume?"
          rows={5}
          className="w-full rounded-2xl border border-white/10 bg-slate-950/40 px-4 py-3 text-sm text-white outline-none transition placeholder:text-slate-500 focus:border-atlas-300"
        />

        <button
          type="button"
          onClick={handleAsk}
          disabled={disabled}
          className="inline-flex items-center justify-center rounded-2xl bg-white px-5 py-3 text-sm font-semibold text-slate-950 transition hover:bg-slate-100 disabled:cursor-not-allowed disabled:opacity-60"
        >
          Ask Atlas
        </button>

        {error ? <p className="text-sm text-red-300">{error}</p> : null}
      </div>
    </div>
  );
}
