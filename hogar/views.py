from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect, HttpResponse
from django.urls import reverse
from .models import Igora, Silky, Americancolor, Tintes_Marca


def gestion_inventario(request):
    # Obtener TODOS los tintes de cada marca
    igora_tintes = Igora.objects.all()
    silky_tintes = Silky.objects.all()
    americancolor_tintes = Americancolor.objects.all()
    
    # Calcular totales y disponibles
    total_igora = igora_tintes.count()
    tengo_igora = igora_tintes.filter(lo_tengo=True).count()
    
    total_silky = silky_tintes.count()
    tengo_silky = silky_tintes.filter(lo_tengo=True).count()
    
    total_americancolor = americancolor_tintes.count()
    tengo_americancolor = americancolor_tintes.filter(lo_tengo=True).count()
    
    # Procesar el formulario cuando se envía por POST
    if request.method == 'POST':
        # Actualizar estado de los checkboxes de IGORA
        for tinte in igora_tintes:
            checkbox_name = f'igora_{tinte.id}'
            nuevo_estado = checkbox_name in request.POST
            if tinte.lo_tengo != nuevo_estado:
                tinte.lo_tengo = nuevo_estado
                tinte.save()
        
        # Actualizar estado de los checkboxes de SILKY
        for tinte in silky_tintes:
            checkbox_name = f'silky_{tinte.id}'
            nuevo_estado = checkbox_name in request.POST
            if tinte.lo_tengo != nuevo_estado:
                tinte.lo_tengo = nuevo_estado
                tinte.save()
        
        # Actualizar estado de los checkboxes de AMERICANCOLOR
        for tinte in americancolor_tintes:
            checkbox_name = f'americancolor_{tinte.id}'
            nuevo_estado = checkbox_name in request.POST
            if tinte.lo_tengo != nuevo_estado:
                tinte.lo_tengo = nuevo_estado
                tinte.save()
        
        return redirect('gestion_inventario')
    
    # Preparar el contexto
    context = {
        'igora_tintes': igora_tintes,
        'silky_tintes': silky_tintes,
        'americancolor_tintes': americancolor_tintes,
        'total_igora': total_igora,
        'tengo_igora': tengo_igora,
        'total_silky': total_silky,
        'tengo_silky': tengo_silky,
        'total_americancolor': total_americancolor,
        'tengo_americancolor': tengo_americancolor,
        'faltan_igora': total_igora - tengo_igora,
        'faltan_silky': total_silky - tengo_silky,
        'faltan_americancolor': total_americancolor - tengo_americancolor,
    }
    
    
    return render(request, 'inventario.html', context)


def inicializar_tintes(request):
    from django.http import HttpResponse
   
    Tintes_Marca.objects.get_or_create(tinte_marca_name='IGORA')
    Tintes_Marca.objects.get_or_create(tinte_marca_name='SILKY')
    Tintes_Marca.objects.get_or_create(tinte_marca_name='AMERICANCOLOR')
    

    
    return HttpResponse("✅ Marcas creadas. Tus tintes reales están intactos.")