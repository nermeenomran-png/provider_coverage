import numpy as np
import pandas as pd

# add pricing index
def haversine(lat1, lon1, lat2, lon2):
    """
    Calculate the great circle distance between two points 
    on the earth (specified in decimal degrees)
    """
    # convert decimal degrees to radians 
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])

    # haversine formula 
    dlon = lon2 - lon1 
    dlat = lat2 - lat1 
    a = np.sin(dlat/2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon/2)**2
    c = 2 * np.arcsin(np.sqrt(a)) 

    # Radius of earth in kilometers is 6371
    km = 6371 * c
    # Convert kilometers to miles
    miles = km * 0.621371
    return miles

class ProximityAnalyzer:
    def nearest_providers(self, census_data, providers_data):
        """
        For each census area, find the nearest provider and calculate the distance.
        """
        results = []
        for _, census_row in census_data.iterrows():
            min_distance = float('inf')
            nearest_provider = None
            for _, provider_row in providers_data.iterrows():
                distance = haversine(census_row['Latitude'], census_row['Longitude'],
                                     provider_row['Latitude'], provider_row['Longitude'])
                if distance < min_distance:
                    min_distance = distance
                    nearest_provider = provider_row
            results.append({
                'Census Area': census_row['Area Name'],
                'Nearest Provider': nearest_provider['Provider Name'],
                'Distance (miles)': min_distance
            })
        return results
    
    def within_radius(self, census_data, providers_data, radius):
        """
        For each census area, find all providers within the specified radius.
        """
        results = []
        for _, census_row in census_data.iterrows():
            nearby_providers = []
            for _, provider_row in providers_data.iterrows():
                distance = haversine(census_row['Latitude'], census_row['Longitude'],
                                     provider_row['Latitude'], provider_row['Longitude'])
                if distance <= radius:
                    nearby_providers.append(provider_row['Provider Name'])
            results.append({
                'Census Area': census_row['Area Name'],
                'Nearby Providers': nearby_providers,
                'Count': len(nearby_providers)
            })
        return results
    
    def distance_matrix(self, census_data, providers_data):
        """
        Create a distance matrix between all census areas and providers.
        """
        distance_matrix = pd.DataFrame(index=census_data['Area Name'], columns=providers_data['Provider Name'])
        for _, census_row in census_data.iterrows():
            for _, provider_row in providers_data.iterrows():
                distance = haversine(census_row['Latitude'], census_row['Longitude'],
                                     provider_row['Latitude'], provider_row['Longitude'])
                distance_matrix.at[census_row['Area Name'], provider_row['Provider Name']] = distance
        return distance_matrix
    
    def coverage(self, census_data, providers_data, radius):
        """
        For each provider, find all census areas within the specified radius.
        """
        results = []
        for _, provider_row in providers_data.iterrows():
            covered_areas = []
            for _, census_row in census_data.iterrows():
                distance = haversine(census_row['Latitude'], census_row['Longitude'],
                                     provider_row['Latitude'], provider_row['Longitude'])
                if distance <= radius:
                    covered_areas.append(census_row['Area Name'])
            results.append({
                'Provider': provider_row['Provider Name'],
                'Covered Areas': covered_areas,
                'Count': len(covered_areas)
            })
        return results
    
    class Slicer: 

        def slice_by_distance(self, census_data, providers_data, distance_threshold):
            """
            Slice the census areas based on a distance threshold to the nearest provider.
            """
            sliced_areas = []
            for _, census_row in census_data.iterrows():
                min_distance = float('inf')
                for _, provider_row in providers_data.iterrows():
                    distance = haversine(census_row['Latitude'], census_row['Longitude'],
                                         provider_row['Latitude'], provider_row['Longitude'])
                    if distance < min_distance:
                        min_distance = distance
                if min_distance <= distance_threshold:
                    sliced_areas.append(census_row['Area Name'])
            return sliced_areas
        
        def slice_by_state(self, census_data, state_name):
            """
            Slice the census areas based on a specific state.
            """
            sliced_areas = census_data[census_data['State'] == state_name]
            return sliced_areas
        
        def slice_by_specialty(self, census_data, specialty_name):
            """
            Slice the census areas based on a specific specialty.
            """
            sliced_areas = census_data[census_data['Specialty'] == specialty_name]
            return sliced_areas
        
        def slice_by_distance_bucket(self, census_data, providers_data, distance_buckets):
            """
            Slice the census areas into buckets based on distance to the nearest provider.
            distance_buckets should be a list of tuples (min_distance, max_distance).
            """
            bucketed_areas = {f"{min_dist}-{max_dist}": [] for min_dist, max_dist in distance_buckets}
            for _, census_row in census_data.iterrows():
                min_distance = float('inf')
                for _, provider_row in providers_data.iterrows():
                    distance = haversine(census_row['Latitude'], census_row['Longitude'],
                                         provider_row['Latitude'], provider_row['Longitude'])
                    if distance < min_distance:
                        min_distance = distance
                for min_dist, max_dist in distance_buckets:
                    if min_dist <= min_distance < max_dist:
                        bucketed_areas[f"{min_dist}-{max_dist}"].append(census_row['Area Name'])
                        break
            return bucketed_areas