<script setup lang="ts">
import { ref, reactive, computed } from 'vue'
import { useRouter } from 'vue-router'
import { assessmentApi, type AssessmentData } from '../api/assessment'
import { ElMessage } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'

const router = useRouter()
const formRef = ref<FormInstance>()
const loading = ref(false)
const step = ref(0)

const form = reactive<AssessmentData>({
  age: 50,
  smoking_status: 'never',
  pack_years: 0,
  secondhand_smoke: false,
  family_history: false,
  lung_disease: false,
  occupational_exposure: false,
})

// 是否显示包年数
const showPackYears = computed(() => form.smoking_status !== 'never')

const rules: FormRules = {
  age: [
    { required: true, message: '请输入年龄', trigger: 'blur' },
    { type: 'number', min: 1, max: 120, message: '年龄范围1-120', trigger: 'blur' },
  ],
  smoking_status: [{ required: true, message: '请选择吸烟状态', trigger: 'change' }],
}

// 步骤标题
const steps = ['基本信息', '吸烟与暴露', '疾病与暴露', '确认提交']

function nextStep() {
  if (step.value < 3) step.value++
}

function prevStep() {
  if (step.value > 0) step.value--
}

async function handleSubmit() {
  loading.value = true
  try {
    const { data } = await assessmentApi.submit(form)
    ElMessage.success('评估完成')
    router.push(`/result/${data.id}`)
  } catch (err: any) {
    ElMessage.error(err.response?.data?.detail || '评估失败，请重试')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="assessment-page">
    <div class="assessment-card card">
      <h2>肺癌风险评估问卷</h2>
      <p class="subtitle">请如实填写以下信息，我们将为您进行风险评估</p>

      <!-- 步骤条 -->
      <el-steps :active="step" finish-status="success" align-center class="steps-bar">
        <el-step v-for="title in steps" :key="title" :title="title" />
      </el-steps>

      <el-form ref="formRef" :model="form" :rules="rules" label-position="top" class="assessment-form">
        <!-- 第一步：基本信息 -->
        <div v-show="step === 0">
          <el-form-item label="您的年龄" prop="age">
            <el-slider v-model="form.age" :min="1" :max="120" :step="1" show-input />
          </el-form-item>
        </div>

        <!-- 第二步：吸烟与暴露 -->
        <div v-show="step === 1">
          <el-form-item label="您的吸烟状态" prop="smoking_status">
            <el-radio-group v-model="form.smoking_status">
              <el-radio value="never">从不吸烟</el-radio>
              <el-radio value="quit">已戒烟</el-radio>
              <el-radio value="current">当前吸烟</el-radio>
            </el-radio-group>
          </el-form-item>

          <el-form-item v-if="showPackYears" label="吸烟包年数（每天吸烟包数 × 吸烟年数）">
            <el-input-number v-model="form.pack_years" :min="0" :max="100" :step="0.5" :precision="1" />
            <span class="hint">例如：每天1包，吸了10年 = 10包年</span>
          </el-form-item>

          <el-form-item label="是否长期暴露于二手烟环境？">
            <el-switch v-model="form.secondhand_smoke" active-text="是" inactive-text="否" />
          </el-form-item>
        </div>

        <!-- 第三步：疾病与职业暴露 -->
        <div v-show="step === 2">
          <el-form-item label="一级亲属（父母、兄弟姐妹、子女）是否有肺癌病史？">
            <el-switch v-model="form.family_history" active-text="是" inactive-text="否" />
          </el-form-item>

          <el-form-item label="是否患有慢性肺部疾病（如COPD、慢性支气管炎、肺结核等）？">
            <el-switch v-model="form.lung_disease" active-text="是" inactive-text="否" />
          </el-form-item>

          <el-form-item label="是否有长期职业暴露史（石棉、氡气、粉尘、化学物质等）？">
            <el-switch v-model="form.occupational_exposure" active-text="是" inactive-text="否" />
          </el-form-item>
        </div>

        <!-- 第四步：确认 -->
        <div v-show="step === 3">
          <div class="confirm-section">
            <h3>请确认您的信息</h3>
            <el-descriptions :column="1" border>
              <el-descriptions-item label="年龄">{{ form.age }} 岁</el-descriptions-item>
              <el-descriptions-item label="吸烟状态">
                {{ { never: '从不吸烟', quit: '已戒烟', current: '当前吸烟' }[form.smoking_status] }}
              </el-descriptions-item>
              <el-descriptions-item v-if="showPackYears" label="吸烟包年数">
                {{ form.pack_years }} 包年
              </el-descriptions-item>
              <el-descriptions-item label="二手烟暴露">{{ form.secondhand_smoke ? '是' : '否' }}</el-descriptions-item>
              <el-descriptions-item label="肺癌家族史">{{ form.family_history ? '是' : '否' }}</el-descriptions-item>
              <el-descriptions-item label="慢性肺病史">{{ form.lung_disease ? '是' : '否' }}</el-descriptions-item>
              <el-descriptions-item label="职业暴露">{{ form.occupational_exposure ? '是' : '否' }}</el-descriptions-item>
            </el-descriptions>
          </div>
        </div>

        <!-- 操作按钮 -->
        <div class="form-actions">
          <el-button v-if="step > 0" @click="prevStep">上一步</el-button>
          <el-button v-if="step < 3" type="primary" @click="nextStep">下一步</el-button>
          <el-button v-if="step === 3" type="primary" :loading="loading" @click="handleSubmit">
            提交评估
          </el-button>
        </div>
      </el-form>
    </div>
  </div>
</template>

<style scoped lang="scss">
.assessment-page {
  max-width: 700px;
  margin: 0 auto;
}

.assessment-card {
  h2 {
    text-align: center;
    font-size: 24px;
    color: #303133;
    margin-bottom: 8px;
  }

  .subtitle {
    text-align: center;
    color: #909399;
    margin-bottom: 24px;
  }
}

.steps-bar {
  margin-bottom: 32px;
}

.assessment-form {
  min-height: 300px;
}

.hint {
  margin-left: 12px;
  font-size: 13px;
  color: #909399;
}

.confirm-section {
  h3 {
    margin-bottom: 16px;
    color: #303133;
  }
}

.form-actions {
  display: flex;
  justify-content: center;
  gap: 12px;
  margin-top: 32px;
  padding-top: 24px;
  border-top: 1px solid #ebeef5;
}
</style>
