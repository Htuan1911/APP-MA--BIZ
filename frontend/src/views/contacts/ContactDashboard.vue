<template>
  <div class="dashboard">
    <div class="page-header">
      <div class="header-title">
        <span class="header-badge">1</span>
        <h2>Dashboard Liên hệ</h2>
      </div>
    </div>

    <el-row :gutter="16" class="stats-row">
      <el-col :span="6" v-for="item in stats" :key="item.title" @click="goToList">
        <el-card shadow="none" class="stat-card">
          <div class="stat-content">
            <div class="icon-wrapper" :style="{ color: item.color, backgroundColor: item.bgColor }">
              <el-icon v-if="item.title.includes('Tổng')"><User /></el-icon>
              <el-icon v-else-if="item.title.includes('Khách')"><Suitcase /></el-icon>
              <el-icon v-else-if="item.title.includes('cung')"><Shop /></el-icon>
              <el-icon v-else><TrendCharts /></el-icon>
            </div>

            <div class="stat-info">
              <p class="title">{{ item.title }}</p>
              <h2 class="value">{{ item.value }}</h2>
              <span class="growth">
                <span class="arrow">↑</span> {{ item.growth }}% <span class="compare-text">so với tháng trước</span>
              </span>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="16" class="chart-row">
      <el-col :span="10">
        <el-card shadow="none" class="panel-card">
          <h3 class="panel-title">Phân loại liên hệ</h3>
          <div class="pie-container">
            <div ref="pieChart" style="width: 100%; height: 240px;"></div>
          </div>
        </el-card>
      </el-col>

      <el-col :span="14">
        <el-card shadow="none" class="panel-card">
          <div class="chart-header">
            <h3 class="panel-title">Liên hệ mới theo tháng</h3>
            <el-select v-model="year" class="year-select">
              <el-option label="Năm 2024" value="2024" />
            </el-select>
          </div>
          <div ref="lineChart" style="width: 100%; height: 240px;"></div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="16" class="chart-row">
      <el-col :span="10">
        <el-card shadow="none" class="panel-card">
          <h3 class="panel-title">Liên hệ mới nhất</h3>

          <el-table :data="latestContacts" class="custom-table" :show-header="false">
            <el-table-column prop="name" min-width="150" />
            <el-table-column prop="type" align="center" width="110">
              <template #default="scope">
                <span class="table-tag" :class="getTagClass(scope.row.type)">{{ scope.row.type }}</span>
              </template>
            </el-table-column>
            <el-table-column prop="time" align="right" width="100">
              <template #default="scope">
                <span class="table-time">{{ scope.row.time }}</span>
              </template>
            </el-table-column>
          </el-table>

          <div class="view-all">
            <el-link :underlined="false" type="primary" @click="goToList">Xem tất cả →</el-link>
          </div>
        </el-card>
      </el-col>

      <el-col :span="14">
        <el-card shadow="none" class="panel-card">
          <h3 class="panel-title">Nguồn liên hệ</h3>
          <div ref="barChart" style="width: 100%; height: 240px;"></div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import * as echarts from "echarts";
import { User, Suitcase, Shop, TrendCharts } from "@element-plus/icons-vue";

const pieChart = ref();
const lineChart = ref();
const barChart = ref();
const router = useRouter();

const year = ref("2024");

const goToList = () => {
  router.push("/contacts/list");
};

const getTagClass = (type) => {
  if (type === "Khách hàng") return "tag-client";
  if (type === "Tiềm năng") return "tag-lead";
  return "tag-supplier";
};

// Data configurations exactly mapping image colors and statistics
const stats = [
  { title: "Tổng liên hệ", value: "2.568", growth: 15, color: "#1e60ed", bgColor: "#e8effe" },
  { title: "Khách hàng", value: "1.253", growth: 12, color: "#10b981", bgColor: "#e6f8f1" },
  { title: "Nhà cung cấp", value: "216", growth: 8, color: "#f59e0b", bgColor: "#fef6e7" },
  { title: "Tiềm năng (Lead)", value: "1.099", growth: 18, color: "#8b5cf6", bgColor: "#f4f0fd" },
];

const latestContacts = [
  { name: "Công ty TNHH ABC", type: "Khách hàng", time: "10:20" },
  { name: "Nguyễn Văn A", type: "Tiềm năng", time: "Hôm qua" },
  { name: "Công ty Cổ phần XYZ", type: "Khách hàng", time: "Hôm qua" },
  { name: "Trần Thị B", type: "Nhà cung cấp", time: "2 ngày trước" },
  { name: "Công ty CP Giải pháp Tech", type: "Tiềm năng", time: "2 ngày trước" },
];

onMounted(() => {
  initPieChart();
  initLineChart();
  initBarChart();
});

const initPieChart = () => {
  const chart = echarts.init(pieChart.value);
  chart.setOption({
    color: ["#1e60ed", "#8b5cf6", "#f59e0b", "#ef4444"],
    legend: {
      orient: "vertical",
      right: "10%",
      top: "center",
      icon: "square",
      itemWidth: 10,
      itemHeight: 10,
      textStyle: { fontSize: 12, color: "#4b5563" },
      formatter: function (name) {
        const dataMap = {
          "Khách hàng": "49%  (1.253)",
          "Tiềm năng": "38%  (1.099)",
          "Nhà cung cấp": "9%  (216)",
          "Đối tác": "4%  (100)"
        };
        return `${name.padEnd(14, ' ')} ${dataMap[name] || ''}`;
      }
    },
    series: [
      {
        type: "pie",
        radius: ["55%", "80%"],
        center: ["30%", "50%"],
        avoidLabelOverlap: false,
        label: { show: false },
        data: [
          { value: 1253, name: "Khách hàng" },
          { value: 1099, name: "Tiềm năng" },
          { value: 216, name: "Nhà cung cấp" },
          { value: 100, name: "Đối tác" },
        ],
      },
    ],
  });
};

