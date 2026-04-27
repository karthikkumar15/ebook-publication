import type { EbookEntry } from "./types";

export const sampleEbooks: EbookEntry[] = [
  {
    slug: "sample-ai-skill-playbook",
    title: "Sample AI Skill Playbook",
    subtitle: "A reusable example ebook entry for the starter site.",
    topicsCovered: [
      "Skill frameworks",
      "Assessment strategy",
      "Capability mapping",
      "Deployment readiness",
    ],
    executiveSummary:
      "This sample ebook demonstrates the typed data contract expected by the starter site before real project content is ingested.",
    pageCount: 24,
    publicPdfPath: "/ebooks/sample-ai-skill-playbook/ebook.pdf",
    coverImage: "/ebooks/sample-ai-skill-playbook/cover.png",
    ogImage: "/ebooks/sample-ai-skill-playbook/og.png",
  },
];
