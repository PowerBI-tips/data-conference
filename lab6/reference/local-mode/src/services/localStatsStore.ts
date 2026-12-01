const KEY = 'ibcs-trainer:runs';
export type LocalRun = Record<string, unknown> & { score: number; savedAt: string };

export function listLocalRuns(): LocalRun[] {
  try { return JSON.parse(localStorage.getItem(KEY) ?? '[]') as LocalRun[]; } catch { return []; }
}

export function saveLocalRun(run: Record<string, unknown> & { score: number }): void {
  const runs = listLocalRuns();
  runs.push({ ...run, savedAt: new Date().toISOString() });
  localStorage.setItem(KEY, JSON.stringify(runs.slice(-100)));
}