const initLineChart = () => {
  const chart = echarts.init(lineChart.value);
  chart.setOption({
    grid: { left: "4%", right: "4%", bottom: "3%", containLabel: true },
    tooltip: { trigger: "axis" },
    xAxis: {
      type: "category",
      boundaryGap: false,
      data: ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T10", "T11", "T12"],
      axisLine: { lineStyle: { color: "#e5e7eb" } },
      axisLabel: { color: "#6b7280" }
    },
    yAxis: {
      type: "value",
      max: 400,
      interval: 100,
      splitLine: { lineStyle: { color: "#f3f4f6" } },
      axisLabel: { color: "#6b7280" }
    },
    series: [
      {
        data: [70, 110, 160, 260, 160, 230, 290, 190, 240, 180, 230, 305],
        type: "line",
        symbol: "circle",
        symbolSize: 6,
        lineStyle: { color: "#1e60ed", width: 2 },
        itemStyle: { color: "#1e60ed" }
      },
    ],
  });
};

const initBarChart = () => {
  const chart = echarts.init(barChart.value);
  chart.setOption({
    grid: { left: "3%", right: "12%", bottom: "3%", containLabel: true },
    xAxis: { show: false },
    yAxis: {
      type: "category",
      data: ["Khác", "Google Ads", "Giới thiệu", "Facebook", "Website"].reverse(),
      axisLine: { show: false },
      axisTick: { show: false },
      axisLabel: { color: "#4b5563", fontSize: 12 }
    },
    series: [
      {
        type: "bar",
        barWidth: 14,
        roundCap: true,
        itemStyle: {
          color: function(params) {
            const colors = ["#1e60ed", "#3b82f6", "#ef4444", "#f59e0b", "#10b981"];
            return colors[params.dataIndex];
          },
          borderRadius: [0, 4, 4, 0]
        },
        label: {
          show: true,
          position: "right",
          formatter: function(params) {
            const percentages = ["35%", "25%", "20%", "10%", "10%"];
            return percentages[params.dataIndex];
          },
          color: "#4b5563",
          fontSize: 12
        },
        data: [35, 25, 20, 10, 10].reverse(),
      },
    ],
  });
};
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

.dashboard {
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
  padding: 24px;
  background-color: #fafbfc;
  min-height: 100vh;
}

/* --- HEADER TITLE STYLE --- */
.page-header {
  margin-bottom: 24px;
}
.header-title {
  display: flex;
  align-items: center;
  gap: 10px;
}
.header-badge {
  background-color: #1e60ed;
  color: white;
  font-weight: 700;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
}
.page-header h2 {
  font-size: 20px;
  font-weight: 700;
  color: #111827;
  margin: 0;
}

/* --- CARD KPI LAYOUT --- */
.stats-row {
  margin-bottom: 18px;
}
.stat-card {
  border-radius: 12px;
  border: 1px solid #f1f3f5;
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;
}
.stat-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.03);
}
.stat-content {
  display: flex;
  align-items: flex-start;
  gap: 14px;
}
.icon-wrapper {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 18px;
  flex-shrink: 0;
}
.stat-info {
  display: flex;
  flex-direction: column;
}
.stat-info .title {
  color: #4b5563;
  font-size: 13px;
  font-weight: 500;
  margin: 0 0 6px 0;
}
.stat-info .value {
  font-size: 24px;
  font-weight: 700;
  color: #111827;
  margin: 0 0 6px 0;
}
.growth {
  color: #10b981;
  font-size: 12px;
  font-weight: 500;
}
.growth .arrow {
  font-weight: 700;
}
.compare-text {
  color: #9ca3af;
  font-weight: 400;
}

/* --- PANELS & CHARTS --- */
.chart-row {
  margin-bottom: 16px;
}
.panel-card {
  border-radius: 12px;
  border: 1px solid #f1f3f5;
  height: 100%;
}
.panel-title {
  font-size: 14px;
  font-weight: 600;
  color: #111827;
  margin: 0 0 16px 0;
}
.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}
.chart-header .panel-title {
  margin-bottom: 0;
}
.year-select :deep(.el-input__wrapper) {
  background-color: #f3f4f6;
  border-radius: 6px;
  box-shadow: none !important;
}

/* --- TABLE SUB-COMPONENT --- */
.custom-table {
  width: 100%;
}
.custom-table :deep(tr) {
  background-color: transparent;
}
.custom-table :deep(td.el-table__cell) {
  border-bottom: 1px solid #f3f4f6 !important;
  padding: 10px 0;
}
.custom-table :deep(.cell) {
  padding: 0;
  color: #374151;
  font-size: 13px;
}
.table-tag {
  font-size: 12px;
  color: #6b7280;
}
.table-time {
  color: #9ca3af;
  font-size: 12px;
}
.view-all {
  margin-top: 14px;
}
.view-all :deep(.el-link) {
  font-size: 13px;
  font-weight: 500;
}
</style>