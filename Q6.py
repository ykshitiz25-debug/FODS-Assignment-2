def search_country(countries, target):
    for i in range(len(countries)):
        if countries[i] == target:
            return i
    return "Not Found in List"

country_list = ["USA", "India", "China", "Brazil", "Russia"]
search = input("Enter country to search: ")
print(search_country(country_list, search))