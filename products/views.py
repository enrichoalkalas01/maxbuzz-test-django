from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Products
from .serializer import ProductSerializer
from utils.response_handler import response_list, response_data
from rest_framework.pagination import PageNumberPagination
from django.db.models import Q

class CustomPagination(PageNumberPagination):
    page_size = 10 
    page_size_query_param = 'size' 
    max_page_size = 100 

@api_view(["GET"])
def get_product(request):
    products = Products.objects.all()

    # Query parameters
    page = request.query_params.get('page', 1)
    size = request.query_params.get('size', 5)
    query = request.query_params.get('query', None)
    ordering = request.query_params.get('ordering', None)

    print(f"Page: {page}, Size: {size}, Query: {query}, Ordering: {ordering}")

    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )

    # Sorting
    if ordering:
        products = products.order_by(ordering)

    # Pagination
    paginator = CustomPagination()
    paginated_products = paginator.paginate_queryset(products, request)

    # Serializing data
    serializer = ProductSerializer(paginated_products, many=True)

    return response_list({ 'data': serializer.data, 'status': status.HTTP_200_OK, 'pagination': {
        'size': size,
        'page': page,
        'query': query,
    } })

@api_view(["POST"])
def create_product(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return response_data({ 'data': serializer.data, 'status': status.HTTP_201_CREATED })
    else:
        return response_data({ 'data': serializer.data, 'status': status.HTTP_400_BAD_REQUEST, 'errors': serializer.errors })
    

@api_view(["GET", "PUT", "DELETE"])
def product_detail(request, pk):
    try:
        product = Products.objects.get(pk=pk)
    except Products.DoesNotExist:
        return response_data({ 'status': status.HTTP_404_NOT_FOUND })

    if request.method == "GET":
        serializer = ProductSerializer(product)
        return response_data({ 'data': serializer.data, 'status': status.HTTP_200_OK })
    
    elif request.method == "PUT":
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return response_data({ 'status': status.HTTP_204_NO_CONTENT, 'message': 'Successfull to update data.' })
        else:
            return response_data({ 'status': status.HTTP_400_BAD_REQUEST, 'errors': serializer.errors })
        
    elif request.method == "DELETE":
        product.delete()
        return response_data({ 'status': status.HTTP_204_NO_CONTENT, 'message': 'Successfull to delete data.' })