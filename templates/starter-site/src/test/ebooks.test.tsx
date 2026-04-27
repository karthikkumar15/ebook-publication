import { describe, expect, it } from "vitest";
import Ebook from "../pages/Ebook";
import { renderToStaticMarkup } from "react-dom/server";

describe("starter ebook page", () => {
  it("renders the sample ebook content", () => {
    const html = renderToStaticMarkup(<Ebook />);
    expect(html).toContain("Sample AI Skill Playbook");
    expect(html).toContain("Topics Covered");
  });
});
