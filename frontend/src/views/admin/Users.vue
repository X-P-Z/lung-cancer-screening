<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { adminApi, type AdminUser } from '../../api/admin'
import { ElMessage, ElMessageBox } from 'element-plus'

const router = useRouter()
const users = ref<AdminUser[]>([])
const total = ref(0)
const page = ref(1)
const size = ref(20)
const loading = ref(true)

async function loadUsers() {
  loading.value = true
  try {
    const { data } = await adminApi.getUsers(page.value, size.value)
    users.value = data.items
    total.value = data.total
  } finally {
    loading.value = false
  }
}

async function handleDelete(user: AdminUser) {
  await ElMessageBox.confirm(`确定要删除用户 "${user.username}" 吗？相关评估记录也将被删除。`, '警告', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning',
  })

  try {
    await adminApi.deleteUser(user.id)
    ElMessage.success('删除成功')
    loadUsers()
  } catch {
    ElMessage.error('删除失败')
  }
}

onMounted(loadUsers)
</script>

<template>
  <div class="admin-page">
    <div class="page-header">
      <h2>用户管理</h2>
      <el-button-group>
        <el-button @click="router.push('/admin')">数据概览</el-button>
        <el-button @click="router.push('/admin/users')">用户管理</el-button>
        <el-button @click="router.push('/admin/records')">评估记录</el-button>
      </el-button-group>
    </div>

    <div class="card">
      <el-table :data="users" v-loading="loading" stripe>
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="username" label="用户名" width="150" />
        <el-table-column prop="name" label="姓名" width="120">
          <template #default="{ row }">{{ row.name || '-' }}</template>
        </el-table-column>
        <el-table-column prop="phone" label="手机号" width="150">
          <template #default="{ row }">{{ row.phone || '-' }}</template>
        </el-table-column>
        <el-table-column prop="role" label="角色" width="100">
          <template #default="{ row }">
            <el-tag :type="row.role === 'admin' ? 'danger' : 'info'">
              {{ row.role === 'admin' ? '管理员' : '普通用户' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="注册时间">
          <template #default="{ row }">{{ new Date(row.created_at).toLocaleString() }}</template>
        </el-table-column>
        <el-table-column label="操作" width="100" fixed="right">
          <template #default="{ row }">
            <el-button type="danger" link @click="handleDelete(row)" :disabled="row.role === 'admin'">
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <div class="pagination">
        <el-pagination
          v-model:current-page="page"
          :page-size="size"
          :total="total"
          layout="total, prev, pager, next"
          @current-change="loadUsers"
        />
      </div>
    </div>
  </div>
</template>

<style scoped lang="scss">
.admin-page {
  max-width: 1100px;
  margin: 0 auto;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;

  h2 {
    font-size: 22px;
    color: #303133;
  }
}

.pagination {
  display: flex;
  justify-content: center;
  margin-top: 20px;
}
</style>
