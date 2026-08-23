import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { AssessmentResult } from '../api/assessment'

export const useAssessmentStore = defineStore('assessment', () => {
  const lastResult = ref<AssessmentResult | null>(null)

  function setResult(result: AssessmentResult) {
    lastResult.value = result
  }

  function clearResult() {
    lastResult.value = null
  }

  return { lastResult, setResult, clearResult }
})
