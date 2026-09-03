from django.shortcuts import render, redirect
from .models import Destination
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q
import json

# Create your views here.

def index(request):
    dests = Destination.objects.all()
    
    # Check if search parameters are present
    city = request.GET.get('city', '').strip()
    budget = request.GET.get('budget', '').strip()
    
    # Filter destinations if search parameters exist
    budget_amount = None
    if budget:
        try:
            budget_amount = int(budget)
            if budget_amount <= 0:
                budget_amount = None
        except ValueError:
            budget_amount = None

    if city or budget_amount is not None:
        if city:
            dests = dests.filter(
                Q(name__icontains=city) |
                Q(desc__icontains=city)
            )
        if budget_amount is not None:
            dests = dests.filter(price__lte=budget_amount)
        
        context = {
            'dests': dests,
            'search_city': city,
            'search_budget': budget_amount if budget_amount is not None else budget,
            'has_search': True
        }
    else:
        context = {
            'dests': dests,
            'has_search': False
        }
    
    return render(request, 'index.html', context)

# API Views for CRUD Operations

@csrf_exempt
def api_destinations_list(request):
    """GET: List all destinations, POST: Create new destination"""
    if request.method == 'GET':
        destinations = Destination.objects.all()
        data = []
        for dest in destinations:
            data.append({
                'id': dest.id,
                'name': dest.name,
                'desc': dest.desc,
                'price': dest.price,
                'offer': dest.offer,
                'img': dest.img.url if dest.img else None
            })
        return JsonResponse(data, safe=False)
    
    elif request.method == 'POST':
        try:
            body = json.loads(request.body)
            destination = Destination.objects.create(
                name=body.get('name'),
                desc=body.get('desc'),
                price=body.get('price'),
                offer=body.get('offer', False)
            )
            return JsonResponse({
                'id': destination.id,
                'name': destination.name,
                'desc': destination.desc,
                'price': destination.price,
                'offer': destination.offer,
                'message': 'Destination created successfully'
            }, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def api_destination_detail(request, pk):
    """GET: Get single destination, PUT: Update destination, DELETE: Delete destination"""
    try:
        destination = Destination.objects.get(pk=pk)
    except Destination.DoesNotExist:
        return JsonResponse({'error': 'Destination not found'}, status=404)
    
    if request.method == 'GET':
        return JsonResponse({
            'id': destination.id,
            'name': destination.name,
            'desc': destination.desc,
            'price': destination.price,
            'offer': destination.offer,
            'img': destination.img.url if destination.img else None
        })
    
    elif request.method == 'PUT':
        try:
            body = json.loads(request.body)
            destination.name = body.get('name', destination.name)
            destination.desc = body.get('desc', destination.desc)
            destination.price = body.get('price', destination.price)
            destination.offer = body.get('offer', destination.offer)
            destination.save()
            return JsonResponse({
                'id': destination.id,
                'name': destination.name,
                'desc': destination.desc,
                'price': destination.price,
                'offer': destination.offer,
                'message': 'Destination updated successfully'
            })
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    elif request.method == 'DELETE':
        destination.delete()
        return JsonResponse({'message': 'Destination deleted successfully'}, status=200)