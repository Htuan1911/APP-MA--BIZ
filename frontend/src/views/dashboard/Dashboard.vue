<template>
  <div class="crm-dashboard-container">
    <header class="crm-header">
      <div class="header-title">
        <h1>Sơ đồ tổng thể hệ thống MA-BIZ</h1>
        <p class="subtitle">Quản trị doanh nghiệp toàn diện trên một nền tảng</p>
      </div>
      <div class="header-actions">
        <button class="action-btn"><i class="fas fa-search"></i></button>
        <div class="relative-badge">
          <button class="action-btn"><i class="fas fa-bell"></i></button>
          <span class="badge">12</span>
        </div>
        <button class="action-btn"><i class="fas fa-th"></i></button>
        <div class="user-profile">
          <div class="avatar">AD</div>
          <div class="user-info">
            <div class="username">Admin <i class="fas fa-chevron-down"></i></div>
            <div class="role">Giám đốc</div>
          </div>
        </div>
      </div>
    </header>

    <div class="main-layout">
      
      <div class="main-content-column">
        
        <section class="crm-section section-core">
          <div class="section-title-wrapper">
            <h2 class="section-title">CORE</h2>
            <span class="section-desc">(Dữ liệu gốc - dùng chung toàn hệ thống)</span>
          </div>
          <div class="card-grid grid-4-cols">
            <div class="crm-card border-emerald">
              <div class="card-header">
                <div class="card-icon icon-emerald"><i class="fas fa-user-friends"></i></div>
                <span class="card-title">Liên hệ (Contact)</span>
              </div>
              <ul class="card-list">
                <li>• Khách hàng</li> <li>• Nhà cung cấp</li> <li>• Đối tác</li> <li>• Danh bạ</li>
              </ul>
            </div>
            <div class="crm-card border-blue">
              <div class="card-header">
                <div class="card-icon icon-blue"><i class="fas fa-box"></i></div>
                <span class="card-title">Sản phẩm / Dịch vụ</span>
              </div>
              <ul class="card-list">
                <li>• Hàng hóa</li> <li>• Dịch vụ</li> <li>• Combo / Gói dịch vụ</li> <li>• Đơn vị tính, Giá</li>
              </ul>
            </div>
            <div class="crm-card border-purple">
              <div class="card-header">
                <div class="card-icon icon-purple"><i class="fas fa-user-tie"></i></div>
                <span class="card-title">Nhân viên</span>
              </div>
              <ul class="card-list">
                <li>• Hồ sơ nhân viên</li> <li>• Chức danh, Phòng ban</li> <li>• Kỹ năng, Kinh nghiệm</li> <li>• Vai trò & Phân quyền</li>
              </ul>
            </div>
            <div class="crm-card border-amber">
              <div class="card-header">
                <div class="card-icon icon-amber"><i class="fas fa-folder-open"></i></div>
                <span class="card-title">Tài liệu</span>
              </div>
              <ul class="card-list">
                <li>• Tất cả tài liệu</li> <li>• Thư mục</li> <li>• Chia sẻ</li> <li>• Phiên bản</li>
              </ul>
            </div>
          </div>
        </section>

        <div class="flow-arrow"><i class="fas fa-arrow-down"></i></div>

        <section class="crm-section section-business">
          <div class="section-title-wrapper">
            <h2 class="section-title">KINH DOANH</h2>
            <span class="section-desc">(Quản lý bán hàng & khách hàng)</span>
          </div>
          <div class="card-grid grid-5-cols">
            <div class="crm-card relative-tag">
              <span class="tag tag-core">CORE</span>
              <div class="card-header">
                <div class="card-icon icon-blue"><i class="fas fa-file-invoice-dollar"></i></div>
                <span class="card-title">Báo giá</span>
              </div>
              <ul class="card-list">
                <li>• Tạo báo giá</li> <li>• Danh sách</li> <li>• Phiên bản</li> <li>• Phê duyệt</li> <li>• Chuyển đơn</li> <li>• Báo cáo</li>
              </ul>
            </div>
            <div class="crm-card relative-tag">
              <span class="tag tag-core">CORE</span>
              <div class="card-header">
                <div class="card-icon icon-blue"><i class="fas fa-shopping-cart"></i></div>
                <span class="card-title">Đơn hàng</span>
              </div>
              <ul class="card-list">
                <li>• Tạo đơn hàng</li> <li>• Xử lý đơn</li> <li>• Theo dõi giao</li> <li>• Trả / Hoàn</li> <li>• Lịch sử đơn</li> <li>• Báo cáo</li>
              </ul>
            </div>
            <div class="crm-card relative-tag">
              <span class="tag tag-optional">OPTIONAL</span>
              <div class="card-header">
                <div class="card-icon icon-purple"><i class="fas fa-bullhorn"></i></div>
                <span class="card-title">Marketing</span>
              </div>
              <ul class="card-list">
                <li>• Chiến dịch</li> <li>• Email / SMS</li> <li>• Landing page</li> <li>• Nguồn khách</li> <li>• Báo hiệu quả</li>
              </ul>
            </div>
            <div class="crm-card relative-tag">
              <span class="tag tag-optional">OPTIONAL</span>
              <div class="card-header">
                <div class="card-icon icon-purple"><i class="fas fa-user-check"></i></div>
                <span class="card-title">CRM</span>
              </div>
              <ul class="card-list">
                <li>• Lead</li> <li>• Cơ hội</li> <li>• Pipeline</li> <li>• Hoạt động</li> <li>• Chăm sóc</li>
              </ul>
            </div>
            <div class="crm-card relative-tag">
              <span class="tag tag-optional">OPTIONAL</span>
              <div class="card-header">
                <div class="card-icon icon-purple"><i class="fas fa-file-signature"></i></div>
                <span class="card-title">Hợp đồng</span>
              </div>
              <ul class="card-list">
                <li>• Tạo hợp đồng</li> <li>• Hợp đồng mẫu</li> <li>• Theo dõi</li> <li>• Gia hạn, Lý</li> <li>• Báo cáo</li>
              </ul>
            </div>
          </div>
        </section>

        <div class="flow-arrow"><i class="fas fa-arrow-down"></i></div>

        <section class="crm-section section-operation">
          <div class="section-title-wrapper">
            <h2 class="section-title">VẬN HÀNH</h2>
            <span class="section-desc">(Quản lý nghiệp vụ nội bộ)</span>
          </div>
          <div class="card-grid grid-4-cols">
            <div class="crm-card relative-tag">
              <span class="tag tag-operation">OPTIONAL</span>
              <div class="card-header">
                <div class="card-icon icon-emerald"><i class="fas fa-warehouse"></i></div>
                <span class="card-title">Kho</span>
              </div>
              <ul class="card-list">
                <li>• Nhập kho</li> <li>• Xuất kho</li> <li>• Chuyển kho</li> <li>• Kiểm kê</li> <li>• Báo cáo tồn</li>
              </ul>
            </div>
            <div class="crm-card relative-tag">
              <span class="tag tag-operation">OPTIONAL</span>
              <div class="card-header">
                <div class="card-icon icon-emerald"><i class="fas fa-tasks"></i></div>
                <span class="card-title">Công việc</span>
              </div>
              <ul class="card-list">
                <li>• Tạo công việc</li> <li>• Phân công</li> <li>• Theo dõi tiến độ</li> <li>• Nhắc việc</li> <li>• Báo cáo</li>
              </ul>
            </div>
            <div class="crm-card relative-tag">
              <span class="tag tag-operation">OPTIONAL</span>
              <div class="card-header">
                <div class="card-icon icon-emerald"><i class="fas fa-project-diagram"></i></div>
                <span class="card-title">Dự án</span>
              </div>
              <ul class="card-list">
                <li>• Dự án</li> <li>• Kế hoạch</li> <li>• Tiến độ</li> <li>• Nguồn lực</li> <li>• Báo cáo dự án</li>
              </ul>
            </div>
            <div class="crm-card relative-tag">
              <span class="tag tag-operation">OPTIONAL</span>
              <div class="card-header">
                <div class="card-icon icon-emerald"><i class="fas fa-envelope-open-text"></i></div>
                <span class="card-title">Công văn</span>
              </div>
              <ul class="card-list">
                <li>• Công văn đến</li> <li>• Công văn đi</li> <li>• Số công văn</li> <li>• Lưu trữ / Tra cứu</li>
              </ul>
            </div>
          </div>
        </section>

        <div class="flow-arrow"><i class="fas fa-arrow-down"></i></div>

        <div class="split-grid">
          <div class="crm-section border-amber-light">
            <div class="section-title-wrapper flex-between">
              <h2 class="section-title text-amber">TÀI CHÍNH</h2>
              <span class="tag tag-amber">OPTIONAL</span>
            </div>
            <div class="card-grid grid-3-cols">
              <div class="mini-card">
                <div class="mini-card-title text-amber"><i class="fas fa-wallet"></i> Thu - Chi</div>
                <ul class="mini-list"><li>• Thu/Chi tiền</li><li>• Chuyển khoản</li><li>• Quỹ, Ngân hàng</li></ul>
              </div>
              <div class="mini-card">
                <div class="mini-card-title text-amber"><i class="fas fa-calculator"></i> Kế toán</div>
                <ul class="mini-list"><li>• Hóa đơn</li><li>• Phiếu kế toán</li><li>• Sổ sách</li></ul>
              </div>
              <div class="mini-card">
                <div class="mini-card-title text-amber"><i class="fas fa-coins"></i> Tài sản</div>
                <ul class="mini-list"><li>• Tài sản cố định</li><li>• Khấu hao</li><li>• Báo cáo</li></ul>
              </div>
            </div>
          </div>

          <div class="crm-section border-pink-light">
            <div class="section-title-wrapper flex-between">
              <h2 class="section-title text-pink">NHÂN SỰ</h2>
              <span class="tag tag-pink">OPTIONAL</span>
            </div>
            <div class="card-grid grid-4-cols-mini">
              <div class="hr-box">
                <i class="fas fa-user-clock text-pink"></i>
                <div>Chấm công</div>
              </div>
              <div class="hr-box">
                <i class="fas fa-plane-departure text-pink"></i>
                <div>Nghỉ phép</div>
              </div>
              <div class="hr-box">
                <i class="fas fa-money-check-alt text-pink"></i>
                <div>Tính lương</div>
              </div>
              <div class="hr-box">
                <i class="fas fa-heartbeat text-pink"></i>
                <div>Bảo hiểm</div>
              </div>
            </div>
          </div>
        </div>

      </div>

      <div class="sidebar-column">
        <div class="sidebar-block">
          <h3 class="sidebar-heading">Tích hợp & Kết nối</h3>
          <ul class="integration-list">
            <li><i class="fas fa-envelope"></i> Email / SMS</li>
            <li><i class="fas fa-comment text-teal"></i> Zalo / ZNS</li>
            <li><i class="fas fa-phone-alt"></i> Tổng đài</li>
            <li><i class="fas fa-pen-nib"></i> Chữ ký số</li>
            <li><i class="fas fa-file-invoice"></i> Hóa đơn điện tử</li>
            <li><i class="fas fa-university"></i> Ngân hàng</li>
            <li><i class="fas fa-shipping-fast"></i> Vận chuyển</li>
            <li><i class="fas fa-credit-card"></i> Thanh toán online</li>
            <li><i class="fas fa-code"></i> API mở</li>
          </ul>
        </div>

        <div class="sidebar-block legend-block">
          <div class="legend-item">
            <span class="tag tag-core font-fix">CORE</span>
            <span>Bắt buộc - Cốt lõi</span>
          </div>
          <div class="legend-item">
            <span class="tag tag-optional font-fix">OPTIONAL</span>
            <span>Tùy chọn - Mở rộng</span>
          </div>
          <div class="legend-footer">
            <i class="fas fa-arrow-down"></i> Luồng nghiệp vụ chính
          </div>
        </div>
      </div>

    </div>

    <footer class="crm-footer">
      <div class="footer-top">
        <span class="footer-label">QUẢN TRỊ HỆ THỐNG</span>
        <div class="footer-links">
          <a href="#"><i class="fas fa-users"></i> Người dùng</a>
          <a href="#"><i class="fas fa-user-shield"></i> Vai trò & Quyền</a>
          <a href="#"><i class="fas fa-sliders-h"></i> Cấu hình chung</a>
          <a href="#"><i class="fas fa-history"></i> Nhật ký hệ thống</a>
          <a href="#"><i class="fas fa-database"></i> Sao lưu dữ liệu</a>
          <a href="#"><i class="fas fa-plug"></i> Tích hợp</a>
          <a href="#"><i class="fas fa-laptop-code"></i> API</a>
        </div>
      </div>
      <div class="footer-bottom">
        MA-BIZ - Giải pháp quản trị doanh nghiệp toàn diện - Linh hoạt - Mở rộng - Tăng trưởng cùng doanh nghiệp
      </div>
    </footer>
  </div>
