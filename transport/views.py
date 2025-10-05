from django.shortcuts import render, redirect
from django.http import JsonResponse
from .forms import BusForm, StaffForm, BusFuelForm, BusRouteForm, RouteForm, BusLogForm, UserForm
from .models import Bus, Staff, BusFuel, BusLog, Route, BusRoute, BusSubRoute, Setting
from datetime import date, timedelta
from django.contrib.auth import authenticate, login, logout
import datetime
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
import csv
# Create your views here.

@login_required(login_url='loginstaff')
def index(request):
    data = {}
    data['bus_count'] = Bus.objects.all().count
    data['staff_count'] = Staff.objects.all().count
    data['total_fuel'] = round(BusFuel.objects.aggregate(Sum('amount'))['amount__sum'], 2)
    data['seat_capacity'] = Bus.objects.aggregate(Sum('seat_capacity'))

    return render(request, 'transport/index.html', data)


# bus
@login_required(login_url='loginstaff')
def addBus(request):
    if request.method == 'POST':
        form = BusForm(request.POST)
        if form.is_valid():
            form.save()  # Save the form data to the database
            return redirect('getallbus')  # Redirect to a success URL
    else:
        form = BusForm()
    return render(request, 'transport/addbus.html', {'form': form})

@login_required(login_url='loginstaff')
def getAllBus(request):

    if request.method == "POST":
        bus = Bus.objects.all().order_by(request.POST.get('attribute'))#sort by the selected attribute
    else:
        bus = Bus.objects.all()#do not sort

    today = date.today()
    date_one_month_ago = today - timedelta(days=30)

    data = {
        "bus": bus,
        "today": today,
        "month_ago": date_one_month_ago
    }

    return render(request, 'transport/buslist.html', data)

# def getAllBus(request):
#     bus = Bus.objects.all()
#     data = {
#         "bus": bus,
#     }
#     return render(request, 'transport/buslist.html', data)

# staff

@login_required(login_url='loginstaff')
def addStaff(request):
    if request.method == 'POST':
        form = StaffForm(request.POST)
        if form.is_valid():
            form.save()  # Save the form data to the database
            return redirect('getallstaff')  # Redirect to a success URL
    else:
        form = StaffForm()
    return render(request, 'transport/addstaff.html', {'form': form})

@login_required(login_url='loginstaff')
def getAllStaff(request):
    staff = Staff.objects.all()
    data = {
        "staff": staff,
    }
    return render(request, 'transport/stafflist.html', data)


# busfuel
@login_required(login_url='loginstaff')
def addBusFuel(request):
    rate = Setting.objects.get(key='Fuel_Rate').value
    if request.method == 'POST':
        if request.POST.get('rate') != rate:
            rate = request.POST.get('rate')
            Setting.objects.filter(key='Fuel_Rate').update(value=rate)
        form = BusFuelForm(request.POST)
        if form.is_valid():
            form.save()  # Save the form data to the database
            return redirect('getallbusfuel')  # Redirect to a success URL
    else:
        form = BusFuelForm()
        form.fields['rate'].initial = rate
    return render(request, 'transport/addBusFuel.html', {'form': form})

@login_required(login_url='loginstaff')
def getAllBusFuel(request):
    fuel = BusFuel.objects.all()
    data = {
        "fuel": fuel,
    }
    return render(request, 'transport/busFuelList.html', data)

# busLog
@login_required(login_url='loginstaff')
def addBusLog(request):
    if request.method == 'POST':
        form = BusLogForm(request.POST)
        if form.is_valid():
            form.save()  # Save the form data to the database
            return redirect('getallbuslog')  # Redirect to a success URL
    else:
        form = BusLogForm()
    return render(request, 'transport/addBusLog.html', {'form': form})

@login_required(login_url='loginstaff')
def getAllBusLog(request):
    if request.method == "POST":
        bus_no = request.POST.get('bus_no')
        bus = Bus.objects.filter(bus_no=bus_no)
        if bus:

            bus_log = BusLog.objects.filter(bus=bus[0].id)
            if bus_log:
                bus_last_log = BusLog.objects.filter(bus=bus[0].id).latest('id')
                if bus_last_log.exit:
                    bus_log = BusLog.objects.create(bus = bus[0], entry = datetime.datetime.now())
                    bus_log.save()
                else:
                    bus_last_log.exit = datetime.datetime.now()
                    bus_last_log.save()
            else:
                bus_log = BusLog.objects.create(bus = bus[0], entry = datetime.datetime.now())
                bus_log.save()


    log = BusLog.objects.all()
    data = {
        "log": log,
    }
    return render(request, 'transport/busLogList.html', data)

