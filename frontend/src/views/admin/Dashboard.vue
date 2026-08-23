<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { adminApi, type AdminStats } from '../../api/admin'
import * as echarts from 'echarts'

const router = useRouter()
const stats = ref<AdminStats | null>(null)
const loading = ref(true)
const pieChartRef = ref<HTMLElement>()
const barChartRef = ref<HTMLElement>()

onMounted(async () => {
  try {
    const { data } = await adminApi.getStats()
    stats.value = data
    renderCharts()
  } finally {
    loading.value = false
  }
})

function renderCharts() {
  if (!stats.value) return

  // 风险分布饼图
  if (pieChartRef.value) {
    const pie = echarts.init(pieChartRef.value)
    pie.setOption({
      tooltip: { trigger: 'item' },
      legend: { bottom: 0 },
      series: [
        {
          type: 'pie',
          radius: ['40%', '70%'],
          label: { formatter: '{b}: {c}人 ({d}%)' },
          data: [
            { value: stats.value.risk_distribution.low || 0, name: '低风险', itemStyle: { color: '#52c41a' } },
            { value: stats.value.risk_distribution.medium || 0, name: '中风险', itemStyle: { color: '#faad14' } },
            { value: stats.value.risk_distribution.high || 0, name: '高风险', itemStyle: { color: '#f5222d' } },
          ],
        },
      ],
    })
    window.addEventListener('resize', () => pie.resize())
  }

  // 每日评估柱状图
  if (barChartRef.value && stats.value.daily_assessments.length > 0) {
    const bar = echarts.init(barChartRef.value)
    bar.setOption({
      tooltip: { trigger: 'axis' },
      xAxis: {
        type: 'category',
        data: stats.value.daily_assessments.map((d) => d.date),
      },
      yAxis: { type: 'value', name: '评估数' },
      series: [
        {
          type: 'bar',
          data: stats.value.daily_assessments.map((d) => d.count),
          itemStyle: { color: '#409eff' },
        },
      ],
    })
    window.addEventListener('resize', () => bar.resize())
  }
}
</script>

<template>
  <div class="admin-page">
    <div class="page-header">
      <h2>管理后台</h2>
      <el-button-group>
        <el-button @click="router.push('/admin')">数据概览</el-button>
        <el-button @click="router.push('/admin/users')">用户管理</el-button>
        <el-button @click="router.push('/admin/records')">评估记录</el-button>
      </el-button-group>
    </div>

    <div v-loading="loading">
      <!-- 统计卡片 -->
      <el-row :gutter="20" class="stat-cards">
        <el-col :xs="12" :sm="8">
          <div class="stat-card" style="border-left-color: #409eff">
            <div class="stat-number">{{ stats?.total_users || 0 }}</div>
            <div class="stat-label">总用户数</div>
          </div>
        </el-col>
        <el-col :xs="12" :sm="8">
          <div class="stat-card" style="border-left-color: #67c23a">
            <div class="stat-number">{{ stats?.total_assessments || 0 }}</div>
            <div class="stat-label">总评估数</div>
          </div>
        </el-col>
        <el-col :xs="12" :sm="8">
          <div class="stat-card" style="border-left-color: #f5222d">
            <div class="stat-number">{{ stats?.risk_distribution?.high || 0 }}</div>
            <div class="stat-label">高风险人数</div>
          </div>
        </el-col>
      </el-row>

      <!-- 图表 -->
      <el-row :gutter="20">
        <el-col :xs="24" :md="12">
          <div class="card">
            <h3>风险等级分布</h3>
            <div ref="pieChartRef" class="chart-container"></div>
          </div>
        </el-col>
        <el-col :xs="24" :md="12">
          <div class="card">
            <h3>近7天评估趋势</h3>
            <div ref="barChartRef" class="chart-container"></div>
          </div>
        </el-col>
      </el-row>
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

.stat-cards {
  margin-bottom: 24px;
}

.stat-card {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
  border-left: 4px solid;
  margin-bottom: 16px;

  .stat-number {
    font-size: 36px;
    font-weight: bold;
    color: #303133;
  }

  .stat-label {
    font-size: 14px;
    color: #909399;
    margin-top: 4px;
  }
}

.chart-container {
  height: 350px;
  width: 100%;
}
</style>
