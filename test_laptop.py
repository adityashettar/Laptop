from laptop import laptop_info

def test_laptop_info():
    expected_output = (
        "Brand: Dell\n"
        "Model: Inspiron\n"
        "Processor: Intel i5\n"
        "RAM: 8 GB\n"
        "Price: 55000"
    )
    assert laptop_info("Dell", "Inspiron", "Intel i5", 8, 55000) == expected_output
