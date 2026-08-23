// src/api/request.ts

import axios from 'axios'

// 1. 创建 axios 实例
const request = axios.create({
  baseURL: 'http://localhost:8080/api',   // 后端 API 基础地址
  timeout: 10000,                          // 请求超时时间（10秒）
  headers: {
    'Content-Type': 'application/json'
  }
})

// 2. 请求拦截器：发请求前做的事
request.interceptors.request.use(
  (config) => {
    // 从 localStorage 拿 token
    const token = localStorage.getItem('token')

    // 如果有 token，加到请求头里
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }

    return config   // 必须返回 config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 3. 响应拦截器：收到响应后做的事
request.interceptors.response.use(
  (response) => {
    // 直接返回数据部分
    return response.data
  },
  (error) => {
    // 统一处理错误
    if (error.response?.status === 401) {
      // token 过期，跳转到登录页
      localStorage.removeItem('token')
      window.location.href = '/login'
    }

    return Promise.reject(error)
  }
)

export default request
