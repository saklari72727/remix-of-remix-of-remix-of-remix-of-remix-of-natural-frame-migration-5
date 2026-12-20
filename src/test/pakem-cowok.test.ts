import { describe, expect, it } from "vitest";
import { canExportPoster, coverRect, POSTER_SIZE } from "@/lib/pakem-cowok";

describe("Pakem Cowok", () => {
  it("exports HD 2160 × 2880", () => {
    expect(POSTER_SIZE).toEqual({ width: 2160, height: 2880 });
  });
  it("requires the haircut photo, haircut name and capster name, not a capster photo", () => {
    expect(canExportPoster("foto.jpg", "Low Fade", "Budi")).toBe(true);
    expect(canExportPoster("", "Low Fade", "Budi")).toBe(false);
    expect(canExportPoster("foto.jpg", "   ", "Budi")).toBe(false);
    expect(canExportPoster("foto.jpg", "Low Fade", "")).toBe(false);
  });
  it("fills the photo area without distorting a portrait", () => {
    const rect = coverRect(1000, 2000, 2160, 1695);
    expect(rect.width).toBe(2160);
    expect(rect.height / rect.width).toBe(2);
    expect(rect.y).toBe((1695 - rect.height) / 2);
  });
});