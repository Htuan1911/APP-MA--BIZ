<template>
  <div class="page-container" v-loading="loading">
    <template v-if="contact">
      
      <div class="page-header-row">
        <div class="header-title-group">
          <span class="step-badge">4</span>
          <h2>Chi tiết Liên hệ</h2>
        </div>
        <div class="header-actions">
          <el-button @click="router.back()" class="btn-secondary">
            <i class="fa-solid fa-arrow-left mr-1"></i> Quay lại
          </el-button>
        </div>
      </div>

      <div class="overview-grid">
        
        <div class="contact-profile-card">
          <div class="profile-logo-wrapper">
            <svg class="building-svg" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
              <rect x="15" y="35" width="25" height="55" rx="2" fill="#93C5FD" />
              <rect x="35" y="15" width="35" height="75" rx="3" fill="#3B82F6" />
              <rect x="65" y="45" width="20" height="45" rx="2" fill="#1E40AF" />
              <rect x="20" y="45" width="6" height="8" rx="1" fill="white" fill-opacity="0.8" />
              <rect x="20" y="60" width="6" height="8" rx="1" fill="white" fill-opacity="0.8" />
              <rect x="20" y="75" width="6" height="8" rx="1" fill="white" fill-opacity="0.8" />
              <rect x="42" y="25" width="8" height="10" rx="1" fill="white" fill-opacity="0.8" />
              <rect x="56" y="25" width="8" height="10" rx="1" fill="white" fill-opacity="0.8" />
              <rect x="42" y="45" width="8" height="10" rx="1" fill="white" fill-opacity="0.8" />
              <rect x="56" y="45" width="8" height="10" rx="1" fill="white" fill-opacity="0.8" />
              <rect x="42" y="65" width="8" height="10" rx="1" fill="white" fill-opacity="0.8" />
              <rect x="56" y="65" width="8" height="10" rx="1" fill="white" fill-opacity="0.8" />
              <rect x="71" y="55" width="6" height="8" rx="1" fill="white" fill-opacity="0.8" />
              <rect x="71" y="70" width="6" height="8" rx="1" fill="white" fill-opacity="0.8" />
            </svg>
          </div>

          <div class="profile-info-wrapper">
            <div class="profile-header-meta">
              <div>
                <h3 class="contact-main-title">
                  {{ contact.company_name || contact.full_name || contact.code }}
                </h3>
                <div class="tag-container">
                  <span class="contact-code-text">{{ contact.code }}</span>
                  <span class="dot-separator"></span>
                  <el-tag :type="contactTypeTag(contact.contact_type)" size="small" effect="plain" class="custom-tag">
                    {{ contactTypeLabel(contact.contact_type) }}
                  </el-tag>
                  <span class="dot-separator"></span>
                  <el-tag :type="statusTag(contact.status)" size="small" effect="light" class="custom-tag">
                    {{ statusLabel(contact.status) }}
                  </el-tag>
                </div>
              </div>

              <div class="action-buttons">
                <el-button type="primary" @click="router.push(`/contacts/edit/${route.params.id}`)" class="btn-edit">
                  <i class="fa-solid fa-pen text-[10px] mr-1"></i> Sửa
                </el-button>
                <el-dropdown trigger="click">
                  <el-button class="btn-dropdown">
                    Tạo <i class="fa-solid fa-chevron-down text-[8px] ml-1"></i>
                  </el-button>
                  <template #dropdown>
                    <el-dropdown-menu>
                      <el-dropdown-item>Tạo Báo giá</el-dropdown-item>
                      <el-dropdown-item>Tạo Đơn hàng</el-dropdown-item>
                      <el-dropdown-item>Tạo Hợp đồng</el-dropdown-item>
                    </el-dropdown-menu>
                  </template>
                </el-dropdown>
                <el-button class="btn-more">
                  <i class="fa-solid fa-ellipsis"></i>
                </el-button>
              </div>
            </div>

            <div class="quick-info-grid">
              <div class="info-item"><span class="info-label">MST:</span><span class="info-value font-mono">{{ contact.tax_code || '—' }}</span></div>
              <div class="info-item"><span class="info-label">Điện thoại:</span><a :href="`tel:${contact.phone}`" class="info-link">{{ contact.phone || '—' }}</a></div>
              <div class="info-item"><span class="info-label">Email:</span><a :href="`mailto:${contact.email}`" class="info-link">{{ contact.email || '—' }}</a></div>
              <div class="info-item"><span class="info-label">Website:</span><a :href="contact.website" target="_blank" class="info-link">{{ contact.website || '—' }}</a></div>
              <div class="info-item full-width"><span class="info-label">Địa chỉ:</span><span class="info-value">{{ contact.address ? `${contact.address}, ${contact.province || ''}` : '—' }}</span></div>
              <div class="info-item full-width flex-center">
                <span class="info-label">Phụ trách:</span>
                <span class="info-value manager-value">
                  <div class="avatar-placeholder">{{ (contact.assigned_user_id ?? 'M').toString().charAt(0).toUpperCase() }}</div>
                  User ID: {{ contact.assigned_user_id ?? '—' }}
                </span>
              </div>
            </div>
          </div>
        </div>

        <div class="transaction-summary-card">
          <h4 class="card-section-title">Tổng quan giao dịch</h4>
          <div class="transaction-metrics-grid">
            <div class="metric-box border-r">
              <p class="metric-label">Báo giá</p>
              <h5 class="metric-value">8</h5>
              <p class="metric-sub text-slate-400">120.000.000 đ</p>
            </div>
            <div class="metric-box border-r px-2">
              <p class="metric-label">Đơn hàng</p>
              <h5 class="metric-value">5</h5>
              <p class="metric-sub text-slate-400">320.000.000 đ</p>
            </div>
            <div class="metric-box pl-2">
              <p class="metric-label">Hợp đồng</p>
              <h5 class="metric-value">2</h5>
              <p class="metric-sub text-slate-400">250.000.000 đ</p>
            </div>
            <div class="metric-box border-r border-t pt-2">
              <p class="metric-label">Phải thu</p>
              <h5 class="metric-value-money text-amber-600">120M đ</h5>
            </div>
            <div class="metric-box border-r border-t px-2 pt-2">
              <p class="metric-label">Doanh số</p>
              <h5 class="metric-value-money text-emerald-600">320M đ</h5>
            </div>
            <div class="metric-box border-t pl-2 pt-2">
              <p class="metric-label">Giao dịch cuối</p>
              <h5 class="metric-value-date">{{ formatDate(contact.updated_at).split(' ')[0] }}</h5>
            </div>
          </div>
        </div>

      </div>

      <div class="tabs-navigation-wrapper">
        <div 
          v-for="tab in tabs" 
          :key="tab.id"
          @click="activeTab = tab.id"
          :class="['tab-nav-item', activeTab === tab.id ? 'active' : '']"
        >
          {{ tab.name }}
        </div>
      </div>

      <div v-if="activeTab === 'tong-quan'" class="tabs-content-grid">
        
        <div class="detail-block-card">
          <h4 class="block-card-title">Thông tin chung</h4>
          <div class="meta-list-rows">
            <div class="meta-row"><span class="meta-label">Loại liên hệ</span><span class="meta-val font-semibold">{{ contactTypeLabel(contact.contact_type) }}</span></div>
            <div class="meta-row"><span class="meta-label">Phân loại cụ thể</span><span class="meta-val">{{ contact.contact_type1 === 'organization' ? 'Tổ chức' : 'Cá nhân' }}</span></div>
            <div class="meta-row"><span class="meta-label">Mã số thuế</span><span class="meta-val font-mono">{{ contact.tax_code || '—' }}</span></div>
            <div class="meta-row"><span class="meta-label">Ngành nghề</span><span class="meta-val">{{ contact.industry || '—' }}</span></div>
            <div class="meta-row"><span class="meta-label">Ngày sinh / Thành lập</span><span class="meta-val">{{ contact.birthday || '—' }}</span></div>
            <div class="meta-row"><span class="meta-label">Người quản lý (ID)</span><span class="meta-val font-medium text-slate-800">{{ contact.assigned_user_id ?? '—' }}</span></div>
          </div>
        </div>

        <div class="detail-block-card">
          <h4 class="block-card-title">Địa chỉ</h4>
          <div class="meta-list-rows">
            <div class="meta-row-stack"><span class="meta-label-stack">Địa chỉ chi tiết</span><span class="meta-val-stack">{{ contact.address || '—' }}</span></div>
            <div class="meta-row-stack"><span class="meta-label-stack">Tỉnh / Thành phố</span><span class="meta-val-stack">{{ contact.province || '—' }}</span></div>
            <div class="meta-row-stack"><span class="meta-label-stack">Nguồn liên hệ (ID)</span><span class="meta-val-stack font-mono text-blue-600">{{ contact.source_id ?? '—' }}</span></div>
            <div class="meta-row-stack"><span class="meta-label-stack">Chiến dịch Marketing</span><span class="meta-val-stack">{{ contact.campaign || '—' }}</span></div>
          </div>
        </div>

        <div class="detail-block-card flex-between-column">
          <div>
            <div class="flex-row-space-between mb-4">
              <h4 class="block-card-title-no-margin">Ghi chú nhanh</h4>
              <button class="add-note-btn"><i class="fa-solid fa-plus"></i> Thêm</button>
            </div>
            <div class="notes-content-box">
              {{ contact.notes || 'Không có ghi chú nào dành cho liên hệ này.' }}
            </div>
          </div>
          <div class="system-time-stamp-footer">
            <div><i class="fa-regular fa-clock mr-1"></i> Tạo lúc: {{ formatDate(contact.created_at) }}</div>
            <div><i class="fa-solid fa-pen-to-square mr-1"></i> Cập nhật: {{ formatDate(contact.updated_at) }}</div>
          </div>
        </div>

      </div>


      <div v-else-if="activeTab === 'nguoi-lien-he'" class="contact-person-tab">
        <div class="table-header">
          <h4>Người liên hệ</h4>

          <el-button type="primary" @click="openCreatePerson">
              <i class="fa-solid fa-plus mr-1"></i>
              Thêm người liên hệ
          </el-button>
        </div>

        <el-table
          :data="contactPersons"
          stripe
          border
          style="width:100%"
        >
          <el-table-column
            prop="full_name"
            label="Họ và tên"
            min-width="180"
          />

          <el-table-column
            prop="position"
            label="Chức vụ"
            min-width="150"
          />

          <el-table-column
            prop="phone"
            label="Điện thoại"
            min-width="130"
          />

          <el-table-column
            prop="email"
            label="Email"
            min-width="220"
          />

          <el-table-column
            prop="birthday"
            label="Ngày sinh"
            width="120"
          />

          <el-table-column
            prop="notes"
            label="Ghi chú"
            min-width="200"
          />

          <el-table-column
            label="Thao tác"
            width="120"
            fixed="right"
          >
            <template #default="{ row }">
              <el-button
                link
                type="primary"
                @click="editPerson(row)"
              >
                <i class="fa-solid fa-pen"></i>
              </el-button>

              <el-button
                link
                type="danger"
                @click="deletePerson(row.id)"
              >
                <i class="fa-solid fa-trash"></i>
              </el-button>
            </template>
          </el-table-column>
        </el-table>

        <el-dialog
            v-model="personDialogVisible"
            :title="isEditPerson ? 'Cập nhật người liên hệ' : 'Thêm người liên hệ'"
            width="600px"
          >
            <el-form
              :model="personForm"
              label-width="120px"
            >
              <el-form-item label="Họ và tên">
                <el-input v-model="personForm.full_name" />
              </el-form-item>

              <el-form-item label="Chức vụ">
                <el-input v-model="personForm.position" />
              </el-form-item>

              <el-form-item label="Điện thoại">
                <el-input v-model="personForm.phone" />
              </el-form-item>

              <el-form-item label="Email">
                <el-input v-model="personForm.email" />
              </el-form-item>

              <el-form-item label="Ngày sinh">
                <el-date-picker
                  v-model="personForm.birthday"
                  type="date"
                  style="width:100%"
                  value-format="YYYY-MM-DD"
                />
              </el-form-item>

              <el-form-item label="Ghi chú">
                <el-input
                  v-model="personForm.notes"
                  type="textarea"
                  :rows="3"
                />
              </el-form-item>
            </el-form>

            <template #footer>
              <el-button @click="personDialogVisible = false">
                Hủy
              </el-button>

              <el-button
                type="primary"
                @click="savePerson"
              >
                Lưu
              </el-button>
            </template>
          </el-dialog>
      </div>


    <div v-else-if="activeTab === 'hoat-dong'" class="activity-wrapper">
      <!-- Header -->
      <div class="activity-header">
        <div class="activity-filters">

        <div class="filter-col">
          <el-select
            v-model="filterType"
            placeholder="Tất cả hoạt động"
            class="custom-select"
            clearable
          >
            <el-option label="Tất cả hoạt động" value="" />
            <el-option label="Gọi điện" value="call" />
            <el-option label="Gặp mặt / Demo" value="meeting" />
            <el-option label="Email" value="email" />
            <el-option label="Cơ hội" value="opportunity" />
            <el-option label="Công việc" value="task" />
          </el-select>
        </div>

        <div class="filter-col">
          <el-select
            v-model="filterStatus"
            placeholder="Tất cả trạng thái"
            class="custom-select"
            clearable
          >
            <el-option label="Tất cả trạng thái" value="" />
            <el-option label="Đã hoàn thành" value="completed" />
            <el-option label="Đang xử lý" value="pending" />
            <el-option label="Đã hủy" value="cancelled" />
          </el-select>
        </div>

      </div>

        <el-button
          type="primary"
          @click="openCreateActivity"
        >
          <i class="fa-solid fa-plus mr-1"></i>
          Thêm hoạt động
        </el-button>
      </div>

      <!-- Timeline -->
      <div class="activity-list">

        <div
          v-for="item in activities"
          :key="item.id"
          class="activity-item"
        >
          <!-- Date -->
          <div class="activity-date">
            <div>{{ item.activity_date }}</div>
            <small>{{ item.activity_time }}</small>
          </div>

          <!-- Icon -->
          <div class="activity-icon">
            <i
              v-if="item.activity_type === 'call'"
              class="fa-solid fa-phone"
            ></i>

            <i
              v-else-if="item.activity_type === 'meeting'"
              class="fa-solid fa-users"
            ></i>

            <i
              v-else-if="item.activity_type === 'email'"
              class="fa-solid fa-envelope"
            ></i>

            <i
              v-else
              class="fa-solid fa-briefcase"
            ></i>
          </div>

          <!-- Tiêu đề -->
          <div class="activity-content">
            <h4>{{ item.title }}</h4>

            <p class="employee">
              {{ item.employee_name }}
            </p>
          </div>

          <!-- Mô tả -->
          <div class="activity-description">
            {{ item.description }}
          </div>

          <!-- Trạng thái -->
          <div class="activity-status">
            <el-tag
              v-if="item.status === 'completed'"
              type="success"
              round
            >
              Đã hoàn thành
            </el-tag>

            <el-tag
              v-else-if="item.status === 'pending'"
              type="warning"
              round
            >
              Đang xử lý
            </el-tag>

            <el-tag
              v-else
              type="danger"
              round
            >
              Đã hủy
            </el-tag>
          </div>

          <!-- Actions -->
          <div class="activity-actions">
            <el-button
              link
              type="primary"
              @click="editActivity(item)"
            >
              <i class="fa-solid fa-pen"></i>
            </el-button>

            <el-button
              link
              type="danger"
              @click="deleteActivity(item.id)"
            >
              <i class="fa-solid fa-trash"></i>
            </el-button>
          </div>
        </div>

      </div>
      <el-dialog
        v-model="activityDialogVisible"
        :title="isEditActivity ? 'Sửa hoạt động' : 'Thêm hoạt động'"
        width="700px"
      >

        <el-form
          :model="activityForm"
          label-position="top"
        >

          <el-row :gutter="20">

            <el-col :span="12">
              <el-form-item label="Loại hoạt động">
                <el-select
                  v-model="activityForm.activity_type"
                  style="width:100%"
                >
                  <el-option label="Gọi điện" value="call" />
                  <el-option label="Gặp mặt / Demo" value="meeting" />
                  <el-option label="Email" value="email" />
                  <el-option label="Cơ hội" value="opportunity" />
                  <el-option label="Công việc" value="task" />
                </el-select>
              </el-form-item>
            </el-col>

            <el-col :span="12">
              <el-form-item label="Trạng thái">
                <el-select
                  v-model="activityForm.status"
                  style="width:100%"
                >
                  <el-option
                    label="Đã hoàn thành"
                    value="completed"
                  />
                  <el-option
                    label="Đang xử lý"
                    value="pending"
                  />
                  <el-option
                    label="Đã hủy"
                    value="cancelled"
                  />
                </el-select>
              </el-form-item>
            </el-col>

          </el-row>

          <el-form-item label="Tiêu đề">
            <el-input
              v-model="activityForm.title"
            />
          </el-form-item>

          <el-form-item label="Nhân viên phụ trách">
            <el-input
              v-model="activityForm.employee_name"
            />
          </el-form-item>

          <el-form-item label="Nội dung">
            <el-input
              type="textarea"
              :rows="4"
              v-model="activityForm.description"
            />
          </el-form-item>

          <el-row :gutter="20">

            <el-col :span="12">
              <el-form-item label="Ngày">
                <el-date-picker
                  v-model="activityForm.activity_date"
                  type="date"
                  value-format="YYYY-MM-DD"
                  style="width:100%"
                />
              </el-form-item>
            </el-col>

            <el-col :span="12">
              <el-form-item label="Giờ">
                <el-time-picker
                  v-model="activityForm.activity_time"
                  value-format="HH:mm:ss"
                  style="width:100%"
                />
              </el-form-item>
            </el-col>

          </el-row>

        </el-form>

        <template #footer>

          <el-button
            @click="activityDialogVisible = false"
          >
            Hủy
          </el-button>

          <el-button
            type="primary"
            @click="saveActivity"
          >
            {{ isEditActivity ? 'Cập nhật' : 'Lưu' }}
          </el-button>

        </template>

      </el-dialog>

    </div>

      <div v-else class="empty-tab-state-card">
        <div class="empty-icon-box">
          <i class="fa-solid fa-folder-open"></i>
        </div>
        <h5>Không có dữ liệu</h5>
        <p>Phân hệ dữ liệu này đang được đồng bộ hóa từ máy chủ CRM.</p>
      </div>

    </template>
  </div>
