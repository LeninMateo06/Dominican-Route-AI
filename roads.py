import math

from provinces import provinces


# ==================================================
# ROAD TYPE FACTORS
# ==================================================

ROAD_FACTORS = {
    "urban": 1.15,
    "highway": 1.18,
    "primary": 1.25,
    "secondary": 1.35,
    "mountain": 1.50
}


# ==================================================
# GEOGRAPHIC DISTANCE
# ==================================================

def geographic_distance(province1, province2):
    lat1, lon1 = provinces[province1]
    lat2, lon2 = provinces[province2]

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    latitude_difference = lat2 - lat1
    longitude_difference = lon2 - lon1

    a = (
        math.sin(latitude_difference / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(longitude_difference / 2) ** 2
    )

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    earth_radius = 6371

    return earth_radius * c


# ==================================================
# ESTIMATED ROAD DISTANCE
# ==================================================

def road_distance(province1, province2, road_type):
    straight_distance = geographic_distance(
        province1,
        province2
    )

    factor = ROAD_FACTORS[road_type]

    estimated_distance = straight_distance * factor

    # Round up to nearest 5 km
    return math.ceil(estimated_distance / 5) * 5


# ==================================================
# ROAD CONNECTIONS
# ==================================================

road_connections = [

    # ==================================================
    # GREATER SANTO DOMINGO
    # ==================================================

    (
        "Distrito Nacional",
        "Santo Domingo",
        "urban",
        "Greater Santo Domingo road network"
    ),


    # ==================================================
    # AUTOPISTA DUARTE
    # Santo Domingo -> Santiago
    # ==================================================

    (
        "Santo Domingo",
        "San Cristobal",
        "highway",
        "Autopista 6 de Noviembre / Autopista Duarte"
    ),

    (
        "San Cristobal",
        "Monseñor Nouel",
        "highway",
        "Autopista Duarte"
    ),

    (
        "Monseñor Nouel",
        "La Vega",
        "highway",
        "Autopista Duarte"
    ),

    (
        "La Vega",
        "Santiago",
        "highway",
        "Autopista Duarte"
    ),

    (
        "Santiago",
        "Valverde",
        "highway",
        "Autopista Joaquín Balaguer"
    ),

    (
        "Valverde",
        "Monte Cristi",
        "primary",
        "Carretera Mao-Monte Cristi"
    ),


    # ==================================================
    # NORTHWEST
    # ==================================================

    (
        "Valverde",
        "Santiago Rodríguez",
        "primary",
        "Carretera Mao-Sabaneta"
    ),

    (
        "Santiago Rodríguez",
        "Dajabón",
        "primary",
        "Carretera Sabaneta-Dajabón"
    ),

    (
        "Dajabón",
        "Monte Cristi",
        "primary",
        "Carretera Dajabón-Monte Cristi"
    ),


    # ==================================================
    # PUERTO PLATA / NORTH
    # ==================================================

    (
        "Santiago",
        "Puerto Plata",
        "primary",
        "Carretera Navarrete-Puerto Plata"
    ),

    (
        "Puerto Plata",
        "Espaillat",
        "mountain",
        "Carretera Jamao al Norte"
    ),


    # ==================================================
    # CIBAO / NORTHEAST
    # ==================================================

    (
        "La Vega",
        "Espaillat",
        "primary",
        "Carretera La Vega-Moca"
    ),

    (
        "Espaillat",
        "Hermanas Mirabal",
        "primary",
        "Carretera Moca-Salcedo"
    ),

    (
        "Hermanas Mirabal",
        "Duarte",
        "primary",
        "Carretera Salcedo-San Francisco de Macorís"
    ),

    (
        "Monseñor Nouel",
        "Sánchez Ramírez",
        "primary",
        "Carretera Bonao-Cotuí"
    ),

    (
        "Sánchez Ramírez",
        "Duarte",
        "primary",
        "Carretera Cotuí-San Francisco de Macorís"
    ),

    (
        "Duarte",
        "María Trinidad Sánchez",
        "primary",
        "Circuito Vial Bajo Yuna"
    ),

    (
        "María Trinidad Sánchez",
        "Samaná",
        "primary",
        "Carretera Nagua-Samaná"
    ),


    # ==================================================
    # AUTOVÍA DEL NORDESTE
    # Santo Domingo -> Samaná
    # ==================================================

    (
        "Santo Domingo",
        "Monte Plata",
        "highway",
        "Autovía del Nordeste / Juan Pablo II"
    ),

    (
        "Monte Plata",
        "Duarte",
        "highway",
        "Autovía del Nordeste"
    ),


    # ==================================================
    # SOUTH
    # ==================================================

    (
        "San Cristobal",
        "Peravia",
        "highway",
        "Carretera Sánchez / Circunvalación de Baní"
    ),

    (
        "Peravia",
        "Azua",
        "highway",
        "Carretera Sánchez / Circunvalación de Azua"
    ),

    (
        "Azua",
        "San Juan",
        "primary",
        "Carretera Azua-San Juan"
    ),

    (
        "San Juan",
        "Elías Piña",
        "primary",
        "Carretera San Juan-Comendador"
    ),


    # ==================================================
    # SAN JOSÉ DE OCOA
    # ==================================================

    (
        "Peravia",
        "San José de Ocoa",
        "primary",
        "Cruce de Ocoa-San José de Ocoa"
    ),

    (
        "San José de Ocoa",
        "Monseñor Nouel",
        "mountain",
        "Corredor Ecológico Padre Luis King"
    ),


    # ==================================================
    # SOUTHWEST
    # ==================================================

    (
        "Azua",
        "Barahona",
        "primary",
        "Carretera Azua-Barahona"
    ),

    (
        "Barahona",
        "Baoruco",
        "primary",
        "Carretera Barahona-Neiba"
    ),

    (
        "Baoruco",
        "Independencia",
        "primary",
        "Carretera Neiba-Jimaní"
    ),

    (
        "Barahona",
        "Pedernales",
        "primary",
        "Carretera Barahona-Enriquillo-Pedernales"
    ),


    # ==================================================
    # EAST
    # ==================================================

    (
        "Santo Domingo",
        "San Pedro de Macoris",
        "highway",
        "Autopista Las Américas / Autovía del Este"
    ),

    (
        "San Pedro de Macoris",
        "La Romana",
        "highway",
        "Carretera San Pedro-La Romana"
    ),

    (
        "La Romana",
        "La Altagracia",
        "highway",
        "Autopista del Coral"
    ),


    # ==================================================
    # EASTERN INTERIOR
    # ==================================================

    (
        "Monte Plata",
        "Hato Mayor",
        "primary",
        "Carretera Bayaguana-Hato Mayor"
    ),

    (
        "Hato Mayor",
        "El Seibo",
        "primary",
        "Carretera Hato Mayor-El Seibo"
    ),

    (
        "Hato Mayor",
        "San Pedro de Macoris",
        "primary",
        "Carretera Hato Mayor-San Pedro"
    ),

    (
        "El Seibo",
        "La Altagracia",
        "primary",
        "Carretera El Seibo-Higüey"
    ),

    (
        "El Seibo",
        "La Romana",
        "primary",
        "Carretera El Seibo-La Romana"
    )
]


# ==================================================
# CREATE ROADS DICTIONARY
# ==================================================

roads = {
    province: {}
    for province in provinces
}


# ==================================================
# EXTRA ROAD INFORMATION
# ==================================================

road_info = {}


# ==================================================
# BUILD ROAD NETWORK
# ==================================================

for province1, province2, road_type, road_name in road_connections:

    distance = road_distance(
        province1,
        province2,
        road_type
    )

    # Add connection in both directions
    roads[province1][province2] = distance
    roads[province2][province1] = distance

    # Save road information
    road_info[(province1, province2)] = {
        "name": road_name,
        "type": road_type,
        "distance": distance
    }

    road_info[(province2, province1)] = {
        "name": road_name,
        "type": road_type,
        "distance": distance
    }