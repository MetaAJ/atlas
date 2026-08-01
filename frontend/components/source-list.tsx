import type { QuerySource } from "@/lib/api";

type SourceListProps = {
  sources: QuerySource[];
};

export function SourceList({ sources }: SourceListProps) {
  return (
    <div className="rounded-3xl border border-white/10 bg-white/5 p-6 shadow-glow backdrop-blur">
      <p className="text-sm font-semibold uppercase tracking-[0.24em] text-atlas-200">Sources</p>
      <h2 className="mt-2 text-2xl font-semibold text-white">Reference Chunks</h2>
      <div className="mt-4 space-y-3">
        {sources.length > 0 ? (
          sources.map((source, index) => (
            <div key={`${source.filename}-${source.chunk_index}-${index}`} className="rounded-2xl border border-white/10 bg-slate-950/40 p-4 text-sm text-slate-200">
              <p className="font-medium text-white">{source.filename}</p>
              <p className="mt-1 text-slate-400">Chunk #{source.chunk_index}</p>
            </div>
          ))
        ) : (
          <p className="text-sm leading-6 text-slate-300">
            Sources will show up here once the backend returns referenced chunks.
          </p>
        )}
      </div>
    </div>
  );
}