</template>

<script setup>
  import axios from "axios";
  import { ElMessage, ElMessageBox } from "element-plus";
  import { useRouter, useRoute } from "vue-router";
  import { ref, onMounted, watch } from 'vue'

  const router = useRouter();
  const route = useRoute();

  const loading = ref(false);
  const contact = ref(null);

  const contactPersons = ref([]);
  const personDialogVisible = ref(false);
  const isEditPerson = ref(false);
  const editingPersonId = ref(null);

  const activityDialogVisible = ref(false);
  const isEditActivity = ref(false);

  const personForm = ref({
    contact: null,
    full_name: '',
    position: '',
    phone: '',
    email: '',
    birthday: '',
    notes: ''
  });

  const activityForm = ref({
    id: null,
    contact: route.params.id,
    activity_type: 'call',
    title: '',
    description: '',
    employee_name: '',
    activity_date: '',
    activity_time: '',
    status: 'pending'
  });

  const openCreatePerson = () => {
    isEditPerson.value = false;
    editingPersonId.value = null;

    personForm.value = {
      contact: route.params.id,
      full_name: '',
      position: '',
      phone: '',
      email: '',
      birthday: '',
      notes: ''
    };

    personDialogVisible.value = true;
  };

  // Quản lý trạng thái các Tab điều hướng giống thiết kế mẫu
  const activeTab = ref('tong-quan');
  const tabs = ref([
    { id: 'tong-quan', name: 'Tổng quan' },
    { id: 'nguoi-lien-he', name: 'Người liên hệ' },
    { id: 'hoat-dong', name: 'Hoạt động' },
    { id: 'marketing', name: 'Marketing' },
    { id: 'co-hoi', name: 'Cơ hội (CRM)' },
    { id: 'bao-gia', name: 'Báo giá' },
    { id: 'don-hang', name: 'Đơn hàng' },
    { id: 'hop-dong', name: 'Hợp đồng' },
    { id: 'cong-no', name: 'Công nợ' },
    { id: 'tai-lieu', name: 'Tài liệu' }
  ]);

  const contactTypeLabels = {
    customers: "Khách hàng",
    lead: "Tiềm năng",
    suppliers: "Nhà cung cấp",
    partners: "Đối tác",
  };

  const contactTypeTags = {
    customers: "success",
    lead: "warning",
    suppliers: "info",
    partners: "primary",
  };

  const statusLabels = {
    new: "Mới",
    customers: "Khách hàng",
    active: "Đang hoạt động",
    inactive: "Ngừng hoạt động",
    serving: "Đang chăm sóc",
    trading: "Đang giao dịch",
  };

  const statusTags = {
    new: "info",
    customers: "success",
    active: "success",
    inactive: "danger",
    serving: "warning",
    trading: "primary",
  };

  const contactTypeLabel = (val) => contactTypeLabels[val] || val;
  const contactTypeTag = (val) => contactTypeTags[val] || "info";
  const statusLabel = (val) => statusLabels[val] || val;
  const statusTag = (val) => statusTags[val] || "info";


  const filterType = ref('')
  const filterStatus = ref('')

  const formatDate = (val) => {
    if (!val) return "—";
    return new Date(val).toLocaleString("vi-VN");
  };

  const loadContact = async () => {
    loading.value = true;
    try {
      const res = await axios.get(
        `http://127.0.0.1:8000/api/contacts/${route.params.id}/`
      );
      contact.value = res.data;
    } catch (error) {
      console.error(error);
      ElMessage.error("Không tải được dữ liệu liên hệ");
    } finally {
      loading.value = false;
    }
  };

  onMounted(() => {
    loadContact();
    loadContactPersons();
    loadActivities();
  });


  const loadContactPersons = async () => {
    try {
      const res = await axios.get(
        `http://127.0.0.1:8000/api/contacts/${route.params.id}/persons/`
      );

      contactPersons.value = res.data;
    } catch (error) {
      console.error(error);
    }
  };

  onMounted(() => {
    loadContact();
    loadContactPersons();
  });

  const deletePerson = async (id) => {
    try {
      await ElMessageBox.confirm(
        "Bạn có chắc chắn muốn xóa người liên hệ này không?",
        "Xác nhận xóa",
        {
          confirmButtonText: "Xóa",
          cancelButtonText: "Hủy",
          type: "warning",
        }
      );

      await axios.delete(
        `http://127.0.0.1:8000/api/contact-persons/${id}/`
      );

      ElMessage.success("Xóa thành công");

      await loadContactPersons();

    } catch (error) {

      // Người dùng bấm Hủy
      if (error === 'cancel' || error === 'close') {
        return;
      }

      ElMessage.error("Không thể xóa");
    }
  };

  const editPerson = (row) => {
    isEditPerson.value = true;
    editingPersonId.value = row.id;

    personForm.value = {
      contact: row.contact,
      full_name: row.full_name,
      position: row.position,
      phone: row.phone,
      email: row.email,
      birthday: row.birthday,
      notes: row.notes
    };

    personDialogVisible.value = true;
  };

  const savePerson = async () => {
    try {

      if (isEditPerson.value) {

        await axios.put(
          `http://127.0.0.1:8000/api/contact-persons/${editingPersonId.value}/`,
          personForm.value
        );

        ElMessage.success('Cập nhật người liên hệ thành công');

      } else {

        await axios.post(
          'http://127.0.0.1:8000/api/contact-persons/',
          personForm.value
        );

        ElMessage.success('Thêm người liên hệ thành công');
      }

      personDialogVisible.value = false;

      await loadContactPersons();

    } catch (error) {
      console.error(error);
      ElMessage.error('Không thể lưu dữ liệu');
    }
  };

  const openCreateActivity = () => {
    isEditActivity.value = false;

    activityForm.value = {
      id: null,
      contact: route.params.id,
      activity_type: 'call',
      title: '',
      description: '',
      employee_name: '',
      activity_date: '',
      activity_time: '',
      status: 'pending'
    };

    activityDialogVisible.value = true;
  };

  const editActivity = (row) => {
    isEditActivity.value = true;

    activityForm.value = {
      ...row
    };

    activityDialogVisible.value = true;
  };

  const saveActivity = async () => {
    try {

      if (isEditActivity.value) {

        await axios.put(
          `http://127.0.0.1:8000/api/activities/${activityForm.value.id}/`,
          activityForm.value
        );

        ElMessage.success('Cập nhật hoạt động thành công');

      } else {

        await axios.post(
          'http://127.0.0.1:8000/api/activities/',
          activityForm.value
        );

        ElMessage.success('Thêm hoạt động thành công');
      }

      activityDialogVisible.value = false;

      loadActivities();

    } catch (error) {
      console.error(error);

      ElMessage.error(
        isEditActivity.value
          ? 'Không thể cập nhật'
          : 'Không thể thêm'
      );
    }
  };

  const deleteActivity = async (id) => {
    try {

      await ElMessageBox.confirm(
        'Bạn có chắc chắn muốn xóa hoạt động này?',
        'Xác nhận xóa',
        {
          confirmButtonText: 'Xóa',
          cancelButtonText: 'Hủy',
          type: 'warning'
        }
      );

      await axios.delete(
        `http://127.0.0.1:8000/api/activities/${id}/`
      );

      ElMessage.success('Xóa thành công');

      loadActivities();

    } catch (error) {

      if (error !== 'cancel') {
        ElMessage.error('Không thể xóa');
      }

    }
  };

  const activities = ref([]);

  const loadActivities = async () => {
    try {

      const params = {}

      if (filterType.value) {
        params.activity_type = filterType.value
      }

      if (filterStatus.value) {
        params.status = filterStatus.value
      }

      const res = await axios.get(
        `http://127.0.0.1:8000/api/contacts/${route.params.id}/activities/`,
        {
          params
        }
      )

      activities.value = res.data

    } catch (error) {
      console.error(error)
    }
  };

  watch(
    [filterType, filterStatus],
    () => {
      loadActivities()
    }
  )
