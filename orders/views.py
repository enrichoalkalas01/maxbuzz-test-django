from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import Orders
from products.models import Products
from users.models import Users
from .serializer import OrderSerializer
from users.serializer import UserSerializer
from utils.response_handler import response_list, response_data
from rest_framework.pagination import PageNumberPagination
from django.db.models import Q
class CustomPagination(PageNumberPagination):
    page_size = 10 
    page_size_query_param = 'size' 
    max_page_size = 100 

@api_view(["GET"])
def get_order(request):
    jwt_payload = getattr(request, 'jwt_payload', None)
    jwt_error = getattr(request, 'jwt_error', None)
    
    if jwt_error:
        return response_list({
            'errors': jwt_error,
            'status': status.HTTP_401_UNAUTHORIZED,
            'message': 'Unauthorized!'
        })

    user_id = jwt_payload.get('id') if jwt_payload else None
    user_data = Users.objects.filter(id=user_id).first()
    
    if not user_id:
        return response_list({
            'errors': jwt_error,
            'status': status.HTTP_401_UNAUTHORIZED,
            'message': 'Unauthorized!'
        })
    else:
        if user_data.type_user != "admin":
            orders = Orders.objects.filter(user_id=user_id)
        else:
            orders = Orders.objects.all()

    # Query parameters
    page = request.query_params.get('page', 1)
    size = request.query_params.get('size', 5)
    query = request.query_params.get('query', None)
    ordering = request.query_params.get('ordering', None)

    print(f"Page: {page}, Size: {size}, Query: {query}, Ordering: {ordering}")

    # if query:
    #     orders = Orders.filter(
    #         Q(name__icontains=query) |
    #         Q(description__icontains=query)
    #     )

    # Sorting
    if ordering:
        orders = Orders.order_by(ordering)

    # Pagination
    paginator = CustomPagination()
    paginated_orders = paginator.paginate_queryset(orders, request)

    # Serializing data
    serializer = OrderSerializer(paginated_orders, many=True)

    return response_list({ 'data': serializer.data, 'status': status.HTTP_200_OK, 'pagination': {
        'size': size,
        'page': page,
        'query': query,
    } })


@api_view(["POST"])
def create_order(request):
    serializer = OrderSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return response_data({ 'data': serializer.data, 'status': status.HTTP_201_CREATED })
    else:
        print(serializer.errors)
        return response_data({ 'data': serializer.data, 'status': status.HTTP_400_BAD_REQUEST, 'errors': serializer.errors })
    

@api_view(["GET", "PUT", "DELETE"])
def order_detail(request, pk):
    try:
        order = Orders.objects.get(pk=pk)
    except Orders.DoesNotExist:
        return response_data({ 'status': status.HTTP_404_NOT_FOUND })

    if request.method == "GET":
        serializer = OrderSerializer(order)
        return response_data({ 'data': serializer.data, 'status': status.HTTP_200_OK })
    
    elif request.method == "PUT":
        serializer = OrderSerializer(order, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return response_data({ 'status': status.HTTP_204_NO_CONTENT, 'message': 'Successfull to update data.' })
        else:
            return response_data({ 'status': status.HTTP_400_BAD_REQUEST, 'errors': serializer.errors })
        
    elif request.method == "DELETE":
        order.delete()
        return response_data({ 'status': status.HTTP_204_NO_CONTENT, 'message': 'Successfull to delete data.' })