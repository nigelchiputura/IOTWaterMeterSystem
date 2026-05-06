from firebase_admin import db

def save_water_data(
    data,
    user_id=None,
    is_guest=False
):
    if is_guest:
        ref = db.reference(
            "guest_data"
        )

    else:
        ref = db.reference(
            f"users/{user_id}/water_data"
        )

    ref.push(data)