"use client";

import { useState } from "react";
import { AnswerPanel } from "@/components/answer-panel";
import { QuestionBox } from "@/components/question-box";
import { ResumeUpload } from "@/components/resume-upload";
import { SourceList } from "@/components/source-list";
import { askQuestion, type QuerySource } from "@/lib/api";

export default function HomePage() {
  const [uploadedFileName, setUploadedFileName] = useState<string | null>(null);
  const [answer, setAnswer] = useState<string | null>(null);
  const [sources, setSources] = useState<QuerySource[]>([]);

  async function handleAsk(question: string) {
    const result = await askQuestion(question);
    setAnswer(result.answer);
    setSources(result.sources);
  }

  return (
    <main className="mx-auto flex min-h-screen w-full max-w-6xl flex-col px-4 py-8 sm:px-6 lg:px-8">
      <section className="rounded-[2rem] border border-white/10 bg-white/5 p-8 shadow-glow backdrop-blur">
        <div className="max-w-3xl space-y-4">
          <p className="text-sm font-semibold uppercase tracking-[0.28em] text-atlas-200">Atlas</p>
          <h1 className="text-4xl font-semibold tracking-tight text-white sm:text-5xl">
            Upload a resume, ask questions, and get answers with sources.
          </h1>
          <p className="max-w-2xl text-base leading-7 text-slate-300">
            This is the first simple frontend for Atlas. It sits on top of your FastAPI backend and keeps the
            experience focused on one clean flow.
          </p>
        </div>

        <div className="mt-6 rounded-2xl border border-white/10 bg-slate-950/40 px-4 py-3 text-sm text-slate-300">
          {uploadedFileName ? (
            <>
              Current resume: <span className="font-medium text-white">{uploadedFileName}</span>
            </>
          ) : (
            "No resume uploaded yet."
          )}
        </div>
      </section>

      <section className="mt-8 grid gap-6 lg:grid-cols-2">
        <ResumeUpload onUploaded={setUploadedFileName} />
        <QuestionBox onAsk={handleAsk} disabled={!uploadedFileName} />
      </section>

      <section className="mt-8 grid gap-6 lg:grid-cols-[1.5fr_1fr]">
        <AnswerPanel answer={answer} />
        <SourceList sources={sources} />
      </section>
    </main>
  );
}
