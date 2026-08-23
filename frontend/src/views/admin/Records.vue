<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { adminApi, type AdminAssessment } from '../../api/admin'

const router = useRouter()
const records = ref<AdminAssessment[]>([])
const total = ref(0)
const page = ref(1)
const size = ref(20)
const riskFilter = ref<string>('')
const loading = ref(true)

async function loadRecords() {
  loading.value = true
  try {
    const { data } = await adminApi.getAssessments(page.value, size.value, riskFilter.value || undefined)
    records.value = data.items
    total.value = data.total
  } finally {
    loading.value = false
  }
}

function handleFilter() {
  page.value = 1
  loadRecords()
}

function getSmokingLabel(status: string) {
  return { never: '从不吸烟', quit: '已戒烟', current: '当前吸烟' }[status] || status
}

onMounted(loadRecords)
</script>

<template>
  <div class="admin-page">
    <div class="page-header">
      <h2>评估记录</h2>
      <el-button-group>
        <el-button @click="router.push('/admin')">数据概览</el-button>
        <el-button @click="router.push('/admin/users')">用户管理</el-button>
        <el-button @click="router.push('/admin/records')">评估记录</el-button>
      </el-button-group>
    </div>

    <div class="card">
      <!-- 筛选 -->
      <div class="filter-bar">
        <el-select v-model="riskFilter" placeholder="按风险等级筛选" clearable @change="handleFilter" style="width: 180px">
          <el-option label="全部" value="" />
          <el-option label="低风险" value="low" />
          <el-option label="中风险" value="medium" />
          <el-option label="高风险" value="high" />
        </el-select>
      </div>

      <el-table :data="records" v-loading="loading" stripe>
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="username" label="用户" width="120" />
        <el-table-column prop="age" label="年龄" width="80" />
        <el-table-column label="吸烟状态" width="120">
          <template #default="{ row }">{{ getSmokingLabel(row.smoking_status) }}</template>
        </el-table-column>
        <el-table-column label="评分" width="100">
          <template #default="{ row }">
            <span :style="{ color: row.risk_level === 'high' ? '#f5222d' : row.risk_level === 'medium' ? '#faad14' : '#52c41a', fontWeight: 'bold' }">
              {{ row.total_score }} 分
            </span>
          </template>
        </el-table-column>
        <el-table-column label="风险等级" width="120">
          <template #default="{ row }">
            <el-tag
              :type="row.risk_level === 'high' ? 'danger' : row.risk_level === 'medium' ? 'warning' : 'success'"
            >
              {{ ({ low: '低风险', medium: '中风险', high: '高风险' } as Record<string, string>)[row.risk_level] }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="评估时间">
          <template #default="{ row }">{{ new Date(row.created_at).toLocaleString() }}</template>
        </el-table-column>
      </el-table>

      <div class="pagination">
        <el-pagination
          v-model:current-page="page"
          :page-size="size"
          :total="total"
          layout="total, prev, pager, next"
          @current-change="loadRecords"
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

.filter-bar {
  margin-bottom: 16px;
}

.pagination {
  display: flex;
  justify-content: center;
  margin-top: 20px;
}
</style>
