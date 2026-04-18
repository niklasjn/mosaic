from PIL import Image
from pathlib import Path

def main():
    script_dir = Path(__file__).parent
    root_dir = script_dir.parent
    data_dir = root_dir / "data"

    sample_image_path = data_dir / "sample_0.jpg"
    
    img = Image.open(sample_image_path)
    img.show()

if __name__ == "__main__":
    main()