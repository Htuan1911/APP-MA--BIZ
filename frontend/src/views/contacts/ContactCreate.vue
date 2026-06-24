<template>
  <div class="page-container">
    <div class="page-header">
      <span class="header-badge">3</span>
      <h2>Tạo mới Liên hệ</h2>
    </div>

    <div class="steps-wrapper">
      <div 
        class="step-node" 
        :class="{ active: activeStep === 0, completed: activeStep > 0 }"
      >
        <span class="node-index">1</span>
        <span class="node-text">Chọn loại</span>
      </div>
      <div class="step-line" :class="{ fill: activeStep > 0 }"></div>
      
      <div 
        class="step-node" 
        :class="{ active: activeStep === 1, completed: activeStep > 1 }"
      >
        <span class="node-index">2</span>
        <span class="node-text">Thông tin liên hệ</span>
      </div>
      <div class="step-line" :class="{ fill: activeStep > 1 }"></div>

      <div 
        class="step-node" 
        :class="{ active: activeStep === 2, completed: activeStep === 2 }"
      >
        <span class="node-index">3</span>
        <span class="node-text">Hoàn tất</span>
      </div>
    </div>

    <div class="main-card">
      
      <div v-if="activeStep === 0" class="step-content animate-fade">
        <div class="step-intro">
          <h3>Chọn loại liên hệ</h3>
          <p>Vui lòng chọn loại liên hệ bạn muốn tạo.</p>
        </div>

        <el-row :gutter="24" class="card-grid">
          <el-col :span="12" v-for="entity in entityTypes" :key="entity.value">
            <div
              class="selection-card"
              :class="{ selected: form.contact_type1 === entity.value }"
              @click="form.contact_type1 = entity.value"
            >
              <div class="checked-badge" v-if="form.contact_type1 === entity.value">
                <el-icon><Check /></el-icon>
              </div>

              <div class="card-icon-box">
                <el-icon v-if="entity.value === 'organization'"><OfficeBuilding /></el-icon>
                <el-icon v-else><User /></el-icon>
              </div>
              
              <h4 class="card-label">{{ entity.label }}</h4>
              <p class="card-desc">{{ entity.desc }}</p>
            </div>
          </el-col>
        </el-row>

        <div class="sub-classification">
          <p class="sub-title">Phân nhóm hệ thống</p>
          <el-radio-group v-model="form.contact_type" class="custom-radio-group">
            <el-radio-button label="customers">Khách hàng</el-radio-button>
            <el-radio-button label="lead">Tiềm năng</el-radio-button>
            <el-radio-button label="suppliers">Nhà cung cấp</el-radio-button>
            <el-radio-button label="partners">Đối tác</el-radio-button>
          </el-radio-group>
        </div>
      </div>

      <div v-if="activeStep === 1" class="step-content animate-fade">
        <el-form :model="form" label-position="top" class="modern-form">
          
          <div class="form-section">
            <h4 class="section-title">Thông tin cơ bản</h4>
            <el-row :gutter="20">
              <el-col :span="8">
                <el-form-item label="Mã liên hệ" required>
                  <el-input v-model="form.code" placeholder="VD: LH0001" />
                </el-form-item>
              </el-col>
              <el-col :span="16">
                <el-form-item :label="isOrganization ? 'Tên tổ chức / Công ty' : 'Họ và tên cá nhân'" required>
                  <el-input v-model="form.company_name" v-if="isOrganization" placeholder="Nhập tên doanh nghiệp..." />
                  <el-input v-model="form.full_name" v-else placeholder="Nhập họ tên khách hàng..." />
                </el-form-item>
              </el-col>
            </el-row>

            <el-row :gutter="20">
              <el-col :span="12">
                <el-form-item label="Số điện thoại">
                  <el-input v-model="form.phone" placeholder="Nhập số điện thoại" />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="Địa chỉ Email">
                  <el-input v-model="form.email" placeholder="example@domain.com" />
                </el-form-item>
              </el-col>
            </el-row>
          </div>

          <div class="form-section">
            <h4 class="section-title">Dữ liệu doanh nghiệp & CRM</h4>
            <el-row :gutter="20">
              <el-col :span="isOrganization ? 8 : 12">
                <el-form-item label="Ngày sinh / Ngày thành lập">
                  <el-date-picker
                    v-model="form.birthday"
                    type="date"
                    placeholder="Chọn ngày"
                    value-format="YYYY-MM-DD"
                    style="width: 100%"
                  />
                </el-form-item>
              </el-col>
              <el-col :span="8" v-if="isOrganization">
                <el-form-item label="Mã số thuế">
                  <el-input v-model="form.tax_code" placeholder="MST doanh nghiệp" />
                </el-form-item>
              </el-col>
              <el-col :span="isOrganization ? 8 : 12">
                <el-form-item label="Website">
                  <el-input v-model="form.website" placeholder="https://..." />
                </el-form-item>
              </el-col>
            </el-row>

            <el-row :gutter="20">
              <el-col :span="8">
                <el-form-item label="Ngành nghề">
                  <el-input v-model="form.industry" placeholder="VD: Công nghệ, Bán lẻ" />
                </el-form-item>
              </el-col>
              <el-col :span="8">
                <el-form-item label="ID Người phụ trách">
                  <el-input v-model="form.assigned_user_id" placeholder="ID số nguyên (VD: 1)" />
                </el-form-item>
              </el-col>
              <el-col :span="8"/>
                <el-form-item label="Trạng thái xử lý">
                  <el-select v-model="form.status" style="width:100%">
                    <el-option label="Mới (New)" value="new" />
                    <el-option label="Khách hàng" value="customers" />
                    <el-option label="Đang hoạt động" value="active" />
                    <el-option label="Ngừng hoạt động" value="inactive" />
                    <el-option label="Đang chăm sóc" value="serving" />
                    <el-option label="Đang giao dịch" value="trading" />
                  </el-select>
                </el-form-item>
              </</el-col>
            </el-row>
          </div>

          <div class="form-section">
            <h4 class="section-title">Thông tin địa chỉ & Phân tích</h4>
            <el-row :gutter="20">
              <el-col :span="8">
                <el-form-item label="Tỉnh / Thành phố">
                  <el-input v-model="form.province" placeholder="Tỉnh, thành" />
                </el-form-item>
              </el-col>
              <el-col :span="8">
                <el-form-item label="ID Nguồn đến">
                  <el-input v-model="form.source_id" placeholder="ID số nguyên (VD: 2)" />
                </el-form-item>
              </el-col>
              <el-col :span="8">
                <el-form-item label="Chiến dịch Marketing">
                  <el-input v-model="form.campaign" placeholder="Tên chiến dịch" />
                </el-form-item>
              </el-col>
            </el-row>

            <el-form-item label="Địa chỉ chi tiết">
              <el-input v-model="form.address" type="textarea" :rows="2" placeholder="Số nhà, tên đường..." />
            </el-form-item>

            <el-form-item label="Ghi chú nội bộ">
              <el-input v-model="form.notes" type="textarea" :rows="3" placeholder="Nhập ghi chú..." />
            </el-form-item>
          </div>

        </el-form>
      </div>

      <div v-if="activeStep === 2" class="step-content final-step animate-fade">
        <div class="success-illustration">
          <div class="success-ring">
            <el-icon><Check /></el-icon>
          </div>
        </div>
        <h3>Mọi thứ đã sẵn sàng!</h3>
        <p>Vui lòng rà soát lại thông tin trước khi lưu hồ sơ này vào hệ thống.</p>
      </div>

      <div class="action-footer">
        <el-button v-if="activeStep === 0" @click="cancelAction" class="btn-cancel">Hủy</el-button>
        <el-button v-if="activeStep > 0" @click="activeStep--" class="btn-back">Quay lại</el-button>
        
        <el-button v-if="activeStep < 2" type="primary" @click="nextStep" class="btn-next">
          Tiếp tục <span class="arrow-icon">→</span>
        </el-button>
        <el-button v-if="activeStep === 2" type="success" :loading="loading" @click="createContact" class="btn-submit">
          Hoàn tất lưu hồ sơ
        </el-button>
      </div>

    </div>
  </div>