# route
@login_required(login_url='loginstaff')
def addRoute(request):
    if request.method == 'POST':
        form = RouteForm(request.POST)
        if form.is_valid():
            form.save()  # Save the form data to the database
            return redirect('getallbusroute')  # Redirect to a success URL
    else:
        form = RouteForm()
    return render(request, 'transport/addRoute.html', {'form': form})

@login_required(login_url='loginstaff')
def getAllRoute(request):
    route = Route.objects.all()
    data = {
        "route": route,
    }
    return render(request, 'transport/routeList.html', data)

# bus route
@login_required(login_url='loginstaff')
def addBusRoute(request):
    if request.method == 'POST':
        form = BusRouteForm(request.POST)

        if form.is_valid():
            form.save()  # Save the form data to the database
            return redirect('getallbusroute')  # Redirect to a success URL
        else:
            print(form.errors)
    else:
        form = BusRouteForm()
    return render(request, 'transport/addBusRoute.html', {'form': form})

#sub route
@login_required(login_url='loginstaff')
def getSubRoute(request, bus_no):
    if request.method == "GET":
        bus = Bus.objects.get(bus_no=bus_no)
        bus_route = bus.subroute.all()
        # raw data as route
        if(bus_route.count() == 0):
            return render(request, 'transport/subRouteList.html', { "stop": [], "bus_no": bus_no })
        stop = [{ "name" : "START", "y": 0 }]
        diff = 100 # distance between two stops
        for i in range(bus_route.count()):
            stop.append({ "name": bus_route[i].route, "y": (i+1)*diff })
        data = {
            "stop": stop,
            "len": (len(stop)-1)*100,
            "bus_no": bus_no,
            "svg_height": len(stop) * 100
        }
        return render(request, 'transport/subRouteList.html', data)

@login_required(login_url='loginstaff')
def addSubRoute(request, bus_no):
    if request.method == "POST":
        data = request.POST['data']
        data = data.split(',')
        for i in range(len(data)):
            route = BusSubRoute.objects.create(bus=Bus.objects.get(bus_no=bus_no), route=Route.objects.get(route=data[i]), order=i+1)
            route.save()
        return JsonResponse({ "status": "success" })

    if request.method == "GET":
        bus = Bus.objects.get(bus_no=bus_no)
        route = bus.route.route
        route_list = route.child.all()
        data = {
            "route_list": route_list,
            "bus_no": bus_no,
            "route": route
        }
        return render(request, 'transport/addSubRoute.html', data)

@login_required(login_url='loginstaff')
def getAllBusRoute(request):
    busroute = BusRoute.objects.all()
    route  = Route.objects.all()
    data = {
        "busroute": busroute,
        "route": route
    }
    return render(request, 'transport/busRouteList.html', data)

