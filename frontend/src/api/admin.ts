import api from './index'

export interface AdminStats {
  total_users: number
  total_assessments: number
  risk_distribution: Record<string, number>
  daily_assessments: { date: string; count: number }[]
}

export interface AdminUser {
  id: number
  username: string
  name: string | null
  phone: string | null
  role: string
  created_at: string
}

export interface AdminAssessment {
  id: number
  user_id: number
  username: string
  age: number
  smoking_status: string
  total_score: number
  risk_level: string
  created_at: string
}

export interface PaginatedResponse<T> {
  total: number
  page: number
  size: number
  items: T[]
}

export const adminApi = {
  getStats: () => api.get<AdminStats>('/api/admin/stats'),
  getUsers: (page = 1, size = 20) =>
    api.get<PaginatedResponse<AdminUser>>('/api/admin/users', { params: { page, size } }),
  getAssessments: (page = 1, size = 20, riskLevel?: string) =>
    api.get<PaginatedResponse<AdminAssessment>>('/api/admin/assessments', {
      params: { page, size, risk_level: riskLevel },
    }),
  deleteUser: (userId: number) => api.delete(`/api/admin/users/${userId}`),
}
