<script setup lang="ts">
import { useRouter } from 'vue-router'
import { useAuthStore } from './stores/auth'
import { ElMessageBox } from 'element-plus'

const router = useRouter()
const authStore = useAuthStore()

async function handleLogout() {
  await ElMessageBox.confirm('确定要退出登录吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning',
  })
  authStore.logout()
  router.push('/')
}
</script>

<template>
  <el-container class="app-container">
    <!-- 顶部导航 -->
    <el-header class="app-header">
      <div class="header-content">
        <div class="logo" @click="router.push('/')">
          <el-icon :size="28" color="#409eff"><FirstAidKit /></el-icon>
          <span class="logo-text">肺癌早筛评估系统</span>
        </div>

        <el-menu mode="horizontal" :router="true" :ellipsis="false" class="nav-menu">
          <el-menu-item index="/">首页</el-menu-item>
          <el-menu-item index="/assessment">风险评估</el-menu-item>
          <el-menu-item v-if="authStore.isLoggedIn" index="/history">评估历史</el-menu-item>
          <el-menu-item v-if="authStore.isAdmin" index="/admin">管理后台</el-menu-item>
        </el-menu>

        <div class="header-actions">
          <template v-if="authStore.isLoggedIn">
            <el-dropdown>
              <span class="user-info">
                <el-icon><User /></el-icon>
                {{ authStore.user?.name || authStore.user?.username }}
                <el-icon><ArrowDown /></el-icon>
              </span>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item @click="router.push('/history')">评估历史</el-dropdown-item>
                  <el-dropdown-item divided @click="handleLogout">退出登录</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </template>
          <template v-else>
            <el-button type="primary" @click="router.push('/login')">登录</el-button>
            <el-button @click="router.push('/register')">注册</el-button>
          </template>
        </div>
      </div>
    </el-header>

    <!-- 主内容 -->
    <el-main class="app-main">
      <router-view />
    </el-main>

    <!-- 底部 -->
    <el-footer class="app-footer">
      <p>居民肺癌早筛自助评估系统 &copy; 2026 | 本系统仅供参考，不构成医疗诊断建议</p>
    </el-footer>
  </el-container>
</template>

<style scoped lang="scss">
.app-container {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.app-header {
  background: #fff;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  padding: 0 20px;
  height: 64px !important;
  line-height: 64px;
  position: sticky;
  top: 0;
  z-index: 100;
}

.header-content {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 100%;
}

.logo {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  flex-shrink: 0;

  .logo-text {
    font-size: 18px;
    font-weight: 600;
    color: #303133;
  }
}

.nav-menu {
  flex: 1;
  margin-left: 40px;
  border-bottom: none !important;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-shrink: 0;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 4px;
  cursor: pointer;
  color: #606266;
  font-size: 14px;
}

.app-main {
  flex: 1;
  background: #f5f7fa;
  padding: 20px;
}

.app-footer {
  text-align: center;
  color: #909399;
  font-size: 13px;
  height: 50px !important;
  line-height: 50px;
  background: #fff;
  border-top: 1px solid #ebeef5;
}

@media (max-width: 768px) {
  .nav-menu {
    display: none;
  }

  .logo .logo-text {
    font-size: 16px;
  }
}
</style>
