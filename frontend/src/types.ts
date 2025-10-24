// frontend/src/types.ts

export type ArticleSummary = {
  id: string;
  title: string;
  sourceName: string;
  sourceArticleUrl: string;
  publishedDate: string;
  aiSummary: string;
  generatedImageUrl?: string;
};
