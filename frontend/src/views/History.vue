<script setup lang="ts">
import { ref, onMounted, watch, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import { assessmentApi, type HistoryItem } from '../api/assessment'
import * as echarts from 'echarts'

const router = useRouter()
const history = ref<HistoryItem[]>([])
const loading = ref(true)
const trendChartRef = ref<HTMLElement>()
let chartInstance: ReturnType<typeof echarts.init> | null = null

onMounted(async () => {
  try {
    const { data } = await assessmentApi.getHistory()
    history.value = data
  } finally {
    loading.value = false
  }
})

// 监听 history 变化，>1 条时画趋势图
watch(history, async (val) => {
  if (val.length > 1) {
    await nextTick()
    renderTrendChart()
  }
})

function renderTrendChart() {
  if (!trendChartRef.value) return
  // 如果已有实例，先销毁再重建（防止重复 init）
  if (chartInstance) chartInstance.dispose()

  chartInstance = echarts.init(trendChartRef.value)
  const sorted = [...history.value].reverse()
  chartInstance.setOption({
    tooltip: { trigger: 'axis' },
    xAxis: {
      type: 'category',
      data: sorted.map((r: HistoryItem) => new Date(r.created_at).toLocaleDateString()),
    },
    yAxis: {
      type: 'value',
      name: '评分',
      max: 26,
    },
    series: [
      {
        type: 'line',
        data: sorted.map((r: HistoryItem) => r.total_score),
        smooth: true,
        areaStyle: { color: '#409eff30' },
        lineStyle: { color: '#409eff' },
        itemStyle: { color: '#409eff' },
      },
    ],
  })
  window.addEventListener('resize', () => chartInstance?.resize())
}

function formatDate(dateStr: string) {
  return new Date(dateStr).toLocaleString()
}

function viewDetail(id: number) {
  router.push(`/result/${id}`)
}
</script>

<template>
  <div class="history-page">
    <div class="card">
      <div class="page-header">
        <h2>评估历史</h2>
        <el-button type="primary" @click="router.push('/assessment')">新建评估</el-button>
      </div>

      <el-table :data="history" v-loading="loading" stripe style="width: 100%">
        <el-table-column label="序号" width="80" type="index" />
        <el-table-column label="风险等级" width="150">
          <template #default="{ row }">
            <el-tag :color="row.risk_color" effect="dark" style="border: none">
              {{ row.risk_label }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="综合评分" width="120">
          <template #default="{ row }">
            <span :style="{ color: row.risk_color, fontWeight: 'bold' }">
              {{ row.total_score }} 分
            </span>
          </template>
        </el-table-column>
        <el-table-column label="评估时间">
          <template #default="{ row }">
            {{ formatDate(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="120">
          <template #default="{ row }">
            <el-button type="primary" link @click="viewDetail(row.id)">查看详情</el-button>
          </template>
        </el-table-column>
      </el-table>

      <!-- 空状态 -->
      <el-empty v-if="!loading && history.length === 0" description="暂无评估记录">
        <el-button type="primary" @click="router.push('/assessment')">开始评估</el-button>
      </el-empty>
    </div>

    <!-- 历史趋势图 -->
    <div v-if="history.length > 1" class="card">
      <h3>风险评分趋势</h3>
      <div ref="trendChartRef" class="chart-container"></div>
    </div>
  </div>
</template>


<style scoped lang="scss">
.history-page {
  max-width: 900px;
  margin: 0 auto;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;

  h2 {
    font-size: 20px;
    color: #303133;
  }
}

.chart-container {
  height: 300px;
  width: 100%;
}
</style>
