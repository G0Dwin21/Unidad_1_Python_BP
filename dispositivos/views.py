from django.shortcuts import render

def panel(request):
    dispositivos = [
        {"nombre": "Inversor", "consumo": 320, "limite": 300},
        {"nombre": "Medidor",  "consumo": 150, "limite": 200},
        {"nombre": "Router",   "consumo":  90, "limite":  80},
    ]

    contexto = {"dispositivos": dispositivos}
    return render(request, "panel.html", contexto)
