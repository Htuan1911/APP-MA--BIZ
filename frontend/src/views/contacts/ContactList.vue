<template>
  <div class="page-container">
    
    <div class="page-header-row">
      <div class="header-title-group">
        <span class="step-badge">2</span>
        <h2>Danh sách Liên hệ</h2>
      </div>
      <el-button 
        type="primary" 
        class="btn-create-contact"
        @click="$router.push('/contacts/create')"
      >
        <i class="fa-solid fa-plus mr-1"></i>Tạo liên hệ
      </el-button>
    </div>

    <div class="filter-wrapper-card">
      <div class="filter-grid">
        <div class="search-col">
          <el-input
            v-model="search"
            placeholder="Tìm kiếm tên, email, điện thoại, mã liên hệ..."
            clearable
            class="custom-search-input"
          >
            <template #prefix>
              <i class="fa-solid fa-magnifying-glass search-icon"></i>
            </template>
          </el-input>
        </div>

        <div class="filter-col">
          <el-select v-model="typeFilter" placeholder="Loại liên hệ" class="custom-select" clearable>
            <el-option label="Tất cả loại" value="" />
            <el-option label="Khách hàng" value="customers" />
            <el-option label="Tiềm năng" value="lead" />
            <el-option label="Nhà cung cấp" value="suppliers" />
            <el-option label="Đối tác" value="partners" />
          </el-select>
        </div>

        <div class="filter-col">
          <el-select v-model="statusFilter" placeholder="Trạng thái" class="custom-select" clearable>
            <el-option label="Tất cả trạng thái" value="" />
            <el-option label="Mới" value="new" />
            <el-option label="Khách hàng" value="customers" />
            <el-option label="Đang hoạt động" value="active" />
            <el-option label="Ngừng hoạt động" value="inactive" />
            <el-option label="Đang chăm sóc" value="serving" />
            <el-option label="Đang giao dịch" value="trading" />
          </el-select>
        </div>

        <div class="filter-col">
          <el-select placeholder="Nhân viên phụ trách" class="custom-select" disabled>
            <el-option label="Tất cả" value="" />
          </el-select>
        </div>

        <div class="filter-actions-col">
          <button class="btn-advanced-filter">
            <i class="fa-solid fa-sliders mr-1"></i> Bộ lọc
          </button>
          <el-button type="primary" class="btn-search-trigger" @click="loadContacts">
            Tìm kiếm
          </el-button>
        </div>
      </div>
    </div>

    <div class="table-container-card">
      <el-table
        :data="contacts"
        v-loading="loading"
        style="width: 100%"
        header-cell-class-name="custom-table-header"
        row-class-name="custom-table-row"
      >
        <el-table-column prop="code" label="Mã liên hệ" width="110">
          <template #default="{ row }">
            <span class="code-column-text">{{ row.code }}</span>
          </template>
        </el-table-column>

        <el-table-column prop="company_name" label="Tên liên hệ" min-width="200">
          <template #default="{ row }">
            <span class="contact-name-text">{{ row.company_name || row.full_name || '—' }}</span>
          </template>
        </el-table-column>

        <el-table-column prop="contact_type" label="Loại" width="130">
          <template #default="{ row }">
            <span :class="['custom-text-badge', getContactTypeClass(row.contact_type)]">
              {{ getContactTypeLabel(row.contact_type) }}
            </span>
          </template>
        </el-table-column>

        <el-table-column prop="phone" label="Điện thoại" width="130">
          <template #default="{ row }">
            <span class="phone-column-text">{{ row.phone || '—' }}</span>
          </template>
        </el-table-column>

        <el-table-column prop="email" label="Email" min-width="180">
          <template #default="{ row }">
            <span class="email-column-text">{{ row.email || '—' }}</span>
          </template>
        </el-table-column>

        <el-table-column prop="assigned_user_id" label="Phụ trách" width="120">
          <template #default="{ row }">
            <span class="assignee-text">{{ row.assigned_user_id ?? '—' }}</span>
          </template>
        </el-table-column>

        <el-table-column prop="status" label="Trạng thái" width="150">
          <template #default="{ row }">
            <span :class="['custom-text-badge', getStatusClass(row.status)]">
              {{ getStatusLabel(row.status) }}
            </span>
          </template>
        </el-table-column>

        <el-table-column label="Thao tác" width="150" fixed="right" align="center">
          <template #default="{ row }">
            <div class="row-actions-group">
              <el-button link type="primary" size="small" class="action-link-btn" @click="viewContact(row.id)">
                <i class="fa-solid fa-eye"></i>
              </el-button>
              <el-button link type="warning" size="small" class="action-link-btn" @click="editContact(row.id)">
                <i class="fa-solid fa-pen"></i>
              </el-button>
              <el-popconfirm
                title="Xóa liên hệ này?"
                confirm-button-text="Xóa"
                cancel-button-text="Hủy"
                confirm-button-type="danger"
                @confirm="deleteContact(row.id)"
              >
                <template #reference>
                  <el-button link type="danger" size="small" class="action-link-btn">
                    <i class="fa-solid fa-trash"></i>
                  </el-button>
                </template>
              </el-popconfirm>
            </div>
          </template>
        </el-table-column>
      </el-table>

      <div class="pagination-container-row">
        <span class="pagination-summary-text">
          Hiển thị 1 - {{ contacts.length }} của {{ total }} liên hệ
        </span>
        <el-pagination
          background
          layout="prev, pager, next"
          :total="total"
          :page-size="pageSize"
          @current-change="changePage"
          class="custom-el-pagination"
        />
      </div>
    </div>

  </div>
