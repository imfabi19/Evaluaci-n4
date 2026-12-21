from django.shortcuts import get_object_or_404
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.throttling import AnonRateThrottle
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token

from .models import Alumno, AsignaturaSemestre
from .serializers import AlumnoSerializer, AsignaturaSemestreSerializer


# ---------- Seguridad: límite de intentos de login ----------
class LoginThrottle(AnonRateThrottle):
    scope = 'login'
    rate = '5/min'


# ---------- Autenticación ----------
@api_view(['POST'])
@permission_classes([AllowAny])
@throttle_classes([LoginThrottle])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response({'error': 'Se requiere usuario y contraseña'},
                        status=status.HTTP_400_BAD_REQUEST)

    user = authenticate(request, username=username, password=password)

    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'usuario': user.username,
            'user_id': user.id
        }, status=status.HTTP_200_OK)

    return Response({'error': 'Credenciales invalidas'},
                    status=status.HTTP_401_UNAUTHORIZED)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    request.user.auth_token.delete()
    return Response({'message': 'Usuario ha cerrado sesión correctamente'},
                    status=status.HTTP_202_ACCEPTED)


# ---------- Alumno ----------
@api_view(['POST', 'PUT'])
@permission_classes([IsAuthenticated])
def crear_alumno(request):
    serializer = AlumnoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_alumnos(request):
    alumnos = Alumno.objects.all()
    serializer = AlumnoSerializer(alumnos, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def asignaturas_de_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)
    serializer = AsignaturaSemestreSerializer(alumno.asignaturas.all(), many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def modificar_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)
    serializer = AlumnoSerializer(alumno, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def eliminar_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)
    alumno.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# ---------- AsignaturaSemestre ----------
@api_view(['POST', 'PUT'])
@permission_classes([IsAuthenticated])
def crear_asignatura(request):
    serializer = AsignaturaSemestreSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_asignaturas(request):
    asignaturas = AsignaturaSemestre.objects.all()
    serializer = AsignaturaSemestreSerializer(asignaturas, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def modificar_asignatura(request, id):
    asignatura = get_object_or_404(AsignaturaSemestre, id=id)
    serializer = AsignaturaSemestreSerializer(asignatura, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def eliminar_asignatura(request, id):
    asignatura = get_object_or_404(AsignaturaSemestre, id=id)
    asignatura.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)