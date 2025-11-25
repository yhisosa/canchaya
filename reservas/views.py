from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse 
from .models import Reserva 
from canchas.models import Cancha 
from usuarios.models import Usuario 


# =========================================================
# VISTAS DE CLIENTE
# =========================================================

# 1. LISTAR RESERVAS (CLIENTE)
@login_required
def listar_reservas(request):
    reservas = Reserva.objects.filter(usuario=request.user).order_by('-fecha_reserva')
    return render(request, 'reservas/listar_reservas.html', {'reservas': reservas})


# 2. CARGAR FORMULARIO DE RESERVA (VISTA GET)
@login_required
def crear_reserva(request, cancha_id):
    cancha = get_object_or_404(Cancha, id=cancha_id) 
    return render(request, 'reservas/crear_reserva.html', {'cancha': cancha})


# 3. GUARDAR RESERVA (VISTA POST DESDE EL FORMULARIO)
@login_required
def guardar_reserva(request):
    if request.method == 'POST':
        
        # 1. Recuperar datos del formulario
        cancha_id = request.POST.get('cancha')
        fecha = request.POST.get('fecha')
        hora_inicio = request.POST.get('hora_inicio')
        hora_fin = request.POST.get('hora_fin')
        cantidad_jugadores = request.POST.get('cantidad_jugadores')
        
        try:
            cancha = get_object_or_404(Cancha, id=cancha_id)

            # 2. VERIFICACIÓN DE CONFLICTO (FIX: Usa fecha_reserva)
            conflicto = Reserva.objects.filter(
                cancha=cancha, 
                fecha_reserva=fecha, # 🚨 CORRECCIÓN APLICADA AQUÍ 🚨
                hora_inicio=hora_inicio
            ).exists()

            if conflicto:
                messages.error(request, 'Esta cancha ya está reservada para ese horario.')
                return redirect('reservas:crear_reserva', cancha_id=cancha.id) 

            # 3. CREAR LA RESERVA (FIX: Usa fecha_reserva)
            Reserva.objects.create(
                usuario=request.user,
                cancha=cancha,
                fecha_reserva=fecha, # 🚨 CORRECCIÓN APLICADA AQUÍ 🚨
                hora_inicio=hora_inicio,
                hora_fin=hora_fin,
                cantidad_jugadores=cantidad_jugadores,
                estado='Pendiente'
            )
            
            messages.success(request, 'Reserva creada con éxito.')
            return redirect('reservas:listar_reservas')

        except Exception as e:
            # En caso de error inesperado de BD (ej. campo nulo)
            print(f"ERROR AL CREAR RESERVA: {e}")
            messages.error(request, f"Fallo al crear reserva. Error: {e}")
            
            # Intenta redirigir a la página de creación de reserva si es posible
            if cancha_id:
                return redirect('reservas:crear_reserva', cancha_id=cancha_id)
            return redirect('usuarios:home')

    return redirect('usuarios:home')


# 4. CANCELAR RESERVA
@login_required
def cancelar_reserva(request, reserva_id):
    reserva = get_object_or_404(Reserva, id=reserva_id, usuario=request.user)

    if reserva.estado == "cancelada":
        messages.warning(request, "Esta reserva ya estaba cancelada.")
        return redirect('reservas:listar_reservas')

    reserva.estado = "cancelada"
    reserva.save()

    messages.success(request, "La reserva fue cancelada con éxito.")
    return redirect('reservas:listar_reservas')


# 5. PAGO RESERVA
@login_required
def pago_reserva(request, reserva_id):
    reserva = get_object_or_404(Reserva, id=reserva_id, usuario=request.user)
    return render(request, "reservas/pago.html", {"reserva": reserva})


# =========================================================
# VISTAS AJAX (JSON)
# =========================================================

# 6. HORAS DISPONIBLES (Endpoint llamado por tu JavaScript)
def horas_disponibles(request):
    cancha_id = request.GET.get("cancha")
    fecha = request.GET.get("fecha")

    # Usamos el nombre de campo corregido para el filtro
    reservas = Reserva.objects.filter(cancha_id=cancha_id, fecha_reserva=fecha) 
    horas_ocupadas = reservas.values_list("hora_inicio", flat=True)

    HORAS_TOTALES = [
        "08:00", "09:00", "10:00", "11:00",
        "12:00", "13:00", "14:00", "15:00",
        "16:00", "17:00", "18:00", "19:00",
        "20:00", "21:00", "22:00",
    ]

    disponibles = [h for h in HORAS_TOTALES if h not in horas_ocupadas]
    return JsonResponse({"horas": disponibles})


# 7. MODIFICAR RESERVA (VISTA DE ADMINISTRACIÓN/EDICIÓN)
@login_required
def admin_reserva_edit(request, reserva_id):
    reserva = get_object_or_404(Reserva, id=reserva_id)
    return render(request, 'reservas/modificar_reserva.html', {'reserva': reserva})