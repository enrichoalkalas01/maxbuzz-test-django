from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Users
from .serializer import UserSerializer
from utils.response_handler import response_list, response_data
from datetime import datetime, timedelta
import bcrypt
import jwt

SECRET_KEY="secret-key-here"
REFRESH_SECRET_KEY="refresh-secret-key"

@api_view(["GET"])
def get_user(request):
    users = Users.objects.all()
    serializer = UserSerializer(users, many=True)
    return response_list({ 'data': serializer.data, 'status': status.HTTP_200_OK })


@api_view(["POST"])
def create_user(request):
    password = request.data.get('password')
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    
    data_passing = {
        'username': request.data.get('username'),
        'password': hashed_password.decode('utf-8'),
        'email': request.data.get('email') or '-',
        'phonenumber': request.data.get('phonenumber') or '-',
        'type_user': "user",
    }

    serializer = UserSerializer(data=data_passing)
    if serializer.is_valid():
        serializer.save()
        return response_data({ 'data': serializer.data, 'status': status.HTTP_201_CREATED })
    else:
        error_messages = []
        for field, errors in serializer.errors.items():
            for error in errors:
                error_messages.append(f"{field}: {error}")

        combined_error_message = "Failed to create user! " + " | ".join(error_messages)

        return response_data({ 'data': serializer.data, 'status': status.HTTP_400_BAD_REQUEST, 'errors': serializer.errors, 'message':  combined_error_message })
    

@api_view(["GET", "PUT", "DELETE"])
def user_detail(request, pk):
    try:
        user = Users.objects.get(id=pk)
    except Users.DoesNotExist:
        return response_data({ 'status': status.HTTP_404_NOT_FOUND })

    if request.method == "GET":
        serializer = UserSerializer(user)
        return response_data({ 'data': serializer.data, 'status': status.HTTP_200_OK })
    
    elif request.method == "PUT":
        password = request.data.get('password')
        if password:
            if bcrypt.checkpw(password.encode('utf-8'), user.password.encode('utf-8')):
                newpassword = password
            else:
                newpassword = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        else:
            newpassword = user.password
        
        data_passing = {
            'id': user.id,
            'username': request.data.get('username', user.username),
            'password': newpassword,
            'email': request.data.get('email', user.email),
            'phonenumber': request.data.get('phonenumber', user.phonenumber),
            'type_user': request.data.get('type_user', user.type_user),
        }
        
        serializer = UserSerializer(user, data=data_passing)
        print(serializer)
        if serializer.is_valid():
            serializer.save()
            return response_data({ 'status': status.HTTP_204_NO_CONTENT, 'message': 'Successfull to update data.' })
        else:
            return response_data({ 'status': status.HTTP_400_BAD_REQUEST, 'errors': serializer.errors })
        
    elif request.method == "DELETE":
        user.delete()
        return response_data({ 'status': status.HTTP_204_NO_CONTENT, 'message': 'Successfull to delete data.' })
    

@api_view(["POST"])
def authentication(request):
    try:
        user = Users.objects.get(username=request.data.get('username'))
    except Users.DoesNotExist:
        return response_data({ 'status': status.HTTP_404_NOT_FOUND })
    
    password = request.data.get('password')
    decode = bcrypt.checkpw(password.encode('utf-8'), user.password.encode('utf-8'))

    if not decode:
        return response_data({ 'status': status.HTTP_400_BAD_REQUEST })
    else:
        access_token_exp = datetime.utcnow() + timedelta(days=1)
        access_payload = {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'exp': access_token_exp
        }

        access_token = jwt.encode(access_payload, SECRET_KEY, algorithm='HS256')
        

        refresh_token_exp = datetime.utcnow() + timedelta(days=7)
        refresh_payload = {
            'id': user.id,
            'username': user.username,
            'exp': refresh_token_exp
        }
        
        refresh_token = jwt.encode(refresh_payload, REFRESH_SECRET_KEY, algorithm='HS256')

        data_passing = {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'phonenumber': user.phonenumber,
            'token': {
                'access_token': access_token,
                'access_token_exp': access_token_exp,
                'refresh_token': refresh_token,
                'refresh_token_exp': refresh_token_exp
            }
        }
        
        return Response(data_passing)