<template>
  <aside class="sidebar">

    <div class="logo-container">
      <svg class="logo-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
        <path d="M2 19V5L12 13L22 5V19H17V11L12 15L7 11V19H2Z" fill="url(#logo-grad)"/>
        <defs>
          <linearGradient id="logo-grad" x1="2" y1="5" x2="22" y2="19" gradientUnits="userSpaceOnUse">
            <stop offset="0%" stop-color="#38bdf8" />
            <stop offset="100%" stop-color="#2563eb" />
          </linearGradient>
        </defs>
      </svg>
      <div class="logo-text">
        <div class="logo-title">MA-BIZ</div>
        <div class="logo-sub">All-in-One Business Management</div>
      </div>
    </div>

    <div class="menu-list">
      <router-link to="/dashboard" class="menu-item">
        <i class="icon-home"></i>
        <span class="menu-label">Tổng quan</span>
      </router-link>

      <div class="group-title">CORE</div>
      
      <router-link to="/contacts" class="menu-item">
        <i class="icon-user-group"></i>
        <span class="menu-label">Liên hệ</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-box"></i>
        <span class="menu-label">Sản phẩm / Dịch vụ</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-user"></i>
        <span class="menu-label">Nhân viên</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-folder"></i>
        <span class="menu-label">Tài liệu</span>
      </router-link>

      <div class="group-title">KINH DOANH</div>

      <router-link to="#" class="menu-item">
        <i class="icon-file-text"></i>
        <span class="menu-label">Báo giá</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-cart"></i>
        <span class="menu-label">Đơn hàng</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-megaphone"></i>
        <span class="menu-label">Marketing</span>
        <span class="badge">0</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-crm"></i>
        <span class="menu-label">CRM</span>
        <span class="badge">0</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-contract"></i>
        <span class="menu-label">Hợp đồng</span>
        <span class="badge">0</span>
      </router-link>

      <div class="group-title">VẬN HÀNH</div>

      <router-link to="#" class="menu-item">
        <i class="icon-warehouse"></i>
        <span class="menu-label">Kho</span>
        <span class="badge">0</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-task"></i>
        <span class="menu-label">Công việc</span>
        <span class="badge">0</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-project"></i>
        <span class="menu-label">Dự án</span>
        <span class="badge">0</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-doc-flow"></i>
        <span class="menu-label">Công văn</span>
        <span class="badge">0</span>
      </router-link>

      <div class="group-title">TÀI CHÍNH</div>

      <router-link to="#" class="menu-item">
        <i class="icon-finance"></i>
        <span class="menu-label">Thu - Chi</span>
        <span class="badge">0</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-accounting"></i>
        <span class="menu-label">Kế toán</span>
        <span class="badge">0</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-assets"></i>
        <span class="menu-label">Tài sản</span>
        <span class="badge">0</span>
      </router-link>

      <div class="group-title">NHÂN SỰ</div>

      <router-link to="#" class="menu-item">
        <i class="icon-clock"></i>
        <span class="menu-label">Chấm công</span>
        <span class="badge">0</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-leave"></i>
        <span class="menu-label">Nghỉ phép</span>
        <span class="badge">0</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-salary"></i>
        <span class="menu-label">Tính lương</span>
        <span class="badge">0</span>
      </router-link>

      <router-link to="#" class="menu-item">
        <i class="icon-insurance"></i>
        <span class="menu-label">Bảo hiểm</span>
        <span class="badge">0</span>
      </router-link>

      <div class="bottom-menu">
        <router-link to="#" class="menu-item">
          <i class="icon-report"></i>
          <span class="menu-label">Báo cáo</span>
        </router-link>

        <router-link to="#" class="menu-item">
          <i class="icon-settings"></i>
          <span class="menu-label">Cài đặt hệ thống</span>
        </router-link>
      </div>
    </div>

  </aside>
</template>

<style scoped>
/* Nhúng font giống trong ảnh (Inter hoặc Segoe UI) */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* Thanh cuộn ẩn đi hoặc làm mỏng chuẩn UI hiện đại */
.sidebar::-webkit-scrollbar {
  width: 5px;
}
.sidebar::-webkit-scrollbar-thumb {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
}

