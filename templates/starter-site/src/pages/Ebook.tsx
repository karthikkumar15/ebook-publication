import { sampleEbooks } from "../data/ebooks/sample";

export default function Ebook() {
  const ebook = sampleEbooks[0];

  return (
    <main>
      <h1>{ebook.title}</h1>
      <p>{ebook.subtitle}</p>
      <h2>Topics Covered</h2>
      <ul>
        {ebook.topicsCovered.map((topic) => (
          <li key={topic}>{topic}</li>
        ))}
      </ul>
      <h2>Executive Summary</h2>
      <p>{ebook.executiveSummary}</p>
    </main>
  );
}