</template>

<script setup>
import axios from "axios";
import { ref, computed } from "vue";
import { ElMessage } from "element-plus";
import { useRouter } from "vue-router";
import { OfficeBuilding, User, Check } from "@element-plus/icons-vue";

const router = useRouter();
const loading = ref(false);
const activeStep = ref(0);

const form = ref({
  code: "",
  contact_type: "customers",
  contact_type1: "organization",
  company_name: "",
  full_name: "",
  tax_code: "",
  phone: "",
  email: "",
  website: "",
  birthday: null,
  address: "",
  province: "",
  industry: "",
  source_id: "",
  campaign: "",
  assigned_user_id: "",
  status: "new",
  notes: "",
});

const entityTypes = [
  { value: "organization", label: "Tổ chức / Công ty", desc: "Dành cho doanh nghiệp, tổ chức, công ty, cơ quan..." },
  { value: "individual", label: "Cá nhân", desc: "Dành cho cá nhân, khách hàng cá nhân..." },
];

const isOrganization = computed(() => form.value.contact_type1 === "organization");

const cancelAction = () => {
  router.push("/contacts/list");
};

const nextStep = () => {
  if (activeStep.value === 0) {
    if (!form.value.contact_type1) {
      ElMessage.warning("Vui lòng chọn phân loại đối tượng");
      return;
    }
  }
  if (activeStep.value === 1) {
    if (!form.value.code) {
      ElMessage.warning("Vui lòng không để trống mã liên hệ");
      return;
    }
    if (isOrganization.value && !form.value.company_name) {
      ElMessage.warning("Vui lòng điền tên tổ chức / công ty");
      return;
    }
    if (!isOrganization.value && !form.value.full_name) {
      ElMessage.warning("Vui lòng điền tên cá nhân");
      return;
    }
  }
  activeStep.value++;
};

