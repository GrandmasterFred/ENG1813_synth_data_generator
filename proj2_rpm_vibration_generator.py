''' 
each drone has an ideal RPM value. each drone has a few rpm tests, where it ramps up from nothing, and then up to maximum value. The task would be to find the idea RPM value for each drone where it has the least vibration 

each drone has a baseline level of vibration, it will never have zero vibration. 

at lower speeds, the vibrations are less obvious, but at higher speeds, the vibrations are higher of course 

'''

# setting the random seed 
import matplotlib.pyplot as plt
import random 
from fred_utils import *
import os
import math

RPM_MAX = 25000   # max and min rpms that exist 
RPM_MIN = 10000   

VIB_SCALE_FACTOR = 2 # used in vibration scale = 1 + (n/25000) * scale factor. The faster the drone is, the more vibrations it will have for sure 

VIB_BASELINE = 100

FULL_RANGE = range(RPM_MIN, RPM_MAX, 300)

GLOBAL_SEED = random.randint(0,9999)    # this can be changed to set the seed to re-generate everything 
random.seed(GLOBAL_SEED)

ideal_rpm = (random.uniform(RPM_MIN, RPM_MAX) + random.uniform(RPM_MIN, RPM_MAX))/2
non_ideal_rpm1 = ideal_rpm + (RPM_MAX-ideal_rpm) * random.uniform(0.19, 1)   # to get a non-ideal rpm at high range  
non_ideal_rpm2 = ideal_rpm - (ideal_rpm-ideal_rpm) * random.uniform(0.1, 1)   # to get a non-ideal rpm at low range 
print(f'ideal_rpm: {ideal_rpm}, nonidea1 {non_ideal_rpm1}, nonideal2{non_ideal_rpm2}')

# creates a folder 
save_path = create_unique_folder("proj2_synth_vib_data")


def similarity_multiplier(a, b, scale=700):
    diff = abs(a - b)
    # Base of 1.0 + up to 0.5 bonus when values are close
    return 1.0 + 0.2 / (1 + (diff / scale))

# creates variables and gets ready 

log_timestamp = []
log_rpm = []
log_vib = []

timestamp = 0
for rpms in FULL_RANGE:
    current_rpm = int(round(rpms*return_jitter_value(), 0))
    # baseline vibration levels 
    baseline_vib = round(VIB_BASELINE * (1 + (current_rpm/RPM_MAX)*VIB_SCALE_FACTOR), 1)
    # print(baseline_vib)
    # if it is close to the ideal levels, bump down the vibrations by a factor
    # using square of value to see how close it is 
    how_close_to_ideal = min(abs(current_rpm - ideal_rpm)/5000, 0.25) + 0.75 # closer to ideal, the lower the score is, the furthur, the worse. clamped at 0.7, so that the vibrations wont really reduce to zero. range of 0.7-1

    # if it is close to the non-ideal levels, bump up the vibrations, range of 1-1.5
    how_close_to_non_ideal1 = similarity_multiplier(current_rpm, non_ideal_rpm1) * return_jitter_value()
    how_close_to_non_ideal2 = similarity_multiplier(current_rpm, non_ideal_rpm2) * return_jitter_value()
    print(how_close_to_non_ideal1)

    resulting_vib = baseline_vib * how_close_to_ideal * how_close_to_non_ideal1 * how_close_to_non_ideal2

    log_timestamp.append(timestamp)
    log_rpm.append(current_rpm)
    log_vib.append(round(resulting_vib, 1))

    timestamp = timestamp + 1 


    


lists_to_csv(csv_path=os.path.join(save_path, "output.csv"), col1=log_timestamp, col2=log_rpm, col3=log_vib, headers=["timestamp", "rpm", "vibration"])
to_save_string = f'seed: {GLOBAL_SEED} ideal_rpm: {ideal_rpm}, nonidea1 {non_ideal_rpm1}, nonideal2{non_ideal_rpm2}'
save_text_to_file(text=to_save_string, file_path=os.path.join(save_path, "info.txt"))

if True:
    plt.plot(log_vib)
    plt.title("My List of Values")
    plt.xlabel("Index")
    plt.ylabel("Value")
    plt.show()