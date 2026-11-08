import { formatDate } from "../../shared/format/date";
import { PATIENT_FIELDS, PATIENT_LABELS, patientFormValues, type PatientField } from "./formModel";
import { comparePatientFields, reconcilePatientDraft, type ConflictChoice, type ConflictChoices } from "./reconciliation";
import type { Patient, PatientCreateInput, VersionedPatientResource } from "./types";

export type PatientConflictState = {
  reason: "stale" | "contract" | "ambiguous";
  latest?: VersionedPatientResource;
  choices: ConflictChoices;
  loading: boolean;
  message?: string;
};

type Props = {
  base: Patient;
  draft: PatientCreateInput;
  state: PatientConflictState;
  onCompare: () => void;
  onChoice: (field: PatientField, choice: ConflictChoice) => void;
  onReconcile: () => void;
};

function fieldValue(field: PatientField, value: string): string {
  return field === "birthday" ? formatDate(value || null) : value || "Sin valor";
}

export function PatientConflict({ base, draft, state, onCompare, onChoice, onReconcile }: Props) {
  const latest = state.latest;
  const comparison = latest ? comparePatientFields(base, draft, latest.patient) : null;
  const latestValues = latest ? patientFormValues(latest.patient) : null;
  const baseValues = patientFormValues(base);
  const resolved = latest ? reconcilePatientDraft(base, draft, latest.patient, state.choices) !== null : false;
  const overlaps = comparison && PATIENT_FIELDS.some(field => comparison[field] === "OVERLAPPING_CONFLICT");

  return (
    <section className="patient-conflict" aria-labelledby="patient-conflict-title">
      <div role="alert">
        <h2 id="patient-conflict-title" tabIndex={-1}>{state.reason === "stale"
          ? "El paciente cambió mientras editaba" : "Compruebe la versión actual antes de guardar"}</h2>
        <p>{state.reason === "stale"
          ? "Su borrador está conservado. Compare ambas versiones para decidir cómo continuar."
          : "No se puede confirmar una revisión válida para otro intento. Su borrador está conservado."}</p>
      </div>
      {!latest && <button type="button" disabled={state.loading} onClick={onCompare}>
        {state.loading ? "Consultando versión actual…" : "Comparar con la versión actual"}
      </button>}
      {state.loading && <p role="status">Consultando la versión actual sin modificar el paciente…</p>}
      {state.message && <p className="field-error" role="alert">{state.message}</p>}
      {latestValues && comparison && <>
        <p>{overlaps ? "Elija una opción para cada campo con cambios diferentes."
          : "No hay cambios superpuestos. Puede conservar sus cambios y los del servidor."}</p>
        <div className="patient-comparisons">
          {PATIENT_FIELDS.map(field => (
            <fieldset key={field} className="patient-field-comparison">
              <legend>{PATIENT_LABELS[field]}</legend>
              <p className="patient-comparison-status">{{
                UNCHANGED: "Sin cambios", LOCAL_ONLY: "Solo cambió su borrador",
                SERVER_ONLY: "Solo cambió el servidor", SAME_RESULT: "Ambas versiones coinciden",
                OVERLAPPING_CONFLICT: "Necesita su decisión",
              }[comparison[field]]}</p>
              <dl className="patient-comparison-values">
                <div><dt>Versión inicial</dt><dd>{fieldValue(field, baseValues[field])}</dd></div>
                <div><dt>Versión actual del servidor</dt><dd>{fieldValue(field, latestValues[field])}</dd></div>
                <div><dt>Mi cambio</dt><dd>{fieldValue(field, draft[field])}</dd></div>
              </dl>
              {comparison[field] === "OVERLAPPING_CONFLICT" && <div className="patient-conflict-options">
                <label><input type="radio" name={`resolve-${field}`} value="server"
                  checked={state.choices[field] === "server"} onChange={() => onChoice(field, "server")} />
                  Usar la versión actual del servidor para {PATIENT_LABELS[field].toLowerCase()}
                </label>
                <label><input type="radio" name={`resolve-${field}`} value="local"
                  checked={state.choices[field] === "local"} onChange={() => onChoice(field, "local")} />
                  Conservar mi cambio de {PATIENT_LABELS[field].toLowerCase()}
                </label>
              </div>}
            </fieldset>
          ))}
        </div>
        <button type="button" disabled={!resolved} onClick={onReconcile}>
          Aplicar mis cambios sobre la versión actual
        </button>
        <p className="patient-form-help">Esta acción prepara el formulario. Si quedan cambios pendientes, pulse Guardar cambios.</p>
      </>}
    </section>
  );
}