</template>

<script setup>
import axios from "axios";
import { ref, onMounted } from "vue";
import { ElMessage } from "element-plus";
import { useRouter } from "vue-router";

const router = useRouter();
const contacts = ref([]);
const loading = ref(false);
const search = ref("");
const typeFilter = ref("");
const statusFilter = ref("");
const total = ref(0);
const page = ref(1);
const pageSize = 10;

// Mapping nhãn và class phục vụ hiển thị giống hệt UI mẫu (Dùng font màu trơn)
const getContactTypeLabel = (val) => {
  const map = { customers: "Khách hàng", lead: "Tiềm năng", suppliers: "Nhà cung cấp", partners: "Đối tác" };
  return map[val] || val;
};

const getContactTypeClass = (val) => {
  const map = { customers: "t-type-customer", lead: "t-type-lead", suppliers: "t-type-supplier", partners: "t-type-partner" };
  return map[val] || "t-type-info";
};

const getStatusLabel = (val) => {
  const map = { new: "Mới", customers: "Khách hàng", active: "Hoạt động", inactive: "Ngừng hoạt động", serving: "Đang chăm sóc", trading: "Đang giao dịch" };
  return map[val] || val;
};

const getStatusClass = (val) => {
  const map = { new: "t-status-new", customers: "t-status-customer", active: "t-status-active", inactive: "t-status-inactive", serving: "t-status-serving", trading: "t-status-trading" };
  return map[val] || "t-status-info";
};

const loadContacts = async () => {
  loading.value = true;

  try {
    const res = await axios.get(
      "http://127.0.0.1:8000/api/contacts/",
      {
        params: {
          search: search.value,
          type: typeFilter.value,
          status: statusFilter.value,
        },
      }
    );

    contacts.value = res.data;
    total.value = res.data.length;
  } catch (error) {
    ElMessage.error("Không thể tải danh sách liên hệ");
  } finally {
    loading.value = false;
  }
};

const viewContact = (id) => router.push(`/contacts/${id}`);
const editContact = (id) => router.push(`/contacts/edit/${id}`);

const deleteContact = async (id) => {
  try {
    await axios.delete(`http://127.0.0.1:8000/api/contacts/${id}/`);
    ElMessage.success("Đã xóa liên hệ thành công");
    loadContacts();
  } catch (error) {
    console.error(error);
    ElMessage.error("Có lỗi xảy ra khi xóa liên hệ");
  }
};

const changePage = (currentPage) => {
  page.value = currentPage;
};

onMounted(() => {
  loadContacts();
});
</script>

<style scoped>
/* TOÀN BỘ KHUNG BAO NGOÀI */
.page-container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 24px;
  background-color: #f8fafc;
  font-family: 'Inter', sans-serif;
  color: #1e293b;
}

/* TIÊU ĐỀ TRANG CÓ BADGE SỐ 2 */
.page-header-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}
.header-title-group {
  display: flex;
  align-items: center;
  gap: 12px;
}
.step-badge {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background-color: #1e3a8a;
  color: #ffffff;
  font-weight: 700;
  font-size: 13px;
}
.page-header-row h2 {
  font-size: 20px;
  font-weight: 700;
  color: #0f172a;
  margin: 0;
}
.btn-create-contact {
  background-color: #2563eb !important;
  border-color: #2563eb !important;
  font-weight: 600;
  border-radius: 8px;
  padding: 10px 16px;
}

