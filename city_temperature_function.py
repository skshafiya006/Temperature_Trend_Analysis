#Shaik Shafiya Tabassum EE24B144

# Implement the functions defined below to form a useful
# set of library functions.  Sometimes also called
# an Application Programming Interface or API

import csv

# The two functions below are given as useful examples to start with
def get_city_temperatures(filename, city_name):
    """
    Extract temperature data for a specific city from CSV file.

    Parameters:
    filename (str): Path to the CSV file
    city_name (str): Name of the city to extract data for

    Returns:
    dict: Dictionary mapping 'YYYY-MM' to temperature (float)
          Returns empty dict if city not found
    """
    temperature_data = {}

    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            # Check if this row matches our city
            if row['City'] == city_name:
                # Extract year-month from date (format: 1849-01-01 -> 1849-01)
                date_str = row['dt']
                year_month = date_str[:7]  # Take first 7 characters (YYYY-MM)

                # Get temperature, handle missing values
                temp_str = row['AverageTemperature']
                if temp_str and temp_str.strip():  # Check if not empty
                    try:
                        temperature = float(temp_str)
                        temperature_data[year_month] = temperature
                    except ValueError:
                        # Skip rows with invalid temperature data
                        continue

    return temperature_data


def get_available_cities(filename, limit=None):
    """
    Get list of unique cities in the dataset.

    Parameters:
    filename (str): Path to the CSV file
    limit (int): Maximum number of cities to return (None for all)

    Returns:
    list: List of unique city names
    """
    cities = set()

    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            cities.add(row['City'])
            if limit and len(cities) >= limit:
                break

    return sorted(list(cities))


# =============================================================================
# ASSIGNMENT: Build a Temperature Data API
# =============================================================================
# Students should implement these 5 functions to create a complete API

def find_temperature_extremes(filename, city_name):
    """
    Find the hottest and coldest months on record for a city.

    Parameters:
    filename (str): Path to the CSV file
    city_name (str): Name of the city

    Returns:
    dict: {
        'hottest': {'date': 'YYYY-MM', 'temperature': float},
        'coldest': {'date': 'YYYY-MM', 'temperature': float}
    }
    """
    # TODO: implementation here

    if city_name not in get_available_cities(filename):
        raise ValueError(f"City {city_name} not found in the dataset")

    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        temp_extremes = {
            'hottest': None,
            'coldest': None
        }

        for row in reader:
            if row['City'] == city_name :
                temp_str = row['AverageTemperature']
                if temp_str and temp_str.strip():  # Check if not empty
                    try:
                        temp = float(temp_str)
                        year_month = row['dt'][:7]
                    except ValueError:
                        # Skip rows with invalid temperature data
                        continue

                    # initialize extremes on first valid city row
                    if temp_extremes['hottest'] is None:
                        temp_extremes['hottest'] = {'date': year_month, 'temperature': temp}
                        temp_extremes['coldest'] = {'date': year_month, 'temperature': temp}
                    else:
                        if temp > temp_extremes['hottest']['temperature']:
                            temp_extremes['hottest'] = {'date': year_month, 'temperature': temp}

                        if temp < temp_extremes['coldest']['temperature']:
                            temp_extremes['coldest'] = {'date': year_month, 'temperature': temp}

        return temp_extremes

# Helper Function to calculate average temperature:
def calculate_average(rows, city, filter_func):
    """
    Calculate average temperature and count for a given city,
    using a filter function to select rows. (so that we can use it for both
    seasonal average and for decade average)

    Parameters:
    rows (list of dict): Data rows
    city (str): City name
    filter_func (function): gives boolean value to check if we need to consider a particular row or not

    Returns:
    (avg_temp, count)
    """

    total, count = 0, 0
    for row in rows:
        if row['City'] == city and filter_func(row):
            temp_str = row['AverageTemperature']
            if temp_str and temp_str.strip():       #to check for empty strings
                try:
                    total += float(temp_str)
                    count += 1
                except ValueError:   #for invalid entries
                    continue
    if count == 0:
        raise ValueError(f"Required data not found for the city '{city}'.")
    return total / count, count

