<template>
  <div class="page">
    <div class="page-header">
      <h2>Sửa liên hệ</h2>
      <el-button @click="router.back()">Quay lại</el-button>
    </div>

    <el-card v-loading="loading">
      <el-form :model="form" label-width="160px">

        <el-divider content-position="left">Phân loại</el-divider>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="Loại liên hệ">
              <el-select v-model="form.contact_type" style="width:100%">
                <el-option label="Khách hàng" value="customers" />
                <el-option label="Tiềm năng" value="lead" />
                <el-option label="Nhà cung cấp" value="suppliers" />
                <el-option label="Đối tác" value="partners" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="Loại đối tượng">
              <el-tag :type="form.contact_type1 === 'organization' ? 'primary' : 'success'" size="large">
                {{ form.contact_type1 === 'organization' ? '🏢 Tổ chức' : '🧑 Cá nhân' }}
              </el-tag>
              <div class="field-hint">Không thể thay đổi sau khi tạo liên hệ</div>
            </el-form-item>
          </el-col>
        </el-row>

        <el-divider content-position="left">Thông tin cơ bản</el-divider>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="Mã liên hệ" required>
              <el-input v-model="form.code" placeholder="VD: LH0001" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="Người phụ trách">
              <el-input-number
                v-model="form.assigned_user_id"
                :controls="false"
                style="width:100%"
                placeholder="Nhập ID"
              />
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="Tên công ty">
              <el-input v-model="form.company_name" placeholder="Tên công ty / tổ chức" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="Họ và tên">
              <el-input v-model="form.full_name" placeholder="Họ và tên" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="Điện thoại">
              <el-input v-model="form.phone" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="Email">
              <el-input v-model="form.email" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-divider content-position="left">Thông tin bổ sung</el-divider>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="Mã số thuế">
              <el-input v-model="form.tax_code" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="Website">
              <el-input v-model="form.website" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-form-item label="Ngành nghề">
          <el-input v-model="form.industry" />
        </el-form-item>

        <el-divider content-position="left">Địa chỉ</el-divider>

        <el-form-item label="Tỉnh / Thành phố">
          <el-input v-model="form.province" />
        </el-form-item>

        <el-form-item label="Địa chỉ chi tiết">
          <el-input v-model="form.address" type="textarea" :rows="3" />
        </el-form-item>

        <el-divider content-position="left">Marketing & CRM</el-divider>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="Nguồn">
              <el-input-number
                v-model="form.source_id"
                :controls="false"
                style="width:100%"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="Chiến dịch">
              <el-input v-model="form.campaign" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="Ngày sinh">
              <el-date-picker
                v-model="form.birthday"
                type="date"
                value-format="YYYY-MM-DD"
                style="width: 100%"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="Trạng thái">
              <el-select v-model="form.status" style="width:100%">
                <el-option label="Mới" value="new" />
                <el-option label="Khách hàng" value="customers" />
                <el-option label="Đang hoạt động" value="active" />
                <el-option label="Ngừng hoạt động" value="inactive" />
                <el-option label="Đang chăm sóc" value="serving" />
                <el-option label="Đang giao dịch" value="trading" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>

        <el-form-item label="Ghi chú">
          <el-input v-model="form.notes" type="textarea" :rows="4" />
        </el-form-item>

        <div class="footer">
          <el-button @click="router.back()">Hủy</el-button>
          <el-button type="primary" :loading="saving" @click="saveContact">
            Lưu thay đổi
          </el-button>
        </div>

      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import axios from "axios";
import { ref, onMounted } from "vue";
import { ElMessage } from "element-plus";
import { useRouter, useRoute } from "vue-router";

const router = useRouter();
const route = useRoute();

const loading = ref(false);
const saving = ref(false);

const form = ref({
  code: "",
  contact_type: "customers",
  contact_type1: "",
  company_name: "",
  full_name: "",
  tax_code: "",
  phone: "",
  email: "",
  website: "",
  birthday: "",
  address: "",
  province: "",
  industry: "",
  source_id: null,
  campaign: "",
  assigned_user_id: null,
  status: "new",
  notes: "",
});

const loadContact = async () => {
  loading.value = true;
  try {
    const res = await axios.get(
      `http://127.0.0.1:8000/api/contacts/${route.params.id}/`
    );
    form.value = { ...form.value, ...res.data };
  } catch (error) {
    console.error(error);
    ElMessage.error("Không tải được dữ liệu liên hệ");
  } finally {
    loading.value = false;
  }
};

const saveContact = async () => {
  if (!form.value.code) {
    ElMessage.warning("Vui lòng nhập mã liên hệ");
    return;
  }

  saving.value = true;
  try {
    await axios.patch(
      `http://127.0.0.1:8000/api/contacts/${route.params.id}/`,
      form.value
    );
    ElMessage.success("Cập nhật liên hệ thành công!");
    router.push("/contacts/list");
  } catch (error) {
    console.error(error.response?.data);
    ElMessage.error("Có lỗi xảy ra khi cập nhật liên hệ");
  } finally {
    saving.value = false;
  }
};

onMounted(() => {
  loadContact();
});
</script>

<style scoped>
.page { padding: 20px; }
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}
.page-header h2 { margin: 0; }

.field-hint {
  font-size: 12px;
  color: #909399;
  margin-top: 6px;
}

.footer {
  margin-top: 30px;
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}
</style>