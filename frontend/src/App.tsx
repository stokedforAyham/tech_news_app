// frontend/src/App.tsx

import { useEffect, useState } from "react";
import { fetchSummaries } from "./utils/fetchSummaries";
import type { ArticleSummary } from "./types";
import ReelCard from "./components/ReelCard";

export default function App() {
  const [summaries, setSummaries] = useState<ArticleSummary[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchSummaries()
      .then((data) => {
        setSummaries(data);
        setLoading(false);
      })
      .catch((err) => {
        console.error("Error fetching summaries:", err);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return (
      <div className="h-screen bg-black text-white flex items-center justify-center">
        Loading...
      </div>
    );
  }

  return (
    <div className="bg-black text-white h-screen overflow-y-scroll snap-y snap-mandatory">
      {summaries.map((summary) => (
        <ReelCard key={summary.id} summary={summary} />
      ))}
    </div>
  );
}
