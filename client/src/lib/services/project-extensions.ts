import { apiGet, apiRequest } from './api-client';

export interface ProbableCause {
  rank: number;
  cause: string;
  confidence: number;
}

export interface RootCauseAnalysis {
  probableCauses: ProbableCause[];
  confidenceScore: number;
  evidenceUsed: string[];
  recommendedActions: string[];
  reasoningSummary: string;
}

export interface SimilarIncident {
  id: string;
  title: string;
  service: string;
  severity: string;
  status: string;
  similarityPercent: number;
  previousResolution: string;
  historicalRootCause: string;
  analyzedAt: string | null;
}

export interface LogAnalysisResult {
  filename: string;
  totalLines: number;
  detectedErrors: string[];
  warnings: string[];
  criticalPatterns: string[];
  anomalies: string[];
  samples: string[];
  summary: {
    errorCount: number;
    warningCount: number;
    criticalCount: number;
    anomalyCount: number;
  };
}

export async function getRootCauseAnalysis(incidentId: string): Promise<RootCauseAnalysis> {
  return apiGet<RootCauseAnalysis>(`/api/incidents/${incidentId}/root-cause-analysis`);
}

export async function getSimilarIncidents(incidentId: string): Promise<SimilarIncident[]> {
  const data = await apiGet<{ similarIncidents: SimilarIncident[] }>(
    `/api/incidents/${incidentId}/similar`,
  );
  return data.similarIncidents;
}

export async function analyzeLogFile(file: File): Promise<LogAnalysisResult> {
  const formData = new FormData();
  formData.append('file', file);
  return apiRequest<LogAnalysisResult>('/api/log-analysis/analyze', {
    method: 'POST',
    body: formData,
    headers: {},
  });
}

export async function seedDemoIncidents(): Promise<{ inserted: number; total: number }> {
  return apiRequest<{ inserted: number; total: number }>('/api/demo/seed', {
    method: 'POST',
    body: JSON.stringify({}),
  });
}