const createContact = async () => {
  loading.value = true;

  // --- ĐOẠN XỬ LÝ ÉP KIỂU ĐỂ KHÔNG BỊ LỖI VALIDATION BACKEND ---
  const payload = { ...form.value };

  // 1. Xử lý trường birthday: Nếu trống thì gán null, có giá trị thì giữ nguyên YYYY-MM-DD
  if (!payload.birthday) {
    payload.birthday = null;
  }

  // 2. Xử lý trường source_id: Chuyển text thành số nguyên Number hoặc null nếu trống
  if (payload.source_id !== "" && payload.source_id !== null) {
    payload.source_id = parseInt(payload.source_id, 10);
    if (isNaN(payload.source_id)) {
      ElMessage.error("ID Nguồn đến phải là một số nguyên hợp lệ!");
      loading.value = false;
      return;
    }
  } else {
    payload.source_id = null;
  }

  // 3. Xử lý trường assigned_user_id: Tương tự ép sang kiểu số nguyên
  if (payload.assigned_user_id !== "" && payload.assigned_user_id !== null) {
    payload.assigned_user_id = parseInt(payload.assigned_user_id, 10);
    if (isNaN(payload.assigned_user_id)) {
      ElMessage.error("ID Người phụ trách phải là một số nguyên hợp lệ!");
      loading.value = false;
      return;
    }
  } else {
    payload.assigned_user_id = null;
  }

  try {
    // Gửi payload đã qua chuẩn hóa dữ liệu lên API
    await axios.post("http://127.0.0.1:8000/api/contacts/", payload);
    ElMessage.success("Hồ sơ dữ liệu đã được khởi tạo thành công!");
    router.push("/contacts/list");
  } catch (error) {
    console.error(error.response?.data);
    // Hiển thị chi tiết lỗi từ API để dễ debug nếu có lỗi khác phát sinh
    if (error.response?.data) {
      const apiErrors = error.response.data;
      const errorMsg = Object.keys(apiErrors).map(key => `${key}: ${apiErrors[key][0]}`).join(" | ");
      ElMessage.error(`Lỗi từ hệ thống: ${errorMsg}`);
    } else {
      ElMessage.error("Xảy ra lỗi bất định từ máy chủ, vui lòng kiểm tra lại");
    }
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

.page-container {
  font-family: 'Inter', -apple-system, sans-serif;
  padding: 30px 40px;
  background-color: #ffffff;
  min-height: 100vh;
  max-width: 900px;
  margin: 0 auto;
}

.page-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 35px;
}
.header-badge {
  background-color: #1e60ed;
  color: white;
  font-weight: 700;
  width: 26px;
  height: 26px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
}
.page-header h2 {
  font-size: 22px;
  font-weight: 700;
  color: #111827;
  margin: 0;
}

.steps-wrapper {
  display: flex;
  align-items: center;
  margin-bottom: 45px;
  padding: 0 10px;
}
.step-node {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #9ca3af;
  font-weight: 500;
  font-size: 14px;
}
.node-index {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background-color: #f3f4f6;
  color: #6b7280;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  font-weight: 600;
  transition: all 0.3s;
}
.step-node.active { color: #111827; }
.step-node.active .node-index { background-color: #1e60ed; color: #ffffff; }
.step-node.completed .node-index { background-color: #e6f0ff; color: #1e60ed; }
.step-line { flex-grow: 1; height: 2px; background-color: #f3f4f6; margin: 0 16px; transition: background-color 0.4s; }
.step-line.fill { background-color: #1e60ed; }

.step-intro { margin-bottom: 30px; }
.step-intro h3 { font-size: 18px; font-weight: 600; color: #111827; margin: 0 0 6px 0; }
.step-intro p { font-size: 13.5px; color: #6b7280; margin: 0; }
.card-grid { margin-bottom: 35px; }

.selection-card {
  position: relative;
  border: 1px solid #e5e7eb;
  border-radius: 12px;
  padding: 40px 24px;
  text-align: center;
  cursor: pointer;
  background-color: #ffffff;
  transition: border-color 0.25s, box-shadow 0.25s;
  height: 100%;
  box-sizing: border-box;
}
.selection-card:hover { border-color: #1e60ed; }
.selection-card.selected { border: 1.5px solid #1e60ed; box-shadow: 0 0 0 1px #1e60ed; }
.card-icon-box { font-size: 40px; color: #6b7280; margin-bottom: 20px; display: flex; justify-content: center; }
.selection-card.selected .card-icon-box { color: #1e60ed; }
.card-label { font-size: 15.5px; font-weight: 600; color: #111827; margin: 0 0 8px 0; }
.card-desc { font-size: 12.5px; color: #6b7280; line-height: 1.5; margin: 0; }
.checked-badge {
  position: absolute;
  top: 14px;
  right: 14px;
  background-color: #1e60ed;
  color: white;
  width: 18px;
  height: 18px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 10px;
}

.sub-classification { border-top: 1px solid #f3f4f6; padding-top: 25px; }
.sub-title { font-size: 13px; font-weight: 600; color: #4b5563; margin-bottom: 12px; text-transform: uppercase; letter-spacing: 0.5px; }
.custom-radio-group :deep(.el-radio-button__inner) { padding: 10px 20px; font-size: 13px; border-color: #e5e7eb; }
.custom-radio-group :deep(.el-radio-button__original-radio:checked + .el-radio-button__inner) { background-color: #1e60ed; border-color: #1e60ed; }

.modern-form .form-section { background-color: #f9fafb; padding: 24px; border-radius: 12px; margin-bottom: 20px; border: 1px solid #f1f3f5; }
.section-title { font-size: 14px; font-weight: 600; color: #1e60ed; margin: 0 0 18px 0; }
:deep(.el-form-item__label) { font-size: 13px; font-weight: 500; color: #374151; padding-bottom: 6px !important; }
:deep(.el-input__wrapper) { box-shadow: 0 0 0 1px #e5e7eb inset; border-radius: 6px; padding: 4px 12px; }
:deep(.el-input__wrapper.is-focus) { box-shadow: 0 0 0 1px #1e60ed inset !important; }

.final-step { text-align: center; padding: 40px 0; }
.success-illustration { display: flex; justify-content: center; margin-bottom: 20px; }
.success-ring {
  width: 56px;
  height: 56px;
  background-color: #e6f8f1;
  color: #10b981;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
}
.final-step h3 { font-size: 18px; color: #111827; margin: 0 0 8px 0; }
.final-step p { color: #6b7280; font-size: 13.5px; }

.action-footer { margin-top: 40px; display: flex; justify-content: flex-end; gap: 12px; }
.btn-cancel { background-color: #f3f4f6; border: none; color: #4b5563; padding: 10px 22px; border-radius: 6px; font-weight: 500; }
.btn-cancel:hover { background-color: #e5e7eb; color: #111827; }
.btn-next, .btn-submit { padding: 10px 24px; border-radius: 6px; font-weight: 500; }
.btn-next { background-color: #1e60ed; border: none; }
.arrow-icon { margin-left: 4px; }

.animate-fade { animation: fadeIn 0.35s ease-in-out; }
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(6px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>