def laptop_info(brand, model, processor, ram, price):
    result = (
        f"Brand: {brand}\n"
        f"Model: {model}\n"
        f"Processor: {processor}\n"
        f"RAM: {ram} GB\n"
        f"Price: {price}"
    )
    return result


if __name__ == "__main__":
    brand = "Dell"
    model = "Inspiron"
    processor = "Intel i5"
    ram = 8
    price = 55000

    print(laptop_info(brand, model, processor, ram, price))
