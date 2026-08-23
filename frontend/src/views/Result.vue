<script setup lang="ts">
import { ref, onMounted, nextTick } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { assessmentApi, type AssessmentResult } from '../api/assessment'
import * as echarts from 'echarts'

const route = useRoute()
const router = useRouter()
const result = ref<AssessmentResult | null>(null)
const loading = ref(true)
const radarChartRef = ref<HTMLElement>()

onMounted(async () => {
  try {
    const id = Number(route.params.id)
    const { data } = await assessmentApi.getDetail(id)
    result.value = data
    await nextTick()
    renderRadarChart()
  } catch {
    // 如果获取失败，尝试从评估结果缓存获取
  } finally {
    loading.value = false
  }
})

function renderRadarChart() {
  if (!radarChartRef.value || !result.value) return

  const chart = echarts.init(radarChartRef.value)
  const factors = result.value.factor_scores

  chart.setOption({
    tooltip: {},
    radar: {
      indicator: factors.map((f) => ({
        name: f.label,
        max: f.max_score,
      })),
      shape: 'polygon',
      splitNumber: 4,
    },
    series: [
      {
        type: 'radar',
        data: [
          {
            value: factors.map((f) => f.score),
            name: '风险因子得分',
            areaStyle: {
              color: result.value.risk_color + '30',
            },
            lineStyle: {
              color: result.value.risk_color,
            },
            itemStyle: {
              color: result.value.risk_color,
            },
          },
        ],
      },
    ],
  })

  // 响应式
  window.addEventListener('resize', () => chart.resize())
}

function getSmokingLabel(status: string) {
  return { never: '从不吸烟', quit: '已戒烟', current: '当前吸烟' }[status] || status
}

function printReport() {
  window.print()
}
</script>

<template>
  <div class="result-page" v-loading="loading">
    <template v-if="result">
      <!-- 风险等级卡片 -->
      <div class="risk-card card" :class="`risk-bg-${result.risk_level}`">
        <div class="risk-header">
          <div class="risk-icon">
            <el-icon :size="64" :color="result.risk_color">
              <WarningFilled v-if="result.risk_level === 'high'" />
              <InfoFilled v-else-if="result.risk_level === 'medium'" />
              <CircleCheckFilled v-else />
            </el-icon>
          </div>
          <div class="risk-info">
            <h2 :style="{ color: result.risk_color }">{{ result.risk_label }}</h2>
            <p class="risk-score">综合评分：<strong>{{ result.total_score }}</strong> / 26 分</p>
          </div>
        </div>
        <div class="risk-advice">
          <h4>筛查建议</h4>
          <p>{{ result.risk_advice }}</p>
        </div>
      </div>

      <!-- 雷达图 -->
      <div class="card">
        <h3>风险因子雷达图</h3>
        <div ref="radarChartRef" class="chart-container"></div>
      </div>

      <!-- 评估信息 -->
      <div class="card info-card">
        <h3>评估信息</h3>
        <el-descriptions :column="2" border>
          <el-descriptions-item label="年龄">{{ result.age }} 岁</el-descriptions-item>
          <el-descriptions-item label="吸烟状态">{{ getSmokingLabel(result.smoking_status) }}</el-descriptions-item>
          <el-descriptions-item label="吸烟包年数">{{ result.pack_years }} 包年</el-descriptions-item>
          <el-descriptions-item label="二手烟暴露">{{ result.secondhand_smoke ? '是' : '否' }}</el-descriptions-item>
          <el-descriptions-item label="肺癌家族史">{{ result.family_history ? '是' : '否' }}</el-descriptions-item>
          <el-descriptions-item label="慢性肺病史">{{ result.lung_disease ? '是' : '否' }}</el-descriptions-item>
          <el-descriptions-item label="职业暴露">{{ result.occupational_exposure ? '是' : '否' }}</el-descriptions-item>
          <el-descriptions-item label="评估时间">{{ new Date(result.created_at).toLocaleString() }}</el-descriptions-item>
        </el-descriptions>
      </div>

      <!-- 操作按钮 -->
      <div class="action-buttons">
        <el-button type="primary" @click="router.push('/assessment')">再次评估</el-button>
        <el-button @click="router.push('/history')">查看历史</el-button>
        <el-button @click="printReport">打印报告</el-button>
      </div>
    </template>
  </div>
</template>

<style scoped lang="scss">
.result-page {
  max-width: 900px;
  margin: 0 auto;
}

.risk-card {
  text-align: center;
  padding: 40px;
  border: 2px solid;
  margin-bottom: 24px;

  .risk-header {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 20px;
    margin-bottom: 24px;
  }

  h2 {
    font-size: 32px;
    margin-bottom: 8px;
  }

  .risk-score {
    font-size: 18px;
    color: #606266;

    strong {
      font-size: 28px;
    }
  }
}

.risk-advice {
  text-align: left;
  padding: 20px;
  background: rgba(255, 255, 255, 0.8);
  border-radius: 8px;

  h4 {
    margin-bottom: 8px;
    color: #303133;
  }

  p {
    color: #606266;
    line-height: 1.8;
  }
}

.chart-container {
  height: 350px;
  width: 100%;
}

.info-card {
  margin-top: 20px;
}

.action-buttons {
  display: flex;
  justify-content: center;
  gap: 12px;
  margin-top: 24px;
  padding: 20px 0;
}

@media print {
  .action-buttons {
    display: none;
  }
}
</style>
