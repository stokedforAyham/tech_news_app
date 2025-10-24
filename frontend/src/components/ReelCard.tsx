import type { ArticleSummary } from "../types";

type Props = {
  summary: ArticleSummary;
};

export default function ReelCard({ summary }: Props) {
  console.log("Rendering summary:", summary);

  return (
    <div className="h-screen w-full flex justify-center items-center px-6 snap-start bg-black border border-red-500">
      <p className="text-lg text-white text-center">
        {summary.aiSummary || "No summary available"}
      </p>
    </div>
  );
}
