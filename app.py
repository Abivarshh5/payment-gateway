from flask import Flask, request, jsonify
import razorpay
import os

app = Flask(__name__)

RAZORPAY_KEY_ID = "rzp_live_SFb5MGjfu51iVn"
RAZORPAY_KEY_SECRET = "S431eEOgPXnLe07YBy31r9SJ"

client = razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))


@app.route("/create_order", methods=["POST"])
def create_order():
    amount = 100  # ₹1

    order = client.order.create({
        "amount": amount,
        "currency": "INR",
        "payment_capture": 1
    })

    return jsonify(order)


@app.route("/verify", methods=["POST"])
def verify():
    data = request.json

    params_dict = {
        "razorpay_order_id": data["razorpay_order_id"],
        "razorpay_payment_id": data["razorpay_payment_id"],
        "razorpay_signature": data["razorpay_signature"]
    }

    try:
        client.utility.verify_payment_signature(params_dict)
        return jsonify({"status": "Payment Successful"})
    except:
        return jsonify({"status": "Payment Failed"})


if __name__ == "__main__":
    app.run()