</template>

<script>
export default {
  name: 'DashboardMabiz'
}
</script>

<style scoped>
/* TOÀN BỘ CSS THUẦN GIÚP HIỂN THỊ ĐẸP NGAY LẬP TỨC */
.crm-dashboard-container {
  min-height: 100vh;
  background-color: #f8fafc;
  padding: 24px;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  color: #334155;
  box-sizing: border-box;
}

/* HEADER */
.crm-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #ffffff;
  padding: 16px 24px;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.05);
  margin-bottom: 24px;
  border-bottom: 1px solid #e2e8f0;
}
.crm-header h1 {
  font-size: 22px;
  color: #0f172a;
  margin: 0;
  font-weight: 700;
}
.crm-header .subtitle {
  font-size: 13px;
  color: #64748b;
  margin: 4px 0 0 0;
}
.header-actions {
  display: flex;
  align-items: center;
  gap: 20px;
}
.action-btn {
  background: none;
  border: none;
  color: #94a3b8;
  font-size: 16px;
  cursor: pointer;
  transition: color 0.2s;
}
.action-btn:hover { color: #475569; }
.relative-badge { position: relative; }
.badge {
  position: absolute;
  top: -6px;
  right: -6px;
  background: #ef4444;
  color: white;
  font-size: 10px;
  font-weight: bold;
  padding: 2px 5px;
  border-radius: 10px;
}
.user-profile {
  display: flex;
  align-items: center;
  gap: 12px;
  border-lEFT: 1px solid #e2e8f0;
  padding-left: 20px;
}
.avatar {
  width: 38px;
  height: 38px;
  background: #14b8a6;
  color: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 14px;
}
.username {
  font-size: 14px;
  font-weight: 600;
  color: #1e293b;
}
.role { font-size: 11px; color: #94a3b8; }

/* LAYOUT GRID */
.main-layout {
  display: grid;
  grid-template-columns: repeat(12, 11fr);
  gap: 24px;
}
.main-content-column { grid-column: span 10; }
.sidebar-column { grid-column: span 2; }

/* SECTIONS & CARDS */
.crm-section {
  background: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 1px 2px rgba(0,0,0,0.02);
  border: 1px solid #e2e8f0;
}
.section-core { border-color: #dbeafe; }
.section-business { border-color: #e0e7ff; }
.section-operation { border-color: #d1fae5; }

.section-title-wrapper {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 16px;
}
.section-title {
  font-size: 14px;
  font-weight: 800;
  letter-spacing: 0.5px;
  margin: 0;
  color: #0f172a;
}
.section-desc { font-size: 12px; color: #94a3b8; }

/* GRID SYSTEMS IN SECTIONS */
.card-grid { display: grid; gap: 16px; }
.grid-4-cols { grid-template-columns: repeat(4, 1fr); }
.grid-5-cols { grid-template-columns: repeat(5, 1fr); }
.grid-3-cols { grid-template-columns: repeat(3, 1fr); }

.crm-card {
  border: 1px solid #f1f5f9;
  background: #f8fafc;
  padding: 16px;
  border-radius: 10px;
  transition: all 0.2s;
}
.crm-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.04);
  background: #ffffff;
}

.card-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}
.card-icon {
  width: 34px;
  height: 34px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
}
.icon-emerald { background: #e6f4ea; color: #137333; }
.icon-blue { background: #e8f0fe; color: #1a73e8; }
.icon-purple { background: #f3e8ff; color: #9333ea; }
.icon-amber { background: #fef3c7; color: #d97706; }

.card-title { font-weight: 700; font-size: 13.5px; color: #1e293b; }
.card-list { list-style: none; padding: 0; margin: 0; }
.card-list li {
  font-size: 12px;
  color: #64748b;
  margin-bottom: 6px;
}

/* RE-ARRANGE FLOW ARROW */
.flow-arrow {
  text-align: center;
  margin: 12px 0;
  color: #cbd5e1;
}

/* TAGS */
.relative-tag { position: relative; }
.tag {
  position: absolute;
  top: 12px;
  right: 12px;
  font-size: 9px;
  font-weight: 800;
  padding: 2px 6px;
  border-radius: 4px;
}
.tag-core { background: #eff6ff; color: #2563eb; border: 1px solid #bfdbfe; }
.tag-optional { background: #faf5ff; color: #7c3aed; border: 1px solid #e9d5ff; }
.tag-operation { background: #ecfdf5; color: #059669; border: 1px solid #a7f3d0; }
.tag-amber { background: #fffbeb; color: #d97706; border: 1px solid #fde68a; }
.tag-pink { background: #fff5f5; color: #db2777; border: 1px solid #fbcfe8; }

/* LOWER SPLIT GRID */
.split-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
}
.border-amber-light { border-color: #fef3c7; }
.border-pink-light { border-color: #fbcfe8; }
.text-amber { color: #b45309 !important; }
.text-pink { color: #be185d !important; }
.flex-between { justify-content: space-between; }

.mini-card {
  background: #fafafa;
  border: 1px solid #f1f5f9;
  padding: 12px;
  border-radius: 8px;
}
.mini-card-title { font-size: 12px; font-weight: 700; margin-bottom: 8px; }
.mini-list { list-style: none; padding: 0; margin: 0; font-size: 11px; color: #94a3b8; }
.mini-list li { margin-bottom: 4px; }

.grid-4-cols-mini { grid-template-columns: repeat(4, 1fr); }
.hr-box {
  border: 1px solid #f1f5f9;
  background: #fafafa;
  border-radius: 8px;
  padding: 12px 6px;
  text-align: center;
  font-size: 11px;
  font-weight: 700;
}
.hr-box i { font-size: 16px; margin-bottom: 8px; display: block; }

/* SIDEBAR RIGHT */
.sidebar-block {
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 24px;
}
.sidebar-heading {
  font-size: 12px;
  text-transform: uppercase;
  color: #0f172a;
  font-weight: 800;
  margin: 0 0 16px 0;
  padding-bottom: 8px;
  border-bottom: 1px solid #f1f5f9;
}
.integration-list { list-style: none; padding: 0; margin: 0; }
.integration-list li {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 12px;
  font-weight: 500;
  color: #475569;
  padding: 8px;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s;
}
.integration-list li:hover { background: #f8fafc; color: #2563eb; }
.integration-list li i { color: #94a3b8; width: 16px; }
.text-teal { color: #0d9488 !important; }

.legend-block { font-size: 11px; color: #64748b; }
.legend-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}
.font-fix { position: relative; top: 0; right: 0; }
.legend-footer {
  border-top: 1px solid #f1f5f9;
  padding-top: 10px;
  color: #94a3b8;
}

/* SYSTEM FOOTER */
.crm-footer {
  margin-top: 24px;
  background: #0f172a;
  color: white;
  border-radius: 12px;
  padding: 20px;
}
.footer-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid #1e293b;
  padding-bottom: 16px;
  margin-bottom: 12px;
}
.footer-label { font-size: 11px; font-weight: 800; color: #94a3b8; }
.footer-links { display: flex; gap: 20px; }
.footer-links a {
  color: #cbd5e1;
  text-decoration: none;
  font-size: 12px;
  transition: color 0.2s;
}
.footer-links a:hover { color: #38bdf8; }
.footer-links a i { margin-right: 4px; }
.footer-bottom {
  text-align: center;
  font-size: 11px;
  color: #475569;
}

/* CHỐNG VỠ GIAO DIỆN TRÊN ĐIỆN THOẠI */
@media (max-width: 1024px) {
  .main-layout { grid-template-columns: 1fr; }
  .main-content-column, .sidebar-column { grid-column: span 12; }
  .grid-4-cols, .grid-5-cols, .grid-3-cols, .grid-4-cols-mini { grid-template-columns: 1fr; }
  .split-grid { grid-template-columns: 1fr; }
  .crm-header { flex-direction: column; text-align: center; gap: 16px; }
  .footer-top { flex-direction: column; gap: 12px; text-align: center; }
  .footer-links { flex-wrap: wrap; justify-content: center; }
}
</style>