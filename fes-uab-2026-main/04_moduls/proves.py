 
import conversions as conv
temperatures = [-10.0, 0.0, 25.0]
tensions_mv = [0, 3300, 5000]
kelvin = []
volts = []
for temp in temperatures:
    conv.celsius_a_kelvin(temp)
    kelvin.append(conv.celsius_a_kelvin(temp))
for mv in tensions_mv:
    conv.milivolts_a_volts(mv)
    volts.append(conv.milivolts_a_volts(mv))
print (kelvin)
print (volts)