import api from './index'

export interface AssessmentData {
  age: number
  smoking_status: 'never' | 'quit' | 'current'
  pack_years: number
  secondhand_smoke: boolean
  family_history: boolean
  lung_disease: boolean
  occupational_exposure: boolean
}

export interface FactorScore {
  name: string
  label: string
  value: string
  score: number
  max_score: number
}

export interface AssessmentResult {
  id: number
  age: number
  smoking_status: string
  pack_years: number
  secondhand_smoke: boolean
  family_history: boolean
  lung_disease: boolean
  occupational_exposure: boolean
  total_score: number
  risk_level: string
  risk_label: string
  risk_color: string
  risk_advice: string
  factor_scores: FactorScore[]
  created_at: string
}

export interface HistoryItem {
  id: number
  total_score: number
  risk_level: string
  risk_label: string
  risk_color: string
  created_at: string
}

export const assessmentApi = {
  submit: (data: AssessmentData) => api.post<AssessmentResult>('/api/assessment/submit', data),
  getHistory: () => api.get<HistoryItem[]>('/api/assessment/history'),
  getDetail: (id: number) => api.get<AssessmentResult>(`/api/assessment/${id}`),
}
