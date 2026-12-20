import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# INPUT 1: Queue Length
queue_length = ctrl.Antecedent(
    np.arange(0, 51, 1), 'queue_length'
)

# INPUT 2: Service Speed
service_speed = ctrl.Antecedent(
    np.arange(0, 11, 1), 'service_speed'
)

# OUTPUT: Waiting Time
waiting_time = ctrl.Consequent(
    np.arange(0, 31, 1), 'waiting_time'
)

# MEMBERSHIP FUNCTIONS FOR QUEUE LENGTH

queue_length['low'] = fuzz.trimf(
    queue_length.universe, [0, 0, 15]
)

queue_length['medium'] = fuzz.trimf(
    queue_length.universe, [10, 25, 40]
)

queue_length['high'] = fuzz.trimf(
    queue_length.universe, [30, 50, 50]
)


# MEMBERSHIP FUNCTIONS FOR SERVICE SPEED

service_speed['slow'] = fuzz.trimf(
    service_speed.universe, [0, 0, 4]
)

service_speed['moderate'] = fuzz.trimf(
    service_speed.universe, [2, 5, 8]
)

service_speed['fast'] = fuzz.trimf(
    service_speed.universe, [6, 10, 10]
)


# MEMBERSHIP FUNCTIONS FOR WAITING TIME

waiting_time['short'] = fuzz.trimf(
    waiting_time.universe, [0, 0, 8]
)

waiting_time['moderate'] = fuzz.trimf(
    waiting_time.universe, [5, 11, 17]
)

waiting_time['long'] = fuzz.trimf(
    waiting_time.universe, [14, 21, 26]
)

waiting_time['very_long'] = fuzz.trimf(
    waiting_time.universe, [23, 30, 30]
)


# RULE 1
rule1 = ctrl.Rule(
    queue_length['low'] & service_speed['slow'],
    waiting_time['moderate']
)

# RULE 2
rule2 = ctrl.Rule(
    queue_length['low'] & service_speed['moderate'],
    waiting_time['short']
)

# RULE 3
rule3 = ctrl.Rule(
    queue_length['low'] & service_speed['fast'],
    waiting_time['short']
)

# RULE 4
rule4 = ctrl.Rule(
    queue_length['medium'] & service_speed['slow'],
    waiting_time['long']
)

# RULE 5
rule5 = ctrl.Rule(
    queue_length['medium'] & service_speed['moderate'],
    waiting_time['moderate']
)

# RULE 6
rule6 = ctrl.Rule(
    queue_length['medium'] & service_speed['fast'],
    waiting_time['short']
)

# RULE 7
rule7 = ctrl.Rule(
    queue_length['high'] & service_speed['slow'],
    waiting_time['very_long']
)

# RULE 8
rule8 = ctrl.Rule(
    queue_length['high'] & service_speed['moderate'],
    waiting_time['long']
)

# RULE 9
rule9 = ctrl.Rule(
    queue_length['high'] & service_speed['fast'],
    waiting_time['moderate']
)


# CREATE FUZZY CONTROL SYSTEM

waiting_time.defuzzify_method = 'centroid'

queue_control = ctrl.ControlSystem([
    rule1, rule2, rule3,
    rule4, rule5, rule6,
    rule7, rule8, rule9
])

# CREATE SIMULATION

queue_simulation = ctrl.ControlSystemSimulation(
    queue_control
)

def calculate_waiting_time(queue, speed):

    # Set input values
    queue_simulation.input['queue_length'] = queue
    queue_simulation.input['service_speed'] = speed

    # Perform fuzzy calculations
    queue_simulation.compute()

    # Get final output
    result = queue_simulation.output['waiting_time']

    return result

def get_recommendation(wait_time):

    if wait_time <= 8:
        return "Short Wait", "Good time to visit the canteen."

    elif wait_time <= 15:
        return "Moderate Wait", "You can visit, but expect some waiting."

    elif wait_time <= 23:
        return "Long Wait", "Consider visiting after some time."

    else:
        return "Very Long Wait", "The canteen is crowded. Visit later."