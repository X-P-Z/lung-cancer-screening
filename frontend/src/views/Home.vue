<script setup lang="ts">
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()

function startAssessment() {
  if (authStore.isLoggedIn) {
    router.push('/assessment')
  } else {
    router.push('/login')
  }
}
</script>

<template>
  <div class="home-page">
    <!-- Hero 区域 -->
    <section class="hero">
      <div class="hero-content">
        <h1>居民肺癌早筛自助评估</h1>
        <p class="hero-subtitle">
          基于多维度风险因子，科学评估您的肺癌风险等级<br />
          早发现、早诊断、早治疗
        </p>
        <el-button type="primary" size="large" @click="startAssessment">
          <el-icon><Edit /></el-icon>
          开始评估
        </el-button>
      </div>
    </section>

    <!-- 特性介绍 -->
    <section class="features">
      <el-row :gutter="24">
        <el-col :xs="24" :sm="8">
          <div class="feature-card">
            <el-icon :size="48" color="#409eff"><DataAnalysis /></el-icon>
            <h3>科学评估</h3>
            <p>基于中国肺癌筛查指南，综合年龄、吸烟史、家族史等7大风险因子进行科学评估</p>
          </div>
        </el-col>
        <el-col :xs="24" :sm="8">
          <div class="feature-card">
            <el-icon :size="48" color="#67c23a"><Lock /></el-icon>
            <h3>隐私保护</h3>
            <p>所有评估数据仅用于风险计算，严格保护用户隐私，绝不泄露个人信息</p>
          </div>
        </el-col>
        <el-col :xs="24" :sm="8">
          <div class="feature-card">
            <el-icon :size="48" color="#e6a23c"><Document /></el-icon>
            <h3>专业建议</h3>
            <p>根据评估结果提供个性化的筛查建议，帮助您制定合理的健康管理计划</p>
          </div>
        </el-col>
      </el-row>
    </section>

    <!-- 评估流程 -->
    <section class="process">
      <h2 class="section-title">评估流程</h2>
      <el-steps :active="3" align-center finish-status="success">
        <el-step title="填写信息" description="填写基本个人信息和健康状况" />
        <el-step title="自动评估" description="系统根据规则引擎自动计算风险" />
        <el-step title="查看结果" description="获取风险等级和筛查建议" />
      </el-steps>
    </section>

    <!-- 风险因子说明 -->
    <section class="factors">
      <h2 class="section-title">评估维度</h2>
      <el-row :gutter="16">
        <el-col :xs="12" :sm="8" :md="6" v-for="factor in factors" :key="factor.name">
          <div class="factor-item">
            <el-icon :size="24" :color="factor.color"><component :is="factor.icon" /></el-icon>
            <span>{{ factor.name }}</span>
          </div>
        </el-col>
      </el-row>
    </section>

    <!-- 免责声明 -->
    <section class="disclaimer card">
      <el-alert title="免责声明" type="warning" :closable="false" show-icon>
        <template #default>
          本系统仅供健康风险自评参考，评估结果不构成医学诊断或医疗建议。
          如有健康疑虑，请及时前往正规医疗机构就诊。筛查建议参考《中国肺癌筛查与早诊早治指南》。
        </template>
      </el-alert>
    </section>
  </div>
</template>

<script lang="ts">
export default {
  data() {
    return {
      factors: [
        { name: '年龄', icon: 'User', color: '#409eff' },
        { name: '吸烟状态', icon: 'Cigarette', color: '#f56c6c' },
        { name: '吸烟包年数', icon: 'Timer', color: '#e6a23c' },
        { name: '二手烟暴露', icon: 'Cloudy', color: '#909399' },
        { name: '肺癌家族史', icon: 'Connection', color: '#67c23a' },
        { name: '慢性肺病史', icon: 'FirstAidKit', color: '#b37feb' },
        { name: '职业暴露', icon: 'Suitcase', color: '#36cfc9' },
      ],
    }
  },
}
</script>

<style scoped lang="scss">
.home-page {
  max-width: 1000px;
  margin: 0 auto;
}

.hero {
  text-align: center;
  padding: 60px 20px;
  background: linear-gradient(135deg, #e8f4fd 0%, #f0f9ff 100%);
  border-radius: 16px;
  margin-bottom: 40px;

  h1 {
    font-size: 36px;
    color: #1a1a1a;
    margin-bottom: 16px;
  }

  .hero-subtitle {
    font-size: 16px;
    color: #606266;
    line-height: 1.8;
    margin-bottom: 32px;
  }
}

.features {
  margin-bottom: 40px;
}

.feature-card {
  text-align: center;
  padding: 32px 20px;
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
  margin-bottom: 16px;
  transition: transform 0.3s;

  &:hover {
    transform: translateY(-4px);
  }

  h3 {
    margin: 16px 0 8px;
    font-size: 18px;
    color: #303133;
  }

  p {
    font-size: 14px;
    color: #909399;
    line-height: 1.6;
  }
}

.section-title {
  text-align: center;
  font-size: 24px;
  color: #303133;
  margin-bottom: 24px;
}

.process {
  margin-bottom: 40px;
  padding: 32px;
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
}

.factors {
  margin-bottom: 40px;
}

.factor-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 16px;
  background: #fff;
  border-radius: 8px;
  margin-bottom: 12px;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.04);

  span {
    font-size: 14px;
    color: #606266;
  }
}

.disclaimer {
  margin-bottom: 40px;
}

@media (max-width: 768px) {
  .hero {
    padding: 40px 16px;

    h1 {
      font-size: 24px;
    }
  }
}
</style>
