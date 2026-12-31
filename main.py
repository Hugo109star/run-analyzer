from fitparse import FitFile

activity = FitFile("data/activity.fit")

for record in activity.get_messages("record"):
    values = record.get_values()
    print(values["timestamp"], values["heart_rate"], values["enhanced_speed"])