import { describe, expect, it } from "vitest";
import Resources from "../pages/Resources";
import { renderToStaticMarkup } from "react-dom/server";

describe("starter resources page", () => {
  it("renders both resource sections", () => {
    const html = renderToStaticMarkup(<Resources />);
    expect(html).toContain("Resources");
    expect(html).toContain("Ebooks");
    expect(html).toContain("Case Studies");
  });
});
