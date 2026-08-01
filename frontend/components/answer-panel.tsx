type AnswerPanelProps = {
  answer: string | null;
};

export function AnswerPanel({ answer }: AnswerPanelProps) {
  return (
    <div className="rounded-3xl border border-white/10 bg-slate-950/60 p-6 shadow-glow">
      <p className="text-sm font-semibold uppercase tracking-[0.24em] text-atlas-200">AI Response</p>
      <h2 className="mt-2 text-2xl font-semibold text-white">Answer</h2>
      <div className="mt-4 min-h-24 rounded-2xl border border-white/10 bg-white/5 p-4 text-sm leading-6 text-slate-200">
        {answer ? answer : "Your answer will appear here after you ask a question."}
      </div>
    </div>
  );
}
