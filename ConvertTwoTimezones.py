#-----------Install pytz using uv manager
#uv add pytz
#----------------------------------------

#-----------Install pytz using pip--------
#pip install pytz
#-----------------------------------------

#----------install pytz using jupyter notebook
#!pip install pytz
#----------------------------------------

import datetime
import pytz

# Define a function to convert a datetime object between two time zones
def convert_time_zone(dt, from_tz, to_tz):
    """
    Converts a datetime object from one time zone to another.

    Args:
        dt (datetime): The datetime object to convert.
        from_tz (str): The current time zone of the datetime object.
        to_tz (str): The time zone to convert the datetime object to.

    Returns:
        datetime: The converted datetime object.
    """
    # Create timezone objects
    from_tz = pytz.timezone(from_tz)
    to_tz = pytz.timezone(to_tz)

    print("from time zone:",from_tz)
    print("To time zone:",to_tz)


    #convert current time into local timezone
    ldt = from_tz.localize(dt)

    # Convert the localize datetime into 'to_tz' timezone    
    dt = ldt.astimezone(to_tz)
    return dt
#-------------In Main block--------------------------------------------------
#---------------------------------------------------------------------------

# Define a datetime object
dt = datetime.datetime(2022, 1, 1, 12, 30, 45)
print(f"Given date :{dt}")
# Define the current time zone of the datetime object
from_tz = "UTC"

# Define the time zone to convert the datetime object to
to_tz = "America/New_York"

# Convert the datetime object between the two time zones
converted_dt = convert_time_zone(dt, from_tz, to_tz)

# Print the converted datetime object
print(f"Converted Date between two time zone is:{converted_dt}")