from django.db import models


class Contact(models.Model):

    CONTACT_TYPE = (
        ('customers', 'Khách hàng'),
        ('lead', 'Tiềm năng'),
        ('suppliers', 'Nhà cung cấp'),
        ('partners', 'Đối tác')
    )

    CONTACT_TYPE1 = (
        ('organization', 'Tổ chức'),
        ('individual', 'Cá nhân')
    )

    STATUS = (
        ('new', 'Mới'),
        ('customers', 'Khách hàng'),
        ('active', 'Đang hoạt động'),
        ('inactive', 'Ngừng hoạt động'),
        ('serving', 'Đang chăm sóc'),
        ('trading', 'Đang giao dịch'),
    )

    code = models.CharField(
        max_length=50,
        unique=True
    )

    contact_type = models.CharField(
        max_length=30,
        choices=CONTACT_TYPE
    )

    contact_type1 = models.CharField(
        max_length=30,
        choices=CONTACT_TYPE1
    )

    company_name = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    full_name = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    tax_code = models.CharField(
        max_length=50,
        blank=True,
        null=True
    )

    phone = models.CharField(
        max_length=30,
        blank=True,
        null=True
    )

    email = models.EmailField(
        blank=True,
        null=True
    )

    website = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    birthday = models.DateField(
        blank=True,
        null=True
    )

    address = models.TextField(
        blank=True,
        null=True
    )

    province = models.CharField(
        max_length=150,
        blank=True,
        null=True
    )

    industry = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    source_id = models.BigIntegerField(
        blank=True,
        null=True
    )

    campaign = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    assigned_user_id = models.BigIntegerField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default='new'
    )

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = 'contacts'

    def __str__(self):
        return self.company_name or self.full_name or self.code



class ContactPerson(models.Model):
    contact = models.ForeignKey(
        'Contact',
        on_delete=models.CASCADE,
        related_name='persons',
        db_column='contact_id'
    )

    full_name = models.CharField(max_length=255)

    position = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    phone = models.CharField(
        max_length=30,
        blank=True,
        null=True
    )

    email = models.EmailField(
        blank=True,
        null=True
    )

    birthday = models.DateField(
        blank=True,
        null=True
    )

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'contact_persons'

    def __str__(self):
        return self.full_name


class Activity(models.Model):

    ACTIVITY_TYPES = (
        ('call', 'Gọi điện'),
        ('meeting', 'Gặp mặt'),
        ('email', 'Email'),
        ('opportunity', 'Cơ hội'),
        ('task', 'Công việc'),
    )

    STATUS = (
        ('completed', 'Đã hoàn thành'),
        ('pending', 'Đang xử lý'),
        ('cancelled', 'Đã hủy'),
    )

    contact = models.ForeignKey(
        Contact,
        on_delete=models.CASCADE,
        db_column='contact_id',
        related_name='activities'
    )

    activity_type = models.CharField(
        max_length=20,
        choices=ACTIVITY_TYPES
    )

    title = models.CharField(max_length=255)

    description = models.TextField(
        blank=True,
        null=True
    )

    employee_name = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    activity_date = models.DateField()

    activity_time = models.TimeField()

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default='pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = 'activities'

    def __str__(self):
        return self.title