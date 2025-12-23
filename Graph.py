#Shaik Shafiya Tabassum EE24B144

import matplotlib.pyplot as plt
import city_temperature_function

filename='temperature_data.csv'
temp_data=city_temperature_function.get_city_temperatures(filename,'Madras')
x=list(temp_data.keys()  ) #[int(year) for year in temp_data.keys()]
y=list(temp_data.values())

# Create the plot
plt.figure()
plt.plot(x, y, marker='o',linewidth=0.5)
plt.xticks(x[::120], rotation=45)
# Add labels and title
plt.xlabel("Date (YYYY-MM)")
plt.ylabel("Temperature (°C)")
plt.title("Temp vs Date(YYYY-MM) Graph for Chennai")

# Show the plot
plt.show()