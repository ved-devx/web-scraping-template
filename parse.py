from bs4 import BeautifulSoup

fld_path = "."
with open(f"{fld_path}/flipcart.html" , "r" , encoding = "utf-8") as f:
    content = f.read()
    
soup = BeautifulSoup(content, 'html.parser')
all_laptops = soup.find_all('div', class_='lvJbLV col-12-12')

output1 = ""
valid_laptops = 0

for laptops in all_laptops:
    # More flexible selectors
    laptop_name_details = laptops.find('div', class_='RG5Slk') or laptops.find('a', class_='wjcEIp')
    laptops_price = laptops.find("div", class_="hZ3P6w") or laptops.find("div", class_="Nx9bqj")
    
    # Find discount with multiple fallbacks
    laptop_discount = None
    discount_div = laptops.find("div", class_="HQe8jr") or laptops.find("div", class_="UkUFVc")
    if discount_div:
        laptop_discount = discount_div.find("span") or discount_div.find("div")
    
    # Find rating with fallbacks
    laptop_rating = laptops.find("div", class_="MKiFS6") or laptops.find("div", class_="XQDdHH")

    # Extract text safely
    laptop_name_details_text = laptop_name_details.get_text(strip=True) if laptop_name_details else "N/A"
    laptops_price_text = laptops_price.get_text(strip=True) if laptops_price else "N/A"
    laptop_discount_text = laptop_discount.get_text(strip=True) if laptop_discount else "N/A"
    laptop_rating_text = laptop_rating.get_text(strip=True) if laptop_rating else "N/A"
    
    # Only add if we have at least name and price
    if laptop_name_details_text != "N/A" and laptops_price_text != "N/A":
        valid_laptops += 1
        output1 +=f"\nLaptop Name/Details - {laptop_name_details_text}\nPrice - {laptops_price_text}\nDiscount - {laptop_discount_text}\nRating - {laptop_rating_text}\n" 
        output1 += "\n-------------------------------------------------------\n"

output = f"Total Gaming Laptops Found: {valid_laptops}\n\n" + output1
with open(f"{fld_path}/output.txt" , "w" , encoding = "utf-8") as w:
    w.write(output)

print(f"Parsing completed successfully! Found {valid_laptops} valid laptops.")