def registerStaff(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    form = UserForm()
    return render(request, 'transport/register.html', {'form': form})

def loginStaff(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user != None:
            login(request, user)
            return redirect('home')
    return render(request, 'transport/login.html')

def staffLogout(request):
    logout(request)
    return redirect('home')

def uploadbulkBus(request):

    with open("AUTOMATION_DATA/bus.csv") as fh:
        reader = csv.reader(fh)
        next(reader)
        counter = 1
        for row in reader:

            service = row[8]

            try:
                service = int(row[8])
            except:
                service = None

            try:
                bus1 = Bus(
                    bus_no=row[0],
                    vehicle_no=row[1],
                    driver=Staff.objects.get(id=counter),
                    helper=Staff.objects.get(id=counter+1),
                    seat_capacity=row[2],
                    permit=row[3],
                    fitness=row[4],
                    insurance=row[5],
                    road_tax=row[6],
                    pollution=row[7],
                    service_due=service,
                )
                bus1.save()
            except:
                break

            counter += 2

    return redirect('getallbus')

    # Fix for the error





def uploadbulkStaff(request):
    with open("AUTOMATION_DATA/staff.csv") as fh:
        reader = csv.reader(fh)
        next(reader)
        counter = 1
        for row in reader:

            contact = row[1]

            try:
                contact = int(contact)
            except ValueError:
                contact = None
            staff_type = row[2]

            staff = Staff(id=counter,
                name=row[0],
                          contact=contact,
                          staff_type=staff_type,
                          address=None)
            staff.save()
            counter += 1

    return redirect('getallstaff')


def uploadbulkRoute(request):
    with open("AUTOMATION_DATA/BUSROUTES.csv") as fh:
        reader = csv.reader(fh)
        next(reader)
        routes = set(row[2] for row in reader)
        for route in routes:
            Route(route = route).save()

    return redirect('getallbusroute')

def uploadbulkBusRoute(request):
        with open("AUTOMATION_DATA/BUSROUTES.csv") as fh:
            reader = csv.reader(fh)
            next(reader)
            for row in reader:

                route = row[2]
                reg_no = row[1]

                route = Route.objects.get(route = route)

                bus = Bus.objects.get(vehicle_no = reg_no)


                busroute = BusRoute(route = route, bus = bus)
                busroute.save()

        return redirect('getallbusroute')


def deletestaff(request, pk):
    _id = pk
    staff = Staff.objects.get(id=_id)
    if request.method == 'POST':
        staff.delete()
        return render(request, 'Success.html')
    else:
        data = {
            "staff": staff
        }
        return render(request, 'transport/StaffDeletionConfirmation.html', data)


def updatestaff(request, pk):
    _id = pk
    staff = Staff.objects.get(id=_id)
    if request.method == 'GET':
        data = {
            "staff": staff,
        }
        return render(request, 'transport/updatestaff.html', data)

    if request.method == 'POST':
        staff.name = request.POST.get('Name')
        staff.contact = request.POST.get('Contact')
        staff.address = request.POST.get('Address')
        staff.staff_type = request.POST.get('type')
        staff.save()
        return render(request, 'Success.html')

    else:
        return render(request, 'notAuthorized.html')


def deletebus(request, pk):
    _id = pk
    bus = Bus.objects.get(id=_id)
    if request.method == 'POST':
        bus.delete()
        return render(request, 'Success.html')

    form = BusForm(bus_instance=bus)
    return render(request, 'transport/busDeletionConfirmation.html', {"form": form})



def updatebus(request, pk):
    _id = pk
    bus = Bus.objects.get(id=_id)
    if request.method == 'GET':

        form = BusForm(bus_instance=bus)
        return render(request, 'transport/updatebus.html', {"form": form})

    if request.method == 'POST':
        form = BusForm(request.POST, bus_instance=bus)
        if form.is_valid():
            form.save()  # Save the form data to the database
        bus.delete()
        return render(request, 'Success.html')

    else:
        return render(request, 'notAuthorized.html')



def deletestaff(request, pk):
    _id = pk
    staff = Staff.objects.get(id=_id)
    if request.method == 'POST':
        staff.delete()
        return render(request, 'Success.html')
    else:
        data = {
            "staff": staff
        }
        return render(request, 'transport/StaffDeletionConfirmation.html', data)


def updatestaff(request, pk):
    _id = pk
    staff = Staff.objects.get(id=_id)
    if request.method == 'GET':
        data = {
            "staff": staff,
        }
        return render(request, 'transport/updatestaff.html', data)

    if request.method == 'POST':
        staff.name = request.POST.get('Name')
        staff.contact = request.POST.get('Contact')
        staff.address = request.POST.get('Address')
        staff.staff_type = request.POST.get('type')
        staff.save()
        return render(request, 'Success.html')

    else:
        return render(request, 'notAuthorized.html')


def deletebus(request, pk):
    _id = pk
    bus = Bus.objects.get(id=_id)
    if request.method == 'POST':
        bus.delete()
        return render(request, 'Success.html')

    form = BusForm(bus_instance=bus)
    return render(request, 'transport/busDeletionConfirmation.html', {"form": form})



def updatebus(request, pk):
    _id = pk
    bus = Bus.objects.get(id=_id)
    if request.method == 'GET':

        form = BusForm(bus_instance=bus)
        return render(request, 'transport/updatebus.html', {"form": form})

    if request.method == 'POST':
        form = BusForm(request.POST, bus_instance=bus)
        if form.is_valid():
            form.save()  # Save the form data to the database
        bus.delete()
        return render(request, 'Success.html')

    else:
        return render(request, 'notAuthorized.html')


def getRoute(request):
    userinput = request.GET.get('route')
    route = Route.objects.filter(route__contains=userinput)
    routes = Route.objects.all()
    #if no records found
    try:
        busroute = BusRoute.objects.filter(route = route[0])
    except IndexError:
        return render(request, '404.html', {'data': 'Routes', 'userinput': userinput, 'previousURL': '/busRoute'})

    return render(request, 'transport/getRoute.html', {'busroute': busroute, "route": route[0].route, "routes":routes})
