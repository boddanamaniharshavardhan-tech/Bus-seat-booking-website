from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
 
# Booking status
booking_open = True

# Bus data
bus_data = {
    "Hyderabad-Vizag": {
        "price": 850,
        "time": "10:30 PM",
        "seats": 40
    },
    "Pathapatnam-Srikakulam": {
        "price": 90,
        "time": "2:15 PM",
        "seats": 30
    },
    "Vizag-Hyderabad": {
        "price": 850,
        "time": "9:00 PM",
        "seats": 40
    },
    "Pathapatnam-palakonda":{
        "price":65,
        "time":"4:00 PM",
        "seats":40
    },
    "Pathapatnam-palakonda":{
        "price":65,
        "time":"9:00 AM",
        "seats":40
    },
    "Hyderabad-Visakhapatnam":{
        "price":1800,
        "time":"5:15 PM",
        "seats":68
    },
    "Tirupati-Chennai":{
        "price":160,
        "time":"10:00 PM",
        "seats":68
        
    },
    "Vijayawada-Bengaluru":{
        "price":450,
        "time":"5:00 AM",
        "seats":68
    },
    "Visakhapatnam-Rajahmundry":{
        "price":530,
        "time":"12:30 PM",
        "seats":68
    }
}

@app.route("/routes", methods=["GET"])
def get_routes():
    return jsonify(bus_data)


@app.route("/book", methods=["POST"])
def book_ticket():

    global booking_open

    # Booking closed check
    if not booking_open:
        return jsonify({"message": "Booking Closed"})

    data = request.json
    route = data["route"]
    seats = int(data["seats"])

    if route in bus_data:

        if bus_data[route]["seats"] >= seats:

            bus_data[route]["seats"] -= seats
            total_price = seats * bus_data[route]["price"]

            return jsonify({
                "message": "Booking Successful",
                "route": route,
                "seats_booked": seats,
                "total_price": total_price
            })

        else:
            return jsonify({"message": "Seats not available"})

    return jsonify({"message": "Route not found"})


if __name__ == "__main__":
    app.run(debug=True)