</script>

<style scoped>
/* KHUNG GIAO DIỆN CHÍNH (Đồng bộ mẫu CSS Dashboard cao cấp) */
.page-container {
  max-width: 1280px;
  margin: 0 auto;
  padding: 24px;
  background-color: #f8fafc;
  font-family: 'Inter', sans-serif;
  color: #1e293b;
}

/* HEADER ROW */
.page-header-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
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
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background-color: #2563eb;
  color: #ffffff;
  font-weight: 600;
  font-size: 14px;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
}
.page-header-row h2 {
  font-size: 22px;
  font-weight: 700;
  color: #0f172a;
  margin: 0;
}
.btn-secondary {
  border-radius: 8px;
  font-weight: 500;
  border-color: #e2e8f0;
}

/* OVERVIEW LAYOUT GRID */
.overview-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
  margin-bottom: 24px;
}
@media (min-width: 1024px) {
  .overview-grid {
    grid-template-columns: repeat(12, minmax(0, 1fr));
  }
}

/* CARD TRÁI PROFILE */
.contact-profile-card {
  background-color: #ffffff;
  padding: 24px;
  border-radius: 12px;
  border: 1px solid #f1f5f9;
  box-shadow: 0 1px 3px rgba(0,0,0,0.02);
  display: flex;
  flex-direction: column;
  gap: 24px;
}
@media (min-width: 640px) {
  .contact-profile-card {
    flex-direction: row;
  }
}
@media (min-width: 1024px) {
  .contact-profile-card {
    grid-column: span 7 / span 7;
  }
}

