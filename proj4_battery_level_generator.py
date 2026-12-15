''' 
this file generates data characteristics for 3 different battery classifications 
    good 
    mid
    bad

where they refer to the amount of charge they can hold before it goes kaput. I will be simulating this with a "discharge value" variable. This variable controls how much charge is spent per active timestamp. 

The battery could be in use, or it could be idle, and the students would have to figure out what the state of the battery is in based on that. it can now also be charging 

the battery readings would start at a high voltage value, and then stop recording once it goes down to a flat level 
    4.2v to around 3.5v, where it would be flat 

The output of this file would be a pair of files 
    a log file of all the variables, random seed used, and parameters used to generate the csv file 
    a csv file with
        timestamp, voltage, and battery usage type (idle, or heavy drain)

'''

# setting the random seed 
import random 
from fred_utils import *
import os

BATT_MAX_V = 4.2        # defines what the battery starts at 
BATT_MIN_V = 3.5        # defines when the cuttoff point would be at 

BATT_DRAIN_IDLING = 0.002   # how much the voltage drops per timestep when its idly
BATT_DRAIN_USING = 0.05     # how much the voltage drops when its not idle 
BATT_DRAIN_CHARGING = -0.01

SAMPLE_STEPS = 100

GLOBAL_SEED = random.randint(0,9999)    # this can be changed to set the seed to re-generate everything 
random.seed(GLOBAL_SEED)

battery_health = random.random()    # health between 0 and 0.99, where higher is better health. The lower this is, the faster the battery will drain 

battery_drain = (8 - battery_health) / 8 # drain value, ranges between (2/3) ~ 1, higher drain means the faster the battery gets eaten 

print(f'seed: {GLOBAL_SEED}\nbattery_health: {battery_health}\n\nbattery_drain: {battery_drain}')

# creates a folder 
save_path = create_unique_folder("proj4_synth_batt_data")

# creates variables and gets ready 
batt_curr_voltage = random.uniform(BATT_MIN_V, BATT_MAX_V)
batt_cutoff_voltage = BATT_MIN_V * return_tiny_jitter_value()

log_timestamp = []
log_voltage = []
log_is_idle = []

# setsup the first action, and how long it takes 
def action_length_of_action_pair():
    # returns true or false for is it idle, and the length of the action 
    is_idle_internal = random.randint(0, 2)     # 0 is draining, 1 is idle, 2 is charging 
    if is_idle_internal == 1:       # idle 
        action_length_internal = random.randint(3, 20)
    elif is_idle_internal == 0:     # drain 
        action_length_internal = random.randint(10, 25) # dont let it idle for too long 
    elif is_idle_internal == 2:     # charging 
        action_length_internal = random.randint(15, 60)
    return is_idle_internal, action_length_internal

is_idle, action_length = action_length_of_action_pair()
timestamp = 0

# records the first timestamp 
log_timestamp.append(timestamp)
log_voltage.append(round(batt_curr_voltage*return_tiny_jitter_value(), 2))
log_is_idle.append(is_idle)

# this section starts to use the battery. It generates sections of where the drone is idle, or if the drone is under use 
while timestamp < SAMPLE_STEPS:
    if action_length <= 0:
        is_idle, action_length = action_length_of_action_pair() # rolls for a new value 
    if batt_curr_voltage < BATT_MIN_V:
        # this triggers a charging step 
        action_length = random.randint(15, 60)
        is_idle = 2 # overrides it to charging forcefully 
    # decrements the voltage based on action
    if is_idle == 1:    # idle 
        batt_curr_voltage = batt_curr_voltage - (battery_drain * BATT_DRAIN_IDLING)
    elif is_idle == 0:  # draining
        batt_curr_voltage = batt_curr_voltage - (battery_drain * BATT_DRAIN_USING)
    elif is_idle == 2:  # charging 
        batt_curr_voltage = batt_curr_voltage - (battery_drain * BATT_DRAIN_CHARGING)
    # inrement timestamp 
    timestamp = timestamp + 1 
    log_timestamp.append(timestamp)
    log_voltage.append(round(batt_curr_voltage*return_tiny_jitter_value(), 2))
    log_is_idle.append(is_idle)
    # decrements the action_lenth so that we can slowly use the values up
    action_length = action_length - 1 

lists_to_csv(csv_path=os.path.join(save_path, "output.csv"), col1=log_timestamp, col2=log_voltage, col3=log_is_idle, headers=["timestamp", "voltage", "is_idle"])
to_save_string = f'seed: {GLOBAL_SEED}\nbat health: {battery_health}\nbat drain: {battery_drain}'
save_text_to_file(text=to_save_string, file_path=os.path.join(save_path, "info.txt"))