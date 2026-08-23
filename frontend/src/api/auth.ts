import api from './index'

export interface LoginData {
  username: string
  password: string
}

export interface RegisterData {
  username: string
  password: string
  name?: string
  phone?: string
}

export interface UserInfo {
  id: number
  username: string
  name: string | null
  phone: string | null
  role: string
  created_at: string
}

export interface TokenResponse {
  access_token: string
  token_type: string
  user: UserInfo
}

export const authApi = {
  register: (data: RegisterData) => api.post<TokenResponse>('/api/auth/register', data),
  login: (data: LoginData) => api.post<TokenResponse>('/api/auth/login', data),
  getMe: () => api.get<UserInfo>('/api/auth/me'),
}
