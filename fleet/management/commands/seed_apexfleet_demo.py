from decimal import Decimal
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone
from fleet.models import Organization, Location, Department, VehicleType, Driver, Vehicle, Vendor, InventoryItem, FuelStation, FuelTransaction, WorkOrder, MaintenancePlan
from release3.models import Tyre, PurchaseRequest
from release4.models import Workshop, ServiceBay, TechnicianProfile, CostCentre, FleetBudget

ORG_NAME="ApexFleet Demo"
COUNT=50

class Command(BaseCommand):
    help="Create or remove an isolated ApexFleet Demo tenant with 50 linked records per supported operational model."
    def add_arguments(self, parser):
        parser.add_argument("--count",type=int,default=COUNT)
        parser.add_argument("--cleanup",action="store_true")
    @transaction.atomic
    def handle(self,*args,**opts):
        if opts["cleanup"]:
            org=Organization.objects.filter(name=ORG_NAME).first()
            if not org:
                self.stdout.write("ApexFleet Demo does not exist."); return
            # Deliberately require cascading through the application schema rather than risking partial live deletion.
            raise CommandError("Cleanup is protected because many models use PROTECT. Restore the pre-seed database dump to remove the complete demo tenant safely.")
        n=max(1,min(opts["count"],500))
        org,_=Organization.objects.get_or_create(name=ORG_NAME,defaults={"timezone":"Africa/Kampala"})
        vtype,_=VehicleType.objects.get_or_create(name="Demo Light Commercial")
        User=get_user_model(); users=[]
        locations=[]; departments=[]
        for i in range(1,n+1):
            loc,_=Location.objects.get_or_create(organization=org,code=f"DLOC{i:03d}",defaults={"name":f"Demo Location {i:03d}"}); locations.append(loc)
            dep,_=Department.objects.get_or_create(organization=org,name=f"Demo Department {i:03d}"); departments.append(dep)
            username=f"demo.tech{i:03d}"
            user,_=User.objects.get_or_create(username=username,defaults={"first_name":"Demo","last_name":f"Technician {i:03d}","email":f"{username}@example.invalid","is_active":True})
            if not user.has_usable_password(): pass
            else: user.set_unusable_password(); user.save(update_fields=["password"])
            users.append(user)
            TechnicianProfile.objects.get_or_create(organization=org,employee_no=f"DTECH{i:03d}",defaults={"user":user,"primary_skill":["General","Electrical","Tyre","Body","Inspection"][(i-1)%5],"hourly_rate":Decimal(25000+i*100),"active":True})
        vehicles=[]; drivers=[]; vendors=[]; items=[]; workshops=[]; workorders=[]
        for i in range(1,n+1):
            driver,_=Driver.objects.get_or_create(organization=org,employee_no=f"DDRV{i:03d}",defaults={"full_name":f"Demo Driver {i:03d}","status":"Active","licence_no":f"DEMO-LIC-{i:05d}","licence_classes":"B,CM","licence_expiry":timezone.localdate()+timezone.timedelta(days=180+i)}); drivers.append(driver)
            vehicle,_=Vehicle.objects.get_or_create(organization=org,registration_no=f"DML{i:03d}X",defaults={"vin":f"DEMOUGVIN{i:010d}","vehicle_type":vtype,"location":locations[(i-1)%n],"department":departments[(i-1)%n],"make":["Toyota","Isuzu","Mitsubishi","Ford"][(i-1)%4],"model":["Hilux","D-Max","Canter","Ranger"][(i-1)%4],"model_year":2020+(i%6),"status":"Active","current_odometer_km":Decimal(10000+i*750)}); vehicles.append(vehicle)
            vendor,_=Vendor.objects.get_or_create(organization=org,name=f"Demo Vendor {i:03d}",defaults={"status":"Active"}); vendors.append(vendor)
            item,_=InventoryItem.objects.get_or_create(organization=org,item_code=f"DITEM{i:04d}",defaults={"description":f"Demo Fleet Part {i:03d}","unit_of_measure":"Each","reorder_level":Decimal(5+i%8),"standard_cost":Decimal(15000+i*1250)}); items.append(item)
            FuelStation.objects.get_or_create(organization=org,name=f"Demo Fuel Station {i:03d}",defaults={"location":f"Kampala Demo Zone {i:03d}"})
            workshop,_=Workshop.objects.get_or_create(organization=org,code=f"DWS{i:03d}",defaults={"name":f"Demo Workshop {i:03d}","location":locations[(i-1)%n],"active":True}); workshops.append(workshop)
            ServiceBay.objects.get_or_create(workshop=workshop,code=f"BAY{i:03d}",defaults={"bay_type":["General","Heavy","Inspection","Tyre","Wash"][(i-1)%5],"capacity_tonnes":Decimal(3+(i%10)),"active":True})
            cc,_=CostCentre.objects.get_or_create(organization=org,code=f"DCC{i:03d}",defaults={"name":f"Demo Cost Centre {i:03d}","department":departments[(i-1)%n],"active":True})
            FleetBudget.objects.get_or_create(cost_centre=cc,fiscal_year=timezone.localdate().year,category=["Maintenance","Fuel","Tyres","Procurement","Compliance"][(i-1)%5],defaults={"organization":org,"amount":Decimal(5000000+i*100000)})
            Tyre.objects.get_or_create(organization=org,serial_no=f"DTYRE{i:05d}",defaults={"manufacturer":["Michelin","Bridgestone","Apollo","Goodyear"][(i-1)%4],"pattern":"Demo All Terrain","size":"265/65R17","purchase_date":timezone.localdate()-timezone.timedelta(days=i),"purchase_cost":Decimal(450000+i*2500),"status":"InStock","current_tread_mm":Decimal("12.0")})
        for i in range(1,n+1):
            wo=WorkOrder(organization=org,vehicle=vehicles[(i-1)%n],origin_type="Manual",status=["Draft","Open","InProgress"][(i-1)%3],description=f"DEMO work order {i:03d}: scheduled inspection and maintenance",assigned_user=users[(i-1)%n],vendor=vendors[(i-1)%n],currency="UGX",estimated_cost=Decimal(200000+i*10000),requested_by=users[0]); wo.save(); workorders.append(wo)
            MaintenancePlan.objects.get_or_create(vehicle=vehicles[(i-1)%n],name=f"Demo Service Plan {i:03d}",defaults={"interval_days":90,"interval_km":Decimal(5000),"lead_days":14,"lead_km":Decimal(500)})
            PurchaseRequest.objects.get_or_create(organization=org,request_no=f"DPR-{i:05d}",defaults={"requested_by":users[(i-1)%n],"required_by":timezone.localdate()+timezone.timedelta(days=7+i%20),"status":"Draft","justification":f"Demo procurement requirement {i:03d}","work_order":workorders[(i-1)%n]})
            station=FuelStation.objects.filter(organization=org).order_by("name")[i-1]
            FuelTransaction.objects.get_or_create(organization=org,external_ref=f"DEMO-FUEL-{i:05d}",defaults={"vehicle":vehicles[(i-1)%n],"driver":drivers[(i-1)%n],"station":station,"transaction_at":timezone.now()-timezone.timedelta(days=i%30),"fuel_type":"Diesel","litres":Decimal(40+i%20),"unit_price":Decimal(5200),"total_cost":Decimal((40+i%20)*5200),"odometer_km":vehicles[(i-1)%n].current_odometer_km,"validation_status":"Confirmed"})
        summary={"locations":Location.objects.filter(organization=org).count(),"departments":Department.objects.filter(organization=org).count(),"drivers":Driver.objects.filter(organization=org).count(),"vehicles":Vehicle.objects.filter(organization=org).count(),"technicians":TechnicianProfile.objects.filter(organization=org).count(),"vendors":Vendor.objects.filter(organization=org).count(),"items":InventoryItem.objects.filter(organization=org).count(),"fuel_transactions":FuelTransaction.objects.filter(organization=org).count(),"work_orders":WorkOrder.objects.filter(organization=org).count(),"tyres":Tyre.objects.filter(organization=org).count(),"purchase_requests":PurchaseRequest.objects.filter(organization=org).count(),"workshops":Workshop.objects.filter(organization=org).count(),"service_bays":ServiceBay.objects.filter(workshop__organization=org).count(),"cost_centres":CostCentre.objects.filter(organization=org).count(),"budgets":FleetBudget.objects.filter(organization=org).count()}
        self.stdout.write(self.style.SUCCESS(f"Seeded {ORG_NAME}: {summary}"))