def get_seasonal_averages(filename, city_name, season):
    """
    Calculate average temperature for a specific season across all years.
    Never mind that Chennai only has Hot, Hotter and Hottest...

    Parameters:
    filename (str): Path to the CSV file
    city_name (str): Name of the city
    season (str): 'spring', 'summer', 'fall', or 'winter'

    Returns:
    dict: {
        'city': str,
        'season': str,
        'average_temperature': float
    }

    Assume: Spring = Mar,Apr,May; Summer = Jun,Jul,Aug;
          Fall = Sep,Oct,Nov; Winter = Dec,Jan,Feb
    """
    # TODO: Your implementation here


    season_months = {
        'spring': [3, 4, 5],
        'summer': [6, 7, 8],
        'fall': [9, 10, 11],
        'winter': [12, 1, 2]
    }

    # Validate season input
    if season.lower() not in season_months:
        raise ValueError("Invalid season entered! Choose from spring, summer, fall, winter.")

    if city_name not in get_available_cities(filename):
        raise ValueError(f"City {city_name} not found in the dataset")

    months = season_months[season.lower()]
    sum_temp, count = 0, 0

    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        rows=list(reader)

        def func_check(row):
            month = int(row['dt'][5:7])  #extract month from YYYY-MM-DD
            if month in months:
                return True
            else:
                return False

        avg_temp, count = calculate_average(rows,city_name,func_check)

         # Here instead of defining a new function 'func_check' we can directly pass
         # ' lambda r: int(r['dt'][5:7]) in months ' as argument
    seasonal_avg={
        'city':city_name,
        'season':season,
        'average_temperature':avg_temp
    }
    return seasonal_avg


def compare_decades(filename, city_name, decade1, decade2):
    """
    Compare average temperatures between two decades for a city.

    Parameters:
    filename (str): Path to the CSV file
    city_name (str): Name of the city
    decade1 (int): First decade (e.g., 1980 for 1980s)
    decade2 (int): Second decade (e.g., 2000 for 2000s)

    Returns:
    dict: {
        'city': str,
        'decade1': {'period': '1980s', 'avg_temp': float, 'data_points': int},
        'decade2': {'period': '2000s', 'avg_temp': float, 'data_points': int},
        'difference': float,
        'trend': str  # 'warming', 'cooling', or 'stable'
    }

    """
    # TODO: Your implementation here
    if decade1<0 or decade2<0:
        raise ValueError("Invalid entry for decade")

    # check if decade is multiple of 10 or not:
    if decade1 % 10 != 0 or decade2 % 10 != 0:
        raise ValueError("Decades must be multiples of 10 (e.g., 1980, 1990, 2000).")

    if city_name not in get_available_cities(filename):
        raise ValueError(f"City {city_name} not found in the dataset")

    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        rows=list(reader)

        avg1, count1 = calculate_average(
            rows,
            city_name,
            lambda r: decade1 <= int(r['dt'][:4]) < decade1 + 10
        )

        avg2, count2 = calculate_average(
            rows,
            city_name,
            lambda r: decade2 <= int(r['dt'][:4]) < decade2 + 10
        )

    diff = avg2 - avg1
    if decade2 > decade1:
        if diff>0:
            trend='warming'
        elif diff<0:
            trend='cooling'
        else:
            trend='stable'
    else:
        if diff>0:
            trend='cooling'
        elif diff<0:
            trend='warming'
        else:
            trend='stable'

    comparison_decades = {
        'city': city_name,
        'decade1': {'period': str(decade1)+'s', 'avg_temp': avg1, 'data_points': count1},
        'decade2': {'period': str(decade2)+'s', 'avg_temp': avg2, 'data_points': count2},
        'difference': diff,
        'trend': trend
    }

    return comparison_decades


