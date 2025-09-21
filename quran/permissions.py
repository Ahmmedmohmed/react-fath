from rest_framework import permissions

class IsCreatorOrAdmin(permissions.BasePermission):
    """
    يسمح فقط لمنشئ المحتوى أو المشرفين بالتعديل
    """
    def has_object_permission(self, request, view, obj):
        # السماح بجميع طرق القراءة (GET, HEAD, OPTIONS)
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # التحقق من أن المستخدم هو منشئ المحتوى أو مشرف
        return obj.created_by == request.user or request.user.is_staff

class IsClassroomOwnerOrAdmin(permissions.BasePermission):
    """
    يسمح فقط لمالك الفصل أو المشرفين
    """
    def has_object_permission(self, request, view, obj):
        # السماح بجميع طرق القراءة (GET, HEAD, OPTIONS)
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # التحقق من أن المستخدم هو مالك الفصل أو مشرف
        return obj.classroom.created_by == request.user or request.user.is_staff

class IsStudentOwnerOrAdmin(permissions.BasePermission):
    """
    يسمح فقط لمالك بيانات الطالب أو المشرفين
    """
    def has_object_permission(self, request, view, obj):
        # السماح بجميع طرق القراءة (GET, HEAD, OPTIONS)
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # التحقق من أن المستخدم هو مالك بيانات الطالب أو مشرف
        return obj.user == request.user or request.user.is_staff

class IsTeacherOrAdmin(permissions.BasePermission):
    """
    يسمح فقط للمعلمين أو المشرفين
    """
    def has_permission(self, request, view):
        # السماح بجميع طرق القراءة (GET, HEAD, OPTIONS)
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # التحقق من أن المستخدم معلم أو مشرف
        return request.user.groups.filter(name='Teachers').exists() or request.user.is_staff

class CanManageClassroom(permissions.BasePermission):
    """
    يسمح فقط للمستخدمين الذين يمكنهم إدارة الفصول
    """
    def has_object_permission(self, request, view, obj):
        # السماح بجميع طرق القراءة (GET, HEAD, OPTIONS)
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # التحقق من أن المستخدم يمكنه إدارة الفصل
        user = request.user
        return (
            obj.created_by == user or
            user.is_staff or
            user.groups.filter(name='Classroom Managers').exists()
        )

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    يسمح للمالك بالتعديل والجميع بالقراءة فقط
    """
    def has_object_permission(self, request, view, obj):
        # السماح بجميع طرق القراءة
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # السماح فقط للمالك بالتعديل
        return obj.user == request.user

class IsAdminOrReadOnly(permissions.BasePermission):
    """
    يسمح للمشرفين بالتعديل والجميع بالقراءة فقط
    """
    def has_permission(self, request, view):
        # السماح بجميع طرق القراءة
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # السماح فقط للمشرفين بالتعديل
        return request.user and request.user.is_staff