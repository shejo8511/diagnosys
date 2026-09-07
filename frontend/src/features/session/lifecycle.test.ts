import { describe, expect, it, vi } from "vitest";

import { ApiError } from "../../api/client";
import { createAppQueryClient } from "../../app/queryClient";
import { activateSession, clearSessionCache, getSessionSnapshot } from "./lifecycle";

describe("session cache boundaries", () => {
  it("clears patient, exam, company and identity queries on expiry, only once per session", async () => {
    const onExpired = vi.fn();
    const client = createAppQueryClient(onExpired);
    for (const key of [["patients", "list"], ["patients", "detail", 1], ["exams", "list"], ["exams", "detail", 1], ["company", "current"], ["session", "current"]]) {
      client.setQueryData(key, { previous: true });
    }
    const fail = (key: number) => client.fetchQuery({ queryKey: ["failed", key], queryFn: () => Promise.reject(new ApiError(403, "authentication_required", "safe")) });
    await expect(fail(1)).rejects.toBeInstanceOf(ApiError);
    expect(client.getQueryCache().getAll()).toHaveLength(0);
    await expect(fail(2)).rejects.toBeInstanceOf(ApiError);
    expect(onExpired).toHaveBeenCalledOnce();
    const version = clearSessionCache(client, "authenticating");
    activateSession(client, version);
    await expect(fail(3)).rejects.toBeInstanceOf(ApiError);
    expect(onExpired).toHaveBeenCalledTimes(2);
  });

  it("does not discard a valid session on a permission/CSRF denial", async () => {
    const client = createAppQueryClient();
    client.setQueryData(["session", "current"], { id: 7 });
    await expect(client.fetchQuery({ queryKey: ["forbidden"], queryFn: () => Promise.reject(new ApiError(403, "permission_denied", "safe")) })).rejects.toBeInstanceOf(ApiError);
    expect(getSessionSnapshot(client).status).toBe("active");
    expect(client.getQueryData(["session", "current"])).toEqual({ id: 7 });
  });

  it("prevents a late previous-session mutation from repopulating the new user's cache", async () => {
    const client = createAppQueryClient();
    let complete!: (value: { private: string }) => void;
    const finished = new Promise<{ private: string }>((resolve) => { complete = resolve; });
    const onSuccess = vi.fn((data: { private: string }) => { client.setQueryData(["patients", "detail", 1], data); });
    const mutation = client.getMutationCache().build(client, { mutationFn: () => finished, onSuccess });
    const pending = mutation.execute(undefined);
    const assertion = expect(pending).rejects.toMatchObject({ code: "session_changed" });
    await vi.waitFor(() => expect(mutation.state.status).toBe("pending"));
    const version = clearSessionCache(client, "logged-out");
    client.setQueryData(["session", "current"], { id: 8 });
    activateSession(client, version);
    complete({ private: "previous-user-clinical-data" });
    await assertion;
    expect(onSuccess).not.toHaveBeenCalled();
    expect(client.getQueryData(["patients", "detail", 1])).toBeUndefined();
    expect(client.getQueryData(["session", "current"])).toEqual({ id: 8 });
  });

  it("cancels a pending read so its late response cannot restore previous clinical data", async () => {
    const client = createAppQueryClient();
    let complete!: (value: string) => void;
    const result = new Promise<string>((resolve) => { complete = resolve; });
    const pending = client.fetchQuery({ queryKey: ["patients", "list"], queryFn: () => result }).catch(() => undefined);
    clearSessionCache(client, "logged-out");
    complete("previous-clinical-data");
    await pending;
    expect(client.getQueryCache().getAll()).toHaveLength(0);
  });

  it("rejects success if logout happens while a feature awaits cache invalidation", async () => {
    const client = createAppQueryClient();
    let finishInvalidating!: () => void;
    const invalidation = new Promise<void>((resolve) => { finishInvalidating = resolve; });
    const onSuccess = vi.fn(async () => {
      client.setQueryData(["patients", "detail", 1], { previous: true });
      await invalidation;
    });
    const navigateAfterSubmit = vi.fn();
    const mutation = client.getMutationCache().build(client, {
      mutationFn: () => Promise.resolve({ id: 1 }), onSuccess,
    });
    const pending = mutation.execute(undefined).then(navigateAfterSubmit);
    const assertion = expect(pending).rejects.toMatchObject({ code: "session_changed" });
    await vi.waitFor(() => expect(onSuccess).toHaveBeenCalledOnce());
    clearSessionCache(client, "logged-out");
    finishInvalidating();
    await assertion;
    expect(navigateAfterSubmit).not.toHaveBeenCalled();
    expect(client.getQueryCache().getAll()).toHaveLength(0);
  });
});
