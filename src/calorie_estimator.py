def estimate_calories(processed_image):
  
    sample_calories = {
        "apple.jpg": 95,
        "banana.jpg": 105,
        "burger.jpg": 354
    }
    return sample_calories.get(processed_image, 200)  # default 200
