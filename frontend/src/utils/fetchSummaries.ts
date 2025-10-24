// frontend/src/utils/fetchSummaries.ts

import { collection, getDocs, query, where, orderBy } from "firebase/firestore";
import { db } from "../firebase";
import type { ArticleSummary } from "../types";

export const fetchSummaries = async (): Promise<ArticleSummary[]> => {
  const q = query(
    collection(db, "news_items"), // Replace with your real collection name
    where("is_active", "==", true),
    where("summarization_failed", "==", false),
    orderBy("published_date", "desc")
  );

  const snapshot = await getDocs(q);

  return snapshot.docs.map(doc => {
    const data = doc.data();
    return {
      id: doc.id,
      title: data.title,
      aiSummary: data.ai_summary,
      sourceName: data.source_name,
      sourceArticleUrl: data.source_article_url,
      publishedDate: data.published_date,
      generatedImageUrl: data.generated_image_url,
    };
  }) as ArticleSummary[];

};
