from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json

from apps.employees.models import employee

employees = [  {
        'id': 1,
        'name': 'Javier',
        'last name': 'Gonzalez',
        'age': 23,
        'nationality': 'Mexican',
        'sport': 'volleyball'
    },
    {
        'id': 2,
        'name': 'Valeria',
        'last name': 'Hernandez',
        'age': 23,
        'nationality': 'Mexican',
        'sport': 'athletic'
    },
    {
        'id': 3,
        'name': 'Luis',
        'last name': 'Martinez',
        'age': 23,
        'nationality': 'USA',
        'sport': 'Football'
    },
    {
        'id': 4,
        'name': 'Ricardo',
        'last name': 'Viloria',
        'age': 15,
        'nationality': 'Canada',
        'sport': 'soccer'
    }
]

@csrf_exempt
@require_http_methods(["GET"])
def get_employees_by_id(request, id):
   #obtener los usuarios de la base de datos
   employees = employees.objects.filter(id=id, status=True).first()

   if employees is None:
      return JsonResponse({"message": "No se encontro el empleado"}, status=404)
   
   return JsonResponse({
       
   
      "employees": {
          "id": employees.id,
          "name": employees.name,
          "last_name": employees.lastname,
          "age": employees.age,
          "nationality": employees.nationality,
          "sport": employees.sport
      }

   }, status=200)
   
   
@csrf_exempt
@require_http_methods(["GET"])
def get_all_employees(request):
    return JsonResponse(employees, safe=False)

@csrf_exempt
@require_http_methods(["DELETE"])
def delete_employees_by_id(request, id):
   #obtener los usuarios de la base de datos
   employees = employees.objects.filter(id=id, status=True).first()

   if employees is None:
      return JsonResponse({"message": "No se encontro el empleado"}, status=404)
   
   employees.status = False
   employees.save()
   
   return JsonResponse({"message": "empleado eliminado"}, status=200)
   
@csrf_exempt
@require_http_methods(["PATCH"])
def update_employees_by_id(request, id):
   #obtener los usuarios de la base de datos
   employees = employees.objects.filter(id=id, status=True).first()

   if employees is None:
      return JsonResponse({"message": "No se encontro el empleado"}, status=404)
   
   employees.status = False
   employees.save()
   
   return JsonResponse({"message": "empleado actualizado"}, status=200)


from django.http import HttpResponse

def home(request):
    return HttpResponse("""
        <h1>API Employees</h1>
        <ul>
            <li><a href="/get_employees/1/">Get employee by ID</a></li>
            <li><a href="/delete_employees/1/">Delete employee by ID</a></li>
            <li>PATCH /update_employees/1/ (usar Postman)</li>
        </ul>
    """)


def employees_page(request):
    return render(request, "employees.html")


@csrf_exempt
@require_http_methods(["POST"])
def save_employees(request):
    data = json.loads(request.body)

    employee_id = data.get("id")

    if employee_id:
        # EDITAR
        employees = employees.objects.get(id=employee_id)
        employees.name = data["name"]
        employees.lastname = data["lastname"]
        employees.age = data["age"]
        employees.nationality = data["nationality"]
        employees.sport = data["sport"]
        employees.save()

        return JsonResponse({"message": "Employee updated"})

    else:
        # CREAR
        employees.objects.create(
            name=data["name"],
            lastname=data["lastname"],
            age=data["age"],
            nationality=data["nationality"],
            sport=data["sport"]
        )

        return JsonResponse({"message": "Employee created"})