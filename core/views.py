from django.shortcuts import render, redirect
from django.http import HttpResponse

# Create your views here.

def home(request):
    return render(request, 'main.html')


def almoxarifado(request):
    return render(request, 'almoxarifado.html')

def processar_scan_view(request):
    if request.method == 'POST':
        qrcode_data = request.POST.get('qrcode_data', '')
        # Aqui você processa os dados:
        # Por exemplo, verifique no banco de dados, registre um evento, etc.
        print(f"Dados do QR Code recebidos: {qrcode_data}")

        # Exemplo de lógica de processamento:
        if qrcode_data == "URL_VALIDA":
            # Faça algo e redirecione
            return redirect('pagina_de_sucesso')
        else:
            # Lide com dados inválidos
            return render(request, 'scanner.html', {'error': 'QR Code inválido'})
            
    # Caso alguém acesse via GET (não deve acontecer nesta implementação), redirecione ou mostre o template
    return render(request, 'scanner.html')

def scanner_view(request):
    return render(request, 'core/scanner.html')