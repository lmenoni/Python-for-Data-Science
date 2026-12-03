# print(x.strftime("%b %d %Y"))
import datetime as dt
import time as t

# Printing seconds from epoch
rawSeconds = t.time()
formattedSeconds = f"{rawSeconds:,.4f}"
scientificSeconds = f"{rawSeconds:.2E}"
print("Seconds since January 1, 1970:", formattedSeconds, "or" , scientificSeconds, "in scientific notation")

# Printing the date
current_time = dt.datetime.now()
print(current_time.strftime("%b %d %Y"))