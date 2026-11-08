import { describe, expect, it } from "vitest";
import { syntheticPatient } from "../../test/fixtures";
import { PATIENT_FIELDS, dirtyPatientFields, normalizePatientPresentation, patientChanges, patientFormValues,
  patientServerFieldErrors, validatePatientPresentation } from "./formModel";
import { ApiError } from "../../api/client";
import { comparePatientFields, reconcilePatientDraft } from "./reconciliation";

describe("three-way Patient reconciliation", () => {
  for (const field of PATIENT_FIELDS) {
    it.each([
      ["base", "base", "UNCHANGED"], ["local", "base", "LOCAL_ONLY"],
      ["base", "server", "SERVER_ONLY"], ["same", "same", "SAME_RESULT"],
      ["local", "server", "OVERLAPPING_CONFLICT"],
    ])(`classifies ${field}: %s / %s as %s`, (local, latest, classification) => {
      const base = { ...syntheticPatient, [field]: "base" };
      expect(comparePatientFields(base, { ...patientFormValues(base), [field]: local },
        { ...base, [field]: latest })[field]).toBe(classification);
    });
  }

  it("reconciles disjoint changes and same results without changing any input", () => {
    const local = { ...patientFormValues(syntheticPatient), full_name: "Synthetic local", birthday: "2000-01-02" };
    const latest = { ...syntheticPatient, identification: "TEST000002", birthday: "2000-01-02" };
    const before = JSON.stringify([syntheticPatient, local, latest]);
    expect(reconcilePatientDraft(syntheticPatient, local, latest, {})).toEqual({
      full_name: local.full_name, identification: latest.identification, birthday: latest.birthday,
    });
    expect(JSON.stringify([syntheticPatient, local, latest])).toBe(before);
  });

  it("requires all overlapping decisions and accepts either explicit choice", () => {
    const local = { ...patientFormValues(syntheticPatient), full_name: "Synthetic local", identification: "TESTLOCAL" };
    const latest = { ...syntheticPatient, full_name: "Synthetic server", identification: "TESTSERVER" };
    expect(reconcilePatientDraft(syntheticPatient, local, latest, {})).toBeNull();
    expect(reconcilePatientDraft(syntheticPatient, local, latest, { full_name: "server" })).toBeNull();
    expect(reconcilePatientDraft(syntheticPatient, local, latest, { full_name: "server", identification: "local" }))
      .toEqual({ full_name: latest.full_name, identification: local.identification, birthday: local.birthday });
  });

  it("does not force a legacy null birthday into an unrelated PATCH", () => {
    const base = { ...syntheticPatient, birthday: null };
    const draft = { ...patientFormValues(base), full_name: " Synthetic changed " };
    expect(dirtyPatientFields(base, draft)).toEqual(["full_name"]);
    expect(patientChanges(base, draft)).toEqual({ full_name: "Synthetic changed" });
    expect(validatePatientPresentation(normalizePatientPresentation(draft), ["full_name"], false)).toEqual({});
  });

  it("reuses Create presentation rules without adding its future-date rule to PATCH", () => {
    const draft = { ...patientFormValues(syntheticPatient), birthday: "2099-01-01" };
    expect(validatePatientPresentation(draft).birthday).toBeTruthy();
    expect(validatePatientPresentation(draft, ["birthday"], false)).toEqual({});
  });

  it("extracts approved field messages and ignores non-string details", () => {
    const error = new ApiError(400, "validation_error", "Invalid.", { full_name: ["Required.", 42], company: ["Ignored."] });
    expect(patientServerFieldErrors(error)).toEqual({ full_name: "Required." });
  });
});
