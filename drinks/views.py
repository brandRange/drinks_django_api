"not default, i created this and like models, could be better using startapp one"
from django.http import JsonResponse
from .models import Drink
from .serializers import DrinkSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET','POST'])
def drink_list(request):
    if request.method == "GET":
    # get drink, serialze them, return json
        drinks = Drink.objects.all() #get all drinks
        serializer = DrinkSerializer(drinks, many = True) #many=True cuz the list is not just one.
        return JsonResponse({"data": serializer.data})

    if request.method == "POST":
        serializer = DrinkSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status.HTTP_201_CREATED)
        
@api_view(["GET","PUT","DELETE"])
def drink_details(request, id):
    try:
        drink = Drink.objects.get(pk=id)
    except Drink.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == "GET":
        serializer = DrinkSerializer(drink)
        return Response(serializer.data)
        
    elif request.method =="PUT":
        serializer = DrinkSerializer(drink, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == "DELETE":
        drink.delete()
        return Response(status=status.HTTP_204_NO_CONTENT  )