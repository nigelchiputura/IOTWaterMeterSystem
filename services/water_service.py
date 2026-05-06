from models.ml_model import predict
from repositories.water_repository import save_water_data
from datetime import datetime

def rule_based_check(ph, turbidity):
    if ph < 6.5 or ph > 8.5:
        return "Unsafe"
    if turbidity > 5:
        return "Unsafe"
    return None


def process_water_data(data):
    ml_result = predict(data.ph, data.turbidity, data.temperature)

    rule_result = rule_based_check(data.ph, data.turbidity)

    final_result = rule_result if rule_result else ml_result

    record = {
        "ph": data.ph,
        "turbidity": data.turbidity,
        "temperature": data.temperature,
        "status": final_result,
        "timestamp": datetime.now().isoformat()
    }

    save_water_data(
        record,
        data.user_id,
        data.is_guest
    )

    return record