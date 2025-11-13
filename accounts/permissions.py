from rest_framework.permissions import BasePermission


class IsPaasCustomer(BasePermission):
    
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.userType=="paas" or  request.user.userType=="paas operasyon" or request.user.userType=="paas mali isler" or  request.user.userType=="paas cari hesaplar" or request.user.userType=="paas satis personeli" or request.user.userType=="paas bolge yoneticisi" or request.user.userType=="paas musteri hizmetleri" or request.user.userType== "paas musteri hizmetleri müdürü" or request.user.userType =="paas nakliye satin alma" or request.user.userType == "paas solen storage user" or request.user.userType =="paas fleet user"
    
    message = "access denied"