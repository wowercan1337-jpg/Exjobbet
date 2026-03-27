import math

def run_simulation(machine, scenario, angle=0, extra_load=0, distance_km=10, friction_coeff=0.02):
    weight = machine["weight_kg"] + extra_load
    battery = machine["battery_pct"]
    max_speed_ms = machine["speed_kmh"] / 3.6
    motor_force = machine.get("motor_force") or machine.get("dragforce_n") or 2000
    
    dist_left_m = distance_km * 1000
    speed_ms = 0
    dt = 0.1 # 10 uppdateringar per sekund för precision
    g = 9.82
    
    steps = []
    # Vi kör loopen tills sträckan är 0 eller batteriet tomt
    while dist_left_m > 0 and battery > 0 and len(steps) < 5000:
        angle_rad = math.radians(angle)
        
        # 1. Beräkna krafter (N)
        f_gravity = weight * g * math.sin(angle_rad)
        f_friction = friction_coeff * weight * g * math.cos(angle_rad)
        f_resistance = f_gravity + f_friction
        
        # 2. Acceleration (a = F/m)
        f_net = motor_force - f_resistance
        accel = f_net / weight
        
        # 3. Uppdatera rörelse
        speed_ms += accel * dt
        speed_ms = max(0, min(speed_ms, max_speed_ms))
        
        if speed_ms == 0 and f_net < 0: break # Traktorn orkar inte
        
        dist_left_m -= speed_ms * dt
        
        # 4. Förbrukning (Baserat på effekt P = F * v)
        # Vi räknar om wattsekunder till batteriprocent
        power_w = max(100, f_resistance * speed_ms) 
        battery -= (power_w / (machine.get("volt", 48) * 500)) * dt
        
        steps.append({
            "speed": round(speed_ms * 3.6, 1),
            "battery": round(max(0, battery), 1),
            "dist_km": round(dist_left_m / 1000, 2),
            "f_grav": round(f_gravity, 0),
            "f_fric": round(f_friction, 0)
        })
    return steps 