import { PATIENT_FIELDS, PATIENT_LABELS, type PatientField, type PatientFieldErrors } from "./formModel";
import type { PatientCreateInput } from "./types";

type Props = {
  values: PatientCreateInput;
  errors: PatientFieldErrors;
  disabled: boolean;
  onChange: (field: PatientField, value: string) => void;
  birthdayMax?: string;
  birthdayRequired?: boolean;
};

export function PatientFields({ values, errors, disabled, onChange, birthdayMax, birthdayRequired = true }: Props) {
  return PATIENT_FIELDS.map(field => {
    const id = `patient-${field.replace("_", "-")}`;
    const error = errors[field];
    const required = field !== "birthday" || birthdayRequired;
    const hint = field === "birthday" && !birthdayRequired ? "patient-birthday-help" : undefined;
    return (
      <div className="form-field" key={field}>
        <div className="patient-field-label">
          <label htmlFor={id}>{PATIENT_LABELS[field]}</label>
          {required && <span className="patient-required" aria-hidden="true">Obligatorio</span>}
        </div>
        <input id={id} name={field} type={field === "birthday" ? "date" : "text"}
          maxLength={field === "identification" ? 10 : field === "full_name" ? 1000 : undefined}
          max={field === "birthday" ? birthdayMax : undefined}
          required={required}
          autoComplete="off" disabled={disabled} value={values[field]}
          aria-invalid={error ? "true" : undefined}
          aria-describedby={[error ? `${id}-error` : undefined, hint].filter(Boolean).join(" ") || undefined}
          onChange={event => onChange(field, event.currentTarget.value)} />
        {hint && <small id={hint}>No registrada. Puede conservarla sin cambios o ingresar una fecha.</small>}
        {error && <p className="field-error" id={`${id}-error`}>{error}</p>}
      </div>
    );
  });
}
