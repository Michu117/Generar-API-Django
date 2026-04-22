from django.shortcuts import render
from rest_framework import viewsets
from .models import Tarea
from .serializers import TareaSerializer
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from decouple import config

class TareaViewSet(viewsets.ModelViewSet):
    queryset = Tarea.objects.all().order_by('-fecha_creacion')
    serializer_class = TareaSerializer

@api_view(['GET'])
def get_cats(request):
    try:
        limit = int(request.GET.get('limit', 5))

        url = f"https://api.thecatapi.com/v1/images/search?limit={limit}"

        headers = {
            "x-api-key": config("CAT_API_KEY")
        }

        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            data = response.json()

            cats = [{"url": cat["url"]} for cat in data]

            return Response(cats)
        else:
            return Response({"error": "Error en API externa"}, status=500)

    except Exception as e:
        return Response({"error": str(e)}, status=500)


def cats_page(request):
    return render(request, 'cats.html')
