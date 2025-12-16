from image_processor import process_image
from calorie_estimator import estimate_calories

def main():
    image_path = "images/apple.jpg"  # change this to test
    processed = process_image(image_path)
    calories = estimate_calories(processed)
    print(f"Estimated calories: {calories} kcal")

if __name__ == "__main__":
    main()