def find_similar_cities(filename, target_city, tolerance=2.0):
    """
    Find cities with similar average temperatures to the target city.

    Parameters:
    filename (str): Path to the CSV file
    target_city (str): Reference city name
    tolerance (float): Temperature difference threshold in °C

    Returns:
    dict: {
        'target_city': str,
        'target_avg_temp': float,
        'similar_cities': [
            {'city': str, 'country': str, 'avg_temp': float, 'difference': float}
        ],
        'tolerance': float
    }

    """
    # TODO: Your implementation here

    if tolerance < 0:
        raise ValueError("Tolerance must be a non-negative number.")

    if target_city not in get_available_cities(filename):
        raise ValueError(f"City {target_city} not found in the dataset")

    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        rows=list(reader)

        target_avg = calculate_average(rows, target_city, lambda r: True)[0]

        avg_temp_dict = {}
        for row in rows:
            city = row['City']
            country = row['Country']
            if city not in avg_temp_dict:  # to avoid recomputing repeatedly
                try:
                    avg_temp = calculate_average(rows, city, lambda r:True)[0]
                    avg_temp_dict[city] = (avg_temp, country)
                except ValueError:
                    continue

        similar_cities = []
        for city, (avg_temp, country) in avg_temp_dict.items():
            if city != target_city:
                diff = abs(target_avg - avg_temp)
                if diff <= tolerance:
                    similar_cities.append({
                        'city': city,
                        'country': country,
                        'avg_temp': avg_temp,
                        'difference': diff
                    })

        similar_cities_dict={
            'target_city': target_city,
            'target_avg_temp': target_avg,
            'similar_cities': similar_cities,
            'tolerance': tolerance
        }

    return similar_cities_dict