.profile-logo-wrapper {
  width: 112px;
  height: 112px;
  border-radius: 12px;
  background: linear-gradient(135deg, #eff6ff 0%, #e0e7ff 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid #dbeafe;
  flex-shrink: 0;
}
.building-svg {
  width: 64px;
  height: 64px;
}

.profile-info-wrapper {
  flex-grow: 1;
}
.profile-header-meta {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
  border-bottom: 1px solid #f1f5f9;
  padding-bottom: 16px;
}
@media (min-width: 640px) {
  .profile-header-meta {
    flex-direction: row;
    align-items: flex-start;
  }
}

.contact-main-title {
  font-size: 20px;
  font-weight: 700;
  color: #0f172a;
  margin: 0 0 6px 0;
  line-height: 1.25;
}
.tag-container {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
}
.contact-code-text {
  font-family: monospace;
  font-size: 12px;
  color: #94a3b8;
}
.dot-separator {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background-color: #cbd5e1;
}
.custom-tag {
  font-weight: 600;
  font-size: 10px;
  text-transform: uppercase;
  border-radius: 6px;
}

/* KHỐI NÚT ACTION */
.action-buttons {
  display: flex;
  align-items: center;
  gap: 8px;
}
.btn-edit {
  background-color: #2563eb !important;
  border-color: #2563eb !important;
  color: white !important;
  font-weight: 600;
  font-size: 12px;
  padding: 8px 14px;
  border-radius: 8px;
}
.btn-dropdown, .btn-more {
  background-color: #f1f5f9 !important;
  border: 1px solid #e2e8f0 !important;
  color: #475569 !important;
  font-weight: 600;
  font-size: 12px;
  padding: 8px 12px;
  border-radius: 8px;
}

/* QUICK INFO GRID */
.quick-info-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 8px;
  margin-top: 16px;
}
@media (min-width: 480px) {
  .quick-info-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
.info-item {
  display: flex;
  font-size: 13px;
}
.info-item.full-width {
  grid-column: span 1 / span 1;
}
@media (min-width: 480px) {
  .info-item.full-width {
    grid-column: span 2 / span 2;
  }
}
.info-label {
  color: #94a3b8;
  width: 84px;
  flex-shrink: 0;
}
.info-value {
  color: #334155;
  font-weight: 500;
}
.info-link {
  color: #2563eb;
  font-weight: 500;
  text-decoration: none;
}
.info-link:hover {
  text-decoration: underline;
}
.flex-center {
  align-items: center;
}
.manager-value {
  display: flex;
  align-items: center;
  gap: 6px;
  font-weight: 600;
}
.avatar-placeholder {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background-color: #3b82f6;
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 10px;
}

/* CARD PHẢI TRANSACTION SUMMARY */
.transaction-summary-card {
  background-color: #ffffff;
  padding: 24px;
  border-radius: 12px;
  border: 1px solid #f1f5f9;
  box-shadow: 0 1px 3px rgba(0,0,0,0.02);
  display: flex;
  flex-direction: column;
}
@media (min-width: 1024px) {
  .transaction-summary-card {
    grid-column: span 5 / span 5;
  }
}
.card-section-title {
  text-transform: uppercase;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.05em;
  color: #94a3b8;
  margin: 0 0 16px 0;
}

.transaction-metrics-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px 8px;
  height: 100%;
}
.metric-box {
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.border-r {
  border-right: 1px solid #f1f5f9;
}
.border-t {
  border-top: 1px solid #f8fafc;
}
.metric-label {
  font-size: 11px;
  font-weight: 500;
  color: #64748b;
  margin: 0 0 4px 0;
}
.metric-value {
  font-size: 20px;
  font-weight: 700;
  color: #0f172a;
  margin: 0;
  line-height: 1.1;
}
.metric-value-money {
  font-size: 14px;
  font-weight: 700;
  margin: 0;
}
.metric-value-date {
  font-size: 13px;
  font-weight: 700;
  color: #334155;
  margin: 0;
}
.metric-sub {
  font-size: 10px;
  margin: 2px 0 0 0;
}

/* NAVIGATION TABS BAR */
.tabs-navigation-wrapper {
  display: flex;
  gap: 24px;
  border-bottom: 1px solid #e2e8f0;
  overflow-x: auto;
  margin-top: 24px;
  margin-bottom: 24px;
}
.tabs-navigation-wrapper::-webkit-scrollbar {
  display: none;
}
.tab-nav-item {
  padding: 12px 4px;
  font-size: 14px;
  font-weight: 500;
  color: #64748b;
  cursor: pointer;
  white-space: nowrap;
  border-bottom: 2px solid transparent;
  transition: all 0.2s ease;
}
.tab-nav-item:hover {
  color: #334155;
  border-bottom-color: #cbd5e1;
}
.tab-nav-item.active {
  color: #2563eb;
  font-weight: 600;
  border-bottom-color: #2563eb;
}

/* TABS DETAIL BLOCKS GRID */
.tabs-content-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
}
@media (min-width: 1024px) {
  .tabs-content-grid {
    grid-template-columns: repeat(12, minmax(0, 1fr));
  }
}

