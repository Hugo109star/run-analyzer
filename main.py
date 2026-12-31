from fitparse import FitFile
import sys

activity = FitFile("data/activity.fit")

timestamps = []
heart_rates = []
enhanced_speed = []

for record in activity.get_messages("record"):
    values = record.get_values()
    timestamps.append(values["timestamp"])
    heart_rates.append(values["heart_rate"])
    enhanced_speed.append(values["enhanced_speed"])

#print(len(timestamps))
#print(len(heart_rates))
#print(len(enhanced_speed))

#elap_time = timestamps[-1] - timestamps[0]
#print(elap_time)

intervals = []

for i in range(len(timestamps) - 1):
    difference = timestamps[i + 1] - timestamps[i]
    seconds = difference.total_seconds()
    intervals.append(seconds)

#print("Total seconds: ", sum(intervals))
#print("Number of intervals: ", len(intervals))
#print("Longest interval: ", max(intervals))
#print("Unique intervals", sorted(set(intervals)))

low_time = 0
mod_time = 0
high_time = 0
unknown_time = 0

max_gap = 10

for i in range(len(intervals)):
    if intervals[i] > max_gap:
        unknown_time += intervals[i]
    elif heart_rates[i] < low_threshold:
        low_time += intervals[i]
    elif heart_rates[i] < mod_threshold:
        mod_time += intervals[i]
    else:
        high_time += intervals[i]

total_time_classified = low_time + mod_time + high_time
total_time = total_time_classified + unknown_time

if total_time == sum(intervals) and total_time > 0:
    print("Totals match")
else:
    print("Insufficient data for meaningful analysis")
    sys.exit(1)

low_percentage = (low_time / total_time) * 100
mod_percentage = (mod_time / total_time) * 100
high_percentage = (high_time / total_time) * 100
unknown_percentage = (unknown_time / total_time) * 100

if total_time_classified > 0:
    low_percentage_classified = (low_time / total_time_classified) * 100
    mod_percentage_classified = (mod_time / total_time_classified) * 100
    high_percentage_classified = (high_time / total_time_classified) * 100
else:
    print("Insufficient data for meaningful analysis")

coverage = total_time_classified / total_time
coverage_percentage = coverage * 100