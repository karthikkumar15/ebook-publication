import { sampleCaseStudies } from "../data/case-studies/sample";

export default function CaseStudy() {
  const caseStudy = sampleCaseStudies[0];

  return (
    <main>
      <h1>{caseStudy.title}</h1>
      <p>{caseStudy.category}</p>
      <p>{caseStudy.summary}</p>
    </main>
  );
}