/* KHU VỰC THANH BỘ LỌC CHUẨN DESIGN */
.filter-wrapper-card {
  background-color: #ffffff;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 20px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
  border: 1px solid #f1f5f9;
}
.filter-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  align-items: center;
}
.search-col {
  flex: 1;
  min-width: 280px;
}
.filter-col {
  width: 170px;
}
.filter-actions-col {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-left: auto;
}

/* CUSTOM FILTER COMPONENT STYLE */
.custom-search-input :deep(.el-input__wrapper) {
  background-color: #f8fafc;
  border-radius: 8px;
  box-shadow: none;
  border: 1px solid #e2e8f0;
}
.search-icon {
  color: #94a3b8;
  font-size: 14px;
}
.custom-select :deep(.el-input__wrapper) {
  border-radius: 8px;
  background-color: #ffffff;
  border: 1px solid #e2e8f0;
  box-shadow: none;
}
.btn-advanced-filter {
  background-color: #ffffff;
  border: 1px solid #e2e8f0;
  color: #475569;
  font-weight: 500;
  font-size: 13px;
  padding: 8px 16px;
  border-radius: 8px;
  cursor: pointer;
  display: flex;
  align-items: center;
  height: 32px;
}
.btn-advanced-filter:hover {
  background-color: #f1f5f9;
}
.btn-search-trigger {
  border-radius: 8px;
  height: 32px;
  font-weight: 500;
}

/* KHUNG CARD CHỨA BẢNG DỮ LIỆU */
.table-container-card {
  background-color: #ffffff;
  border-radius: 12px;
  border: 1px solid #f1f5f9;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
  overflow: hidden;
}

/* STYLE CELL TABLE ĐỒNG BỘ */
:deep(.custom-table-header) {
  background-color: #f8fafc !important;
  color: #64748b !important;
  font-weight: 600 !important;
  font-size: 13px;
  height: 44px;
  border-bottom: 1px solid #edf2f7 !important;
}
:deep(.custom-table-row) {
  height: 52px;
}
.code-column-text {
  font-family: 'Courier New', Courier, monospace;
  font-weight: 600;
  color: #64748b;
}
.contact-name-text {
  font-weight: 600;
  color: #1e293b;
}
.phone-column-text, .email-column-text, .assignee-text {
  color: #334155;
  font-size: 13px;
}

/* CHỮ COLOR BADGES KHỚP HOÀN TOÀN MÀU DESIGN TRÊN ẢNH MẪU */
.custom-text-badge {
  font-weight: 600;
  font-size: 13px;
  display: inline-block;
}

/* MÀU CHO LOẠI LIÊN HỆ */
.t-type-customer { color: #16a34a; } /* Khách hàng màu xanh lá */
.t-type-lead { color: #9333ea; }     /* Tiềm năng màu tím */
.t-type-supplier { color: #ea580c; } /* Nhà cung cấp màu cam đỏ */
.t-type-partner { color: #dc2626; }  /* Đối tác màu đỏ */
.t-type-info { color: #64748b; }

/* MÀU CHO TRẠNG THÁI */
.t-status-new { color: #64748b; }       /* Mới - Xám nhạt */
.t-status-active { color: #16a34a; }    /* Hoạt động - Xanh lá */
.t-status-customer { color: #16a34a; }  /* Khách hàng - Xanh lá */
.t-status-inactive { color: #b91c1c; }  /* Ngừng hoạt động - Đỏ sẫm */
.t-status-serving { color: #059669; }   /* Đang chăm sóc - Xanh lục đậm */
.t-status-trading { color: #2563eb; }   /* Đang giao dịch - Xanh dương nhạt */
.t-status-info { color: #64748b; }

/* HÀNH ĐỘNG DÒNG */
.row-actions-group {
  display: flex;
  gap: 12px;
  justify-content: center;
}
.action-link-btn {
  font-weight: 600 !important;
  font-size: 13px !important;
}

/* FOOTER PHÂN TRANG CHUẨN DESIGN */
.pagination-container-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 24px;
  border-top: 1px solid #f1f5f9;
  background-color: #ffffff;
}
.pagination-summary-text {
  font-size: 13px;
  color: #64748b;
}
.custom-el-pagination :deep(.el-pager li) {
  border-radius: 6px;
  background-color: #f1f5f9;
  color: #475569;
  font-weight: 500;
}
.custom-el-pagination :deep(.el-pager li.is-active) {
  background-color: #2563eb !important;
  color: #ffffff !important;
  font-weight: 600;
}
</style>