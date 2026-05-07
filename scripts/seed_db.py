import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from app.models import db, Route, Stop, User, Bus
from werkzeug.security import generate_password_hash

def seed_data():
    app = create_app()
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()

        # Add Admin with hashed password
        admin = User(
            username='admin',
            password=generate_password_hash('admin123'),
            role='admin',
            full_name='System Administrator'
        )
        db.session.add(admin)

        # Add some sample data for routes
        routes_data = [
            {"id": "R01", "name": "Ennore", "startTime": "05:50", "lat": 13.227, "lng": 80.302, "color": "#FF6B6B",
             "bp": [{"n": "Lift Gate", "t": "05:50"}, {"n": "Wimco Market", "t": "05:55"}, {"n": "Ajax", "t": "06:00"}, {"n": "Periyar Nagar", "t": "06:03"}, {"n": "Thiruvortiyur Market", "t": "06:08"}, {"n": "Theradi", "t": "06:10"}, {"n": "Ellaimman Koil", "t": "06:12"}, {"n": "Raja Kadai", "t": "06:14"}, {"n": "Toll Gate", "t": "06:15"}, {"n": "RIT Campus", "t": "07:40"}]},
            {"id": "R01A", "name": "Tondiarpet", "startTime": "06:17", "lat": 13.135, "lng": 80.287, "color": "#FF8E53",
             "bp": [{"n": "New Vannarpettai", "t": "06:17"}, {"n": "Apollo", "t": "06:18"}, {"n": "Tondiarpet", "t": "06:19"}, {"n": "Maharani", "t": "06:21"}, {"n": "Mint", "t": "06:22"}, {"n": "New Bus Stand Mint", "t": "06:27"}, {"n": "Aminijkarai", "t": "07:00"}, {"n": "Arumbakkam", "t": "07:07"}, {"n": "Koyambedu Metro", "t": "07:10"}, {"n": "Nerkundram", "t": "07:20"}, {"n": "Maduravoyal", "t": "07:21"}, {"n": "Vanagaram", "t": "07:29"}, {"n": "RIT Campus", "t": "07:40"}]},
            {"id": "R01B", "name": "Kasimedu", "startTime": "06:15", "lat": 13.145, "lng": 80.295, "color": "#FFA07A",
             "bp": [{"n": "Kasimedu", "t": "06:15"}, {"n": "Kalmandapam", "t": "06:21"}, {"n": "Royapuram Bridge", "t": "06:27"}, {"n": "Beach Station", "t": "06:30"}, {"n": "Parry's", "t": "06:34"}, {"n": "Central", "t": "06:37"}, {"n": "Egmore", "t": "06:40"}, {"n": "Dasprakash", "t": "06:44"}, {"n": "Amjikarai Market", "t": "06:51"}, {"n": "RIT Campus", "t": "07:40"}]},
            {"id": "R02", "name": "Triplicane", "startTime": "06:20", "lat": 13.060, "lng": 80.276, "color": "#FFD700",
             "bp": [{"n": "Chintadripet", "t": "06:20"}, {"n": "D1 Police Station", "t": "06:25"}, {"n": "Triplicane", "t": "06:29"}, {"n": "Ice House", "t": "06:32"}, {"n": "Royapettah", "t": "06:39"}, {"n": "Sterling Road", "t": "06:40"}, {"n": "Choolaimedu", "t": "06:45"}, {"n": "Anna Arch", "t": "06:50"}, {"n": "NSK", "t": "06:55"}, {"n": "Maduravoyal", "t": "06:58"}, {"n": "RIT Campus", "t": "07:40"}]},
            {"id": "R03", "name": "Choolai", "startTime": "06:20", "lat": 13.084, "lng": 80.261, "color": "#98FF78",
             "bp": [{"n": "Pulianthope", "t": "06:20"}, {"n": "Choolai PO", "t": "06:25"}, {"n": "Doveton", "t": "06:30"}, {"n": "Kellys Signal", "t": "06:33"}, {"n": "Water Tank", "t": "06:40"}, {"n": "Kilpauk Garden", "t": "06:45"}, {"n": "Anna Nagar", "t": "06:55"}, {"n": "Thirumangalam", "t": "06:57"}, {"n": "VR Mall", "t": "07:00"}, {"n": "Maduravoyal", "t": "07:10"}, {"n": "RIT Campus", "t": "07:40"}]},
            {"id": "R03A", "name": "Collector Nagar", "startTime": "06:50", "lat": 13.082, "lng": 80.177, "color": "#7FFF00",
             "bp": [{"n": "Collector Nagar", "t": "06:50"}, {"n": "Golden Flat", "t": "06:55"}, {"n": "Mogappair West", "t": "07:00"}, {"n": "Nolambur", "t": "07:03"}, {"n": "MGR University", "t": "07:08"}, {"n": "RIT Campus", "t": "07:40"}]},
            {"id": "R03B", "name": "Water Tank", "startTime": "06:40", "lat": 13.083, "lng": 80.202, "color": "#00E676",
             "bp": [{"n": "Gangaiamman Koil", "t": "06:40"}, {"n": "New Avadi Road", "t": "06:45"}, {"n": "Anna Nagar Metro", "t": "07:05"}, {"n": "Thirumangalam Metro", "t": "07:10"}, {"n": "Nerkundram", "t": "07:15"}, {"n": "Maduravoyal", "t": "07:25"}, {"n": "RIT Campus", "t": "07:40"}]},
            {"id": "R04", "name": "East Mogappair", "startTime": "06:30", "lat": 13.094, "lng": 80.175, "color": "#40C4FF",
             "bp": [{"n": "JJ Nagar Police Station", "t": "06:30"}, {"n": "HDFC Bank", "t": "06:32"}, {"n": "7H Bus Depot", "t": "06:40"}, {"n": "Nolambur", "t": "06:55"}, {"n": "MGR University", "t": "07:00"}, {"n": "RIT Campus", "t": "07:40"}]},
            {"id": "R05", "name": "CIT Nagar", "startTime": "06:10", "lat": 13.046, "lng": 80.239, "color": "#1E90FF",
             "bp": [{"n": "CIT Nagar", "t": "06:10"}, {"n": "Aranganathan Subway", "t": "06:12"}, {"n": "Srinivasa Theatre", "t": "06:14"}, {"n": "Metupalayam", "t": "06:16"}, {"n": "Sangamam Hotel", "t": "06:19"}, {"n": "Aryagowda Road", "t": "06:24"}, {"n": "Vivek", "t": "06:29"}, {"n": "Usman Road", "t": "06:34"}, {"n": "RIT Campus", "t": "07:40"}]},
            {"id": "R07", "name": "Santhome", "startTime": "06:10", "lat": 13.033, "lng": 80.278, "color": "#FF69B4",
             "bp": [{"n": "Mandaveli Bus Depot", "t": "06:10"}, {"n": "Luz Corner", "t": "06:25"}, {"n": "SIET College", "t": "06:32"}, {"n": "Saidapet", "t": "06:47"}, {"n": "Guindy", "t": "06:49"}, {"n": "Chennai Trade Centre", "t": "07:10"}, {"n": "Porur", "t": "07:15"}, {"n": "Ayyapanthangal", "t": "07:18"}, {"n": "RIT Campus", "t": "07:40"}]}
        ]

        for i in range(8, 52):
            route_id = f"R{i:02d}"
            if any(r['id'] == route_id for r in routes_data): continue
            routes_data.append({
                "id": route_id, "name": f"Route {route_id}", "startTime": "06:00",
                "lat": 13.0, "lng": 80.0, "color": "#888888",
                "bp": [{"n": "Start", "t": "06:00"}, {"n": "RIT Campus", "t": "07:40"}]
            })

        for r in routes_data:
            route = Route(id=r['id'], name=r['name'], start_time=r['startTime'], lat=r['lat'], lng=r['lng'], color=r['color'])
            db.session.add(route)
            db.session.flush()

            for idx, stop in enumerate(r['bp']):
                s = Stop(route_id=route.id, name=stop['n'], time=stop['t'], order=idx)
                db.session.add(s)

            bus = Bus(id=f"TN-01-AB-{r['id']}", route_id=route.id, status='offline')
            db.session.add(bus)

        db.session.commit()
        print(f"Seeded {len(routes_data)} routes and buses with secure passwords.")

if __name__ == "__main__":
    seed_data()