.sidebar {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  width: 240px;
  height: 100vh;
  overflow-y: auto;
  /* Màu nền xanh đậm tối chuẩn theo ảnh gốc */
  background-color: #002244; 
  background: linear-gradient(180deg, #011936 0%, #001e3d 50%, #002852 100%);
  color: #ffffff;
  padding: 20px 14px;
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
}

/* --- LOGO SECTION --- */
.logo-container {
  display: flex;
  align-items: center;
  gap: 12px;
  padding-left: 6px;
  margin-bottom: 24px;
}

.logo-icon {
  width: 32px;
  height: 32px;
  flex-shrink: 0;
}

.logo-text {
  display: flex;
  flex-direction: column;
}

.logo-title {
  font-size: 18px;
  font-weight: 700;
  letter-spacing: 0.5px;
  line-height: 1.2;
}

.logo-sub {
  font-size: 9.5px;
  color: #8da2bb;
  white-space: nowrap;
}

/* --- GROUP MODULE TITLE --- */
.group-title {
  font-size: 11px;
  font-weight: 600;
  color: #7b93b4;
  letter-spacing: 0.8px;
  margin-top: 18px;
  margin-bottom: 6px;
  padding-left: 8px;
  text-transform: uppercase;
}

/* --- MENU ITEMS --- */
.menu-list {
  display: flex;
  flex-direction: column;
}

.menu-item {
  display: flex;
  align-items: center;
  padding: 9px 10px;
  border-radius: 8px;
  color: #dae4f0;
  text-decoration: none;
  font-size: 13.5px;
  font-weight: 400;
  margin-bottom: 2px;
  transition: all 0.2s ease;
}

.menu-item:hover {
  background-color: rgba(255, 255, 255, 0.05);
  color: #ffffff;
}

/* .menu-item.router-link-active,
.menu-item.router-link-exact-active {
  background-color: #1e60ed;
  color: #ffffff;
  font-weight: 500;
} */

.menu-label {
  flex-grow: 1;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

/* --- BADGES (Số 0 phát sáng viền tím) --- */
.badge {
  font-size: 11px;
  font-weight: 600;
  color: #ffffff;
  background-color: #1a0b36; /* Nền tối hẳn */
  border: 1.5px solid #6320ee; /* Viền tím phát sáng như ảnh */
  width: 18px;
  height: 18px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 0 6px rgba(99, 32, 238, 0.6);
  margin-left: auto;
}

/* --- BOTTOM FIXES --- */
.bottom-menu {
  margin-top: auto; /* Đẩy cụm báo cáo & cài đặt xuống đáy */
  padding-top: 15px;
  border-top: 1px solid rgba(255, 255, 255, 0.08);
}

/* --- ICONS STYLING --- 
   (Sử dụng CSS Masking để tạo icon đơn sắc dạng mảnh, đồng bộ theo thiết kế gốc)
*/
.menu-item i {
  width: 16px;
  height: 16px;
  margin-right: 10px;
  background-color: currentColor; /* Tự động ăn theo màu chữ trắng/xám */
  display: inline-block;
  opacity: 0.85;
}

/* Tích hợp sẵn icon bằng SVG mask (Tránh lỗi vỡ emoji) */
.icon-home { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>') no-repeat center / contain; }
.icon-user-group { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>') no-repeat center / contain; }
.icon-box { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><polyline points="22 12 16 12 14 15 10 15 8 12 2 12"/><path d="M5.45 5.11L2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"/></svg>') no-repeat center / contain; }
.icon-user { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>') no-repeat center / contain; }
.icon-folder { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>') no-repeat center / contain; }
.icon-file-text { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>') no-repeat center / contain; }
.icon-cart { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><circle cx="9" cy="21" r="1"/><circle cx="20" cy="21" r="1"/><path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"/></svg>') no-repeat center / contain; }
.icon-megaphone { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M11 5L6 9H2v6h4l5 4V5z"/><path d="M23 9s-1 1.5-1 3 1 3 1 3"/><path d="M19 6c1.5 2 1.5 6 0 8"/></svg>') no-repeat center / contain; }
.icon-crm { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="8" cy="7" r="4"/><line x1="22" y1="9" x2="18" y2="13"/><line x1="18" y1="9" x2="22" y2="13"/></svg>') no-repeat center / contain; }
.icon-contract { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M16 13H8M16 17H8"/></svg>') no-repeat center / contain; }
.icon-warehouse { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2z"/></svg>') no-repeat center / contain; }
.icon-task { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>') no-repeat center / contain; }
.icon-project { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"/><line x1="9" y1="9" x2="15" y2="9"/><line x1="9" y1="13" x2="15" y2="13"/><line x1="9" y1="17" x2="13" y2="17"/></svg>') no-repeat center / contain; }
.icon-doc-flow { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22 6 12 13 2 6"/></svg>') no-repeat center / contain; }
.icon-finance { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>') no-repeat center / contain; }
.icon-accounting { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="6" x2="16" y2="6"/><line x1="16" y1="14" x2="16" y2="18"/><path d="M16 10h.01M12 10h.01M8 10h.01M12 14h.01M8 14h.01M12 18h.01M8 18h.01"/></svg>') no-repeat center / contain; }
.icon-assets { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M3 21h18M19 21v-8a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v8M9 21v-4a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v4M12 3l8 4v4H4V7l8-4z"/></svg>') no-repeat center / contain; }
.icon-clock { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>') no-repeat center / contain; }
.icon-leave { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M18 8h1a4 4 0 0 1 0 8h-1M2 8h16v9a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4V8z"/><line x1="6" y1="1" x2="6" y2="4"/><line x1="10" y1="1" x2="10" y2="4"/><line x1="14" y1="1" x2="14" y2="4"/></svg>') no-repeat center / contain; }
.icon-salary { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><rect x="2" y="5" width="20" height="14" rx="2"/><circle cx="12" cy="12" r="3"/><path d="M2 12h2M20 12h2"/></svg>') no-repeat center / contain; }
.icon-insurance { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>') no-repeat center / contain; }
.icon-report { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>') no-repeat center / contain; }
.icon-settings { mask: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>') no-repeat center / contain; }

</style>