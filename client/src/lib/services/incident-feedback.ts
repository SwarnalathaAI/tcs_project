// ============================================================================
// Swarnalatha Learn Service
// - Incident feedback (thumbs up/down)
// - Swarnalatha Learn settings (enable/disable)
// ============================================================================

import { apiGet, apiPost, apiPut } from './api-client';

// ============================================================================
// Types
// ============================================================================

export type FeedbackType = 'helpful' | 'not_helpful';

export interface IncidentFeedback {
  id: string;
  feedbackType: FeedbackType;
  comment?: string;
  createdAt: string;
}

export interface SubmitFeedbackResponse {
  success: boolean;
  feedbackId: string;
  feedbackType: FeedbackType;
  storedForLearning: boolean;
  createdAt: string;
}

export interface SwarnalathaLearnSetting {
  enabled: boolean;
}

interface GetFeedbackResponse {
  feedback: IncidentFeedback | null;
}

interface SetSwarnalathaLearnResponse {
  success: boolean;
  enabled: boolean;
}

// ============================================================================
// Incident Feedback
// ============================================================================

/**
 * Submit feedback for an incident (thumbs up/down).
 */
export async function submitFeedback(
  incidentId: string,
  feedbackType: FeedbackType,
  comment?: string
): Promise<SubmitFeedbackResponse> {
  return apiPost<SubmitFeedbackResponse>(
    `/api/incidents/${incidentId}/feedback`,
    { feedback_type: feedbackType, comment: comment || undefined }
  );
}

/**
 * Get existing feedback for an incident.
 */
export async function getFeedback(incidentId: string): Promise<IncidentFeedback | null> {
  const data = await apiGet<GetFeedbackResponse>(`/api/incidents/${incidentId}/feedback`);
  return data.feedback;
}

// ============================================================================
// Swarnalatha Learn Settings
// ============================================================================

/**
 * Get the Swarnalatha Learn setting for the current user.
 * Defaults to true if not set.
 */
export async function getSwarnalathaLearnSetting(): Promise<SwarnalathaLearnSetting> {
  return apiGet<SwarnalathaLearnSetting>('/api/user/preferences/Swarnalatha-learn');
}

/**
 * Set the Swarnalatha Learn setting for the current user.
 */
export async function setSwarnalathaLearnSetting(
  enabled: boolean
): Promise<SetSwarnalathaLearnResponse> {
  return apiPut<SetSwarnalathaLearnResponse>('/api/user/preferences/Swarnalatha-learn', { enabled });
}

// ============================================================================
// Service Objects (for convenience imports)
// ============================================================================

export const incidentFeedbackService = {
  submitFeedback,
  getFeedback,
};

export const userPreferencesService = {
  getSwarnalathaLearnSetting,
  setSwarnalathaLearnSetting,
};
