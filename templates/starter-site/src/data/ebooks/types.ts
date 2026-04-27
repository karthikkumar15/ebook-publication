export interface EbookEntry {
  slug: string;
  title: string;
  subtitle: string;
  topicsCovered: string[];
  executiveSummary: string;
  pageCount: number;
  publicPdfPath: string;
  coverImage: string;
  ogImage: string;
}
