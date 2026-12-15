''' 
this file generates data characteristics for 3 different battery classifications 
    good 
    mid
    bad

where they refer to the amount of charge they can hold before it goes kaput. I will be simulating this with a "discharge value" variable. This variable controls how much charge is spent per active timestamp. 

The battery could be in use, or it could be idle, and the students would have to figure out what the state of the battery is in based on that. 

The output of this file would be a pair of files 
    a log file of all the variables, random seed used, and parameters used to generate the csv file 
    a csv file with
        timestamp, voltage, and battery usage type (idle, or heavy drain)

'''

# setting the random seed 
import random 

battery_health = random.random()    # health between 0 and 0.99, where higher is better health

random_jitter = random.uniform(0.9, 0.99) # to help make the readings slightly off 

print(f'
      battery_health: {battery_health}')