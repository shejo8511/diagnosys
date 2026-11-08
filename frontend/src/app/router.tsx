import { createBrowserRouter, type RouteObject } from "react-router";

import { CompanyGate } from "../features/company/CompanyGate";
import { ExamDetailPage } from "../features/exams/ExamDetailPage";
import { ExamListPage } from "../features/exams/ExamListPage";
import { PatientDetailPage } from "../features/patients/PatientDetailPage";
import { PatientListPage } from "../features/patients/PatientListPage";
import { PatientCreatePage } from "../features/patients/PatientCreatePage";
import { PatientUpdatePage } from "../features/patients/PatientUpdatePage";
import { SessionGate } from "../features/session/SessionGate";
import { LoginPage } from "../features/session/LoginPage";
import { APP_BASE_PATH } from "../shared/config/routes";
import { AppShell } from "./AppShell";
import { HomePage } from "./HomePage";
import { RouteErrorPage } from "./RouteErrorPage";

export const appRoutes: RouteObject[] = [
  {
    path: "/",
    element: (
      <SessionGate>
        <CompanyGate>
          <AppShell />
        </CompanyGate>
      </SessionGate>
    ),
    errorElement: <RouteErrorPage />,
    children: [
      { index: true, element: <HomePage /> },
      { path: "patients", element: <PatientListPage /> },
      { path: "patients/new", element: <PatientCreatePage /> },
      { path: "patients/:patientId", element: <PatientDetailPage /> },
      { path: "patients/:patientId/edit", element: <PatientUpdatePage /> },
      { path: "exams", element: <ExamListPage /> },
      { path: "exams/:examId", element: <ExamDetailPage /> },
    ],
  },
  { path: "/login", element: <LoginPage />, errorElement: <RouteErrorPage /> },
];

export const router = createBrowserRouter(appRoutes, { basename: APP_BASE_PATH });
