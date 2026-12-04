/** Vault set-up checklist (gamification), worked out from real data only. */
export interface SetupFacts {
  hrAccounts: number;
  employees: number;
  documents: number;
  chainOk: boolean;
  checkpoints: number;
  tourDone: boolean;
}

export interface SetupStep {
  id: string;
  label: string;
  href: string;
  done: boolean;
}

export function setupSteps(f: SetupFacts): SetupStep[] {
  return [
    { id: "hr", label: "Add an HR account", href: "#/people", done: f.hrAccounts > 0 },
    { id: "employees", label: "Add employees", href: "#/people", done: f.employees > 0 },
    { id: "upload", label: "Upload the first document", href: "#/upload", done: f.documents > 0 },
    { id: "chain", label: "Verify the audit chain", href: "#/audit", done: f.chainOk },
    { id: "seal", label: "Seal a signed checkpoint", href: "#/audit", done: f.checkpoints > 0 },
    { id: "guide", label: "Take the guided tour", href: "#/documents", done: f.tourDone },
  ];
}
