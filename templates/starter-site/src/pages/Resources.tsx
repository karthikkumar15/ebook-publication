import { sampleCaseStudies } from "../data/case-studies/sample";
import { sampleEbooks } from "../data/ebooks/sample";

export default function Resources() {
  return (
    <main>
      <section>
        <h1>Resources</h1>
        <p>A reusable starter listing for ebooks and case studies.</p>
      </section>
      <section>
        <h2>Ebooks</h2>
        <ul>
          {sampleEbooks.map((ebook) => (
            <li key={ebook.slug}>
              <strong>{ebook.title}</strong>
              <p>{ebook.subtitle}</p>
            </li>
          ))}
        </ul>
      </section>
      <section>
        <h2>Case Studies</h2>
        <ul>
          {sampleCaseStudies.map((study) => (
            <li key={study.slug}>
              <strong>{study.title}</strong>
              <p>{study.summary}</p>
            </li>
          ))}
        </ul>
      </section>
    </main>
  );
}