.detail-block-card {
  background-color: #ffffff;
  padding: 24px;
  border-radius: 12px;
  border: 1px solid #f1f5f9;
  box-shadow: 0 1px 3px rgba(0,0,0,0.02);
}
@media (min-width: 1024px) {
  .detail-block-card:nth-child(1) { grid-column: span 5 / span 5; }
  .detail-block-card:nth-child(2) { grid-column: span 4 / span 4; }
  .detail-block-card:nth-child(3) { grid-column: span 3 / span 3; }
}

.block-card-title {
  font-size: 14px;
  font-weight: 700;
  color: #0f172a;
  margin: 0 0 16px 0;
  padding-bottom: 8px;
  border-bottom: 1px solid #f8fafc;
}
.block-card-title-no-margin {
  font-size: 14px;
  font-weight: 700;
  color: #0f172a;
  margin: 0;
}

/* LIST ROWS VIEW */
.meta-list-rows {
  display: flex;
  flex-direction: column;
  gap: 14px;
}
.meta-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 13px;
}
.meta-label {
  color: #64748b;
}
.meta-val {
  color: #1e293b;
  text-align: right;
}

/* STACK VIEWS FOR MIDDLE BLOCK */
.meta-list-rows {
  display: flex;
  flex-direction: column;
  gap: 14px;
}
.meta-row-stack {
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.meta-label-stack {
  font-size: 12px;
  color: #94a3b8;
}
.meta-val-stack {
  font-size: 13px;
  font-weight: 500;
  color: #1e293b;
}

/* GHI CHÚ NHANH BLOCK */
.flex-between-column {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.flex-row-space-between {
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.add-note-btn {
  background: none;
  border: none;
  color: #2563eb;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
}
.add-note-btn:hover {
  text-decoration: underline;
}
.notes-content-box {
  background-color: #f8fafc;
  padding: 12px;
  border-radius: 8px;
  border: 1px solid #f1f5f9;
  font-size: 13px;
  line-height: 1.6;
  color: #475569;
  white-space: pre-wrap;
}
.system-time-stamp-footer {
  margin-top: 16px;
  font-size: 10px;
  color: #94a3b8;
  display: flex;
  flex-direction: column;
  gap: 4px;
  text-align: right;
}

/* EMPTY TAB STATE */
.empty-tab-state-card {
  background-color: #ffffff;
  padding: 48px;
  border-radius: 12px;
  border: 1px solid #f1f5f9;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}
.empty-icon-box {
  width: 56px;
  height: 56px;
  background-color: #f8fafc;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  color: #94a3b8;
  margin-bottom: 12px;
}
.empty-tab-state-card h5 {
  font-size: 15px;
  font-weight: 600;
  color: #334155;
  margin: 0 0 4px 0;
}
.empty-tab-state-card p {
  font-size: 12px;
  color: #94a3b8;
  margin: 0;
}

.contact-person-tab {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  border: 1px solid #e5e7eb;
}

.table-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.table-header h4 {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
}

/* Hoạt động Tab CSS */
.activity-wrapper{
  background:#fff;
  padding:20px;
  border-radius:12px;
}

.activity-header{
  display:flex;
  justify-content:space-between;
  align-items:center;
  margin-bottom:24px;
}

.activity-filters {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
}

.filter-col {
  min-width: 220px;
}

.custom-select {
  width: 100%;
}

.activity-list{
  display:flex;
  flex-direction:column;
}

.activity-item {
  display: flex;
  align-items: center;
  gap: 24px;
  padding: 18px 0;
  border-bottom: 1px solid #f1f1f1;
}

.activity-content {
  width: 220px;
}

.activity-content h4 {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
}

.employee {
  margin-top: 6px;
  color: #666;
  font-size: 14px;
}

.activity-description {
  flex: 1;
  color: #444;
  font-size: 14px;
}

.activity-status {
  width: 150px;
  text-align: right;
}

.activity-actions {
  width: 80px;
  text-align: right;
}
</style>