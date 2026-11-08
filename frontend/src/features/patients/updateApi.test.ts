import { describe, expect, it, vi } from "vitest";
import { jsonResponse, patientResponse, syntheticPatient } from "../../test/fixtures";
import { getPatient, updatePatient } from "./api";

describe("versioned Patient API", () => {
  it("captures the exact opaque GET ETag", async () => {
    const fetchMock = vi.fn<typeof fetch>().mockResolvedValue(patientResponse(syntheticPatient, '"opaque,/GET"'));
    vi.stubGlobal("fetch", fetchMock);
    await expect(getPatient(41)).resolves.toEqual({ patient: syntheticPatient, etag: '"opaque,/GET"' });
    expect(fetchMock).toHaveBeenCalledWith("/api/v1/patients/41/", expect.objectContaining({
      cache: "no-store", credentials: "same-origin",
    }));
  });

  it.each([undefined, 'W/"weak"', "unquoted"])("fails closed for invalid GET metadata %s", async etag => {
    vi.stubGlobal("fetch", vi.fn<typeof fetch>().mockResolvedValue(
      jsonResponse(syntheticPatient, 200, etag === undefined ? {} : { ETag: etag }),
    ));
    await expect(getPatient(41)).rejects.toMatchObject({ code: "invalid_etag" });
  });

  it("sends exact If-Match with CSRF and only the three approved fields", async () => {
    const fetchMock = vi.fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
      .mockResolvedValueOnce(patientResponse(syntheticPatient, '"opaque-new"'));
    vi.stubGlobal("fetch", fetchMock);
    const input = { identification: syntheticPatient.identification, full_name: syntheticPatient.full_name,
      birthday: syntheticPatient.birthday!, company: 99, user: 7, lock_version: 42, age: 99 };
    const result = await updatePatient(41, input, '"opaque-old,/token"');
    const [url, request] = fetchMock.mock.calls[1]!;
    expect(url).toBe("/api/v1/patients/41/");
    expect(request?.method).toBe("PATCH");
    expect(new Headers(request?.headers).get("If-Match")).toBe('"opaque-old,/token"');
    expect(new Headers(request?.headers).get("X-CSRFToken")).toBe("synthetic-csrf");
    expect(Object.keys(JSON.parse(request?.body as string) as object).sort()).toEqual(["birthday", "full_name", "identification"]);
    expect(result).toEqual({ patient: syntheticPatient, etag: '"opaque-new"' });
  });

  it("permits a partial update without sending an unchanged legacy null birthday", async () => {
    const fetchMock = vi.fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
      .mockResolvedValueOnce(patientResponse());
    vi.stubGlobal("fetch", fetchMock);
    await updatePatient(41, { full_name: syntheticPatient.full_name }, '"opaque"');
    expect(Object.keys(JSON.parse(fetchMock.mock.calls[1]?.[1]?.body as string) as object)).toEqual(["full_name"]);
  });

  it.each(["", 'W/"weak"', "invalid"])("does not request CSRF or PATCH with invalid If-Match %s", async etag => {
    const fetchMock = vi.fn<typeof fetch>(); vi.stubGlobal("fetch", fetchMock);
    await expect(updatePatient(41, { full_name: "Synthetic" }, etag)).rejects.toMatchObject({ code: "invalid_etag" });
    expect(fetchMock).not.toHaveBeenCalled();
  });

  it.each([undefined, 'W/"weak"'])("rejects successful PATCH with invalid metadata %s without replay", async etag => {
    const fetchMock = vi.fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
      .mockResolvedValueOnce(jsonResponse(syntheticPatient, 200, etag === undefined ? {} : { ETag: etag }));
    vi.stubGlobal("fetch", fetchMock);
    await expect(updatePatient(41, { full_name: syntheticPatient.full_name }, '"opaque"')).rejects.toMatchObject({ code: "invalid_etag" });
    expect(fetchMock).toHaveBeenCalledTimes(2);
  });

  it("accepts HTTP 200 no-op with unchanged ETag", async () => {
    vi.stubGlobal("fetch", vi.fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
      .mockResolvedValueOnce(patientResponse(syntheticPatient, '"opaque"')));
    await expect(updatePatient(41, {}, '"opaque"')).resolves.toEqual({ patient: syntheticPatient, etag: '"opaque"' });
  });

  it("rejects a resource identity mismatch", async () => {
    vi.stubGlobal("fetch", vi.fn<typeof fetch>().mockResolvedValue(patientResponse({ ...syntheticPatient, id: 42 })));
    await expect(getPatient(41)).rejects.toMatchObject({ code: "invalid_response" });
  });
});
