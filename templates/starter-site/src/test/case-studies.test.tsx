import { describe, expect, it } from "vitest";
import CaseStudy from "../pages/CaseStudy";
import { renderToStaticMarkup } from "react-dom/server";

describe("starter case study page", () => {
  it("renders the sample case study content", () => {
    const html = renderToStaticMarkup(<CaseStudy />);
    expect(html).toContain("Sample Skill Acceleration Case Study");
    expect(html).toContain("Technology Services");
  });
});