def get_temperature_trends(filename, city_name, window_size=5):
    """
    Calculate temperature trends using moving averages and identify patterns.

    Parameters:
    filename (str): Path to the CSV file
    city_name (str): Name of the city
    window_size (int): Number of years for moving average calculation

    Returns:
    dict: {
        'city': str,
        'raw_annual_data': {'YYYY': float},  # Annual averages
        'moving_averages': {'YYYY': float},  # Moving averages
        'trend_analysis': {
            'overall_slope': float,  # °C per year
            'warming_periods': [{'start': year, 'end': year, 'rate': float}],
            'cooling_periods': [{'start': year, 'end': year, 'rate': float}]
        }
    }

    """
    # TODO: Your implementation here
    if city_name not in get_available_cities(filename):
        raise ValueError(f"City {city_name} not found in the dataset")

    raw_annual_data={}
    moving_averages={}
    with open(filename,'r', encoding='utf-8') as file:
        reader=csv.DictReader(file)
        rows=list(reader)

        years=[]
        for row in rows:
            year=row['dt'][:4]
            if year and year.strip():
                try:
                    if row['City']==city_name and year not in years:
                        annual_avg=calculate_average(rows,city_name,lambda r:r['dt'][:4]==year)[0]
                        raw_annual_data[year]=annual_avg
                        years.append(year)
                except ValueError:
                    continue

        for year in years:
            total,count=0,0
            for i in range(window_size):
                j=str(int(year)-i)    #to get the other years in the window_size range
                if j in years:
                    total+=raw_annual_data[j]
                    count+=1
            moving_averages[year]=total/count

        years_sorted = sorted(int(y) for y in years)

        x_values = years_sorted
        y_values = [moving_averages[str(y)] for y in years_sorted]

        # calculate slope (°C per year)
        n = len(x_values)
        if n == 0:
            raise ValueError("No data available to compute slope")
        else:
            x_mean = sum(x_values) / n
            y_mean = sum(y_values) / n

            # either version works
            num = sum((x_values[i] - x_mean) * (y_values[i] - y_mean) for i in range(n))
            den = sum((x - x_mean) ** 2 for x in x_values)

            overall_slope = num / den if den != 0 else 0.0  # slope undefined if den=0

        """
        For the slope using numpy :
        import numpy as np
        all_years=np.array([int(y) for y in sorted(years)])
        all_temps=np.array([moving_averages[year] for year in sorted(years)])

        Slope using Linear Regression (Least Squares method):
        A=np.vstack([all_years,np.ones(len(all_years))]).T
        coefficients,residuals,rank,s=np.linalg.lstsq(A,all_temps,rcond=None)
        slope,intercept=coefficients
        
        Can also use polyfit to find the slope:
        slope,intercept=np.polyfit(all_years,all_temps,1)

        #To plot the graph (graph shown in the report):

        import matplotlib.pyplot as plt
        linear_lambda=lambda x,m,b: m*x+b
        plt.figure()
        plt.plot(all_years,all_temps,all_years,linear_lambda(all_years,slope,intercept))
        plt.xlabel("Year")
        plt.ylabel("Moving Average Temperature (°C)")
        plt.title(f"Avg Temp vs Year Graph for {city_name}")
        plt.show()
        """

        # For trend_analysis:
        temps = list(moving_averages.values())

        warming_periods = []
        cooling_periods = []

        start_year = int(years[0])
        start_temp = temps[0]
        current_trend = None  # 'warming' or 'cooling'

        for i in range(1, len(years)):
            year, temp = int(years[i]), temps[i]
            prev_year, prev_temp = int(years[i - 1]), temps[i - 1]

            if temp > prev_temp:
                trend = "warming"
            elif temp < prev_temp:
                trend = "cooling"
            else:
                trend = current_trend  # no change, so continue last trend

            # If trend changes, we need to close the period and calculate the rate
            if current_trend and trend != current_trend:
                rate = (prev_temp - start_temp) / (prev_year - start_year)
                period = {"start": start_year, "end": prev_year, "rate": rate}
                if current_trend == "warming":
                    warming_periods.append(period)
                else:
                    cooling_periods.append(period)

                # Start new period
                start_year, start_temp = prev_year, prev_temp

            current_trend = trend

        # Close the final segment
        if current_trend:
            rate = (temps[-1] - start_temp) / (int(years[-1]) - start_year)
            period = {"start": start_year, "end": int(years[-1]), "rate": rate}
            if current_trend == "warming":
                warming_periods.append(period)
            else:
                cooling_periods.append(period)

    temperature_trends={
        'city': city_name,
        'raw_annual_data': raw_annual_data,  # Annual averages
        'moving_averages': moving_averages,  # Moving averages
        'trend_analysis': {
            'overall_slope': overall_slope,  # °C per year
            'warming_periods': warming_periods,
            'cooling_periods': cooling_periods
        }
    }

    return temperature_trends


# =============================================================================
# TESTING CODE
# =============================================================================

def test_api_functions():
    """
    Test all API functions with sample data.
    """
    filename = 'temperature_data.csv'
    test_city = 'Madras'

    print("Testing Temperature Data API")
    print("=" * 40)

    # Test basic function
    temps = get_city_temperatures(filename, test_city)
    print(f"Basic function: Found {len(temps)} temperature records")

    # Test extremes
    extremes = find_temperature_extremes(filename, test_city)
    print(f"Extremes: Hottest = {extremes['hottest']['temperature']}°C")

    # Test seasonal averages
    summer_avg = get_seasonal_averages(filename, test_city, 'summer')
    print(f"Seasonal: Summer average = {summer_avg['average_temperature']:.1f}°C")

    # Test decade comparison
    comparison = compare_decades(filename, test_city, 1980, 2000)
    print(f"Decades: Temperature change = {comparison['difference']:.2f}°C")

    # Test similar cities
    similar = find_similar_cities(filename, test_city, tolerance=3.0)
    print(f"Similar cities: Found {len(similar['similar_cities'])} matches")

    # Test trends
    trends = get_temperature_trends(filename, test_city)
    print(f"Trends: Overall slope = {trends['trend_analysis']['overall_slope']:.4f}°C/year")


if __name__ == "__main__":
    test_api_functions()