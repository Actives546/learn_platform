<template>
  <div class="home-view">
    <div class="status-card">
      <h3>框架状态总览</h3>
      <div v-if="loading" class="loading">
        <div class="spinner"></div>
      </div>
      <template v-else-if="fullHealth">
        <div class="status-item">
          <span class="status-label">整体状态</span>
          <span 
            class="status-value" 
            :class="fullHealth.overall_status === 'healthy' ? 'success' : 'error'"
          >
            {{ fullHealth.overall_status === 'healthy' ? '✅ 健康' : '⚠️ 异常' }}
          </span>
        </div>
        <div class="status-item">
          <span class="status-label">后端服务</span>
          <span class="status-value success">
            ✅ {{ fullHealth.backend.status }}
          </span>
        </div>
        <div class="status-item">
          <span class="status-label">版本号</span>
          <span class="status-value">{{ fullHealth.backend.version }}</span>
        </div>
        <div class="status-item">
          <span class="status-label">检查时间</span>
          <span class="status-value">{{ formatTime(fullHealth.timestamp) }}</span>
        </div>
      </template>
    </div>

    <div class="status-card">
      <h3>数据库连接状态</h3>
      <template v-if="dbHealth">
        <div class="status-item">
          <span class="status-label">连接状态</span>
          <span 
            class="status-value" 
            :class="dbHealth.connected ? 'success' : 'error'"
          >
            {{ dbHealth.connected ? '✅ 已连接' : '❌ 未连接' }}
          </span>
        </div>
        <div class="status-item">
          <span class="status-label">状态说明</span>
          <span class="status-value">{{ dbHealth.db_message }}</span>
        </div>
      </template>
    </div>

    <div class="status-card">
      <h3>Redis连接状态</h3>
      <template v-if="redisHealth">
        <div class="status-item">
          <span class="status-label">连接状态</span>
          <span 
            class="status-value" 
            :class="redisHealth.connected ? 'success' : 'error'"
          >
            {{ redisHealth.connected ? '✅ 已连接' : '❌ 未连接' }}
          </span>
        </div>
        <div class="status-item">
          <span class="status-label">状态说明</span>
          <span class="status-value">{{ redisHealth.redis_message }}</span>
        </div>
      </template>
    </div>

    <div class="status-card">
      <h3>操作测试</h3>
      <div class="btn-group">
        <button 
          class="btn btn-primary" 
          @click="checkAll"
          :disabled="loading"
        >
          刷新全部状态
        </button>
        <button 
          class="btn btn-success" 
          @click="testRedis"
          :disabled="loading"
        >
          测试Redis读写
        </button>
        <button 
          class="btn btn-info" 
          @click="checkBackend"
          :disabled="loading"
        >
          检查后端连接
        </button>
      </div>

      <div v-if="backendResult" class="result-box">
        <strong>后端检查结果：</strong>
        <pre>{{ JSON.stringify(backendResult, null, 2) }}</pre>
      </div>

      <div v-if="redisTestResult" class="result-box">
        <strong>Redis读写测试结果：</strong>
        <pre>{{ JSON.stringify(redisTestResult, null, 2) }}</pre>
      </div>

      <div v-if="errorMessage" class="result-box" style="color: #ef4444; background: #fef2f2;">
        <strong>错误信息：</strong>
        <pre>{{ errorMessage }}</pre>
      </div>
    </div>

    <div class="status-card">
      <h3>跨域连通说明</h3>
      <div class="status-item">
        <span class="status-label">前端地址</span>
        <span class="status-value">http://localhost:5173</span>
      </div>
      <div class="status-item">
        <span class="status-label">后端地址</span>
        <span class="status-value">http://localhost:8000</span>
      </div>
      <div class="status-item">
        <span class="status-label">代理配置</span>
        <span class="status-value">/api -> http://localhost:8000</span>
      </div>
      <div class="status-item">
        <span class="status-label">CORS配置</span>
        <span class="status-value">已允许 http://localhost:5173</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { healthApi } from '../api/request'

const loading = ref(false)
const errorMessage = ref('')
const fullHealth = ref(null)
const dbHealth = ref(null)
const redisHealth = ref(null)
const backendResult = ref(null)
const redisTestResult = ref(null)

const formatTime = (isoString) => {
  if (!isoString) return ''
  const date = new Date(isoString)
  return date.toLocaleString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit'
  })
}

const checkAll = async () => {
  loading.value = true
  errorMessage.value = ''
  redisTestResult.value = null
  
  try {
    const [full, db, redis] = await Promise.all([
      healthApi.getFullHealth(),
      healthApi.getDbHealth(),
      healthApi.getRedisHealth()
    ])
    
    fullHealth.value = full
    dbHealth.value = db
    redisHealth.value = redis
  } catch (error) {
    errorMessage.value = error.message
    console.error('检查失败:', error)
  } finally {
    loading.value = false
  }
}

const checkBackend = async () => {
  loading.value = true
  errorMessage.value = ''
  backendResult.value = null
  
  try {
    const result = await healthApi.getHealth()
    backendResult.value = result
  } catch (error) {
    errorMessage.value = error.message
    console.error('后端检查失败:', error)
  } finally {
    loading.value = false
  }
}

const testRedis = async () => {
  loading.value = true
  errorMessage.value = ''
  redisTestResult.value = null
  
  try {
    const result = await healthApi.testRedisOperations()
    redisTestResult.value = result
  } catch (error) {
    errorMessage.value = error.message
    console.error('Redis测试失败:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  checkAll()
})
</script>
