import os
import exifread
from PIL import Image

def extract_metadata(image_path):
    metadata = {}
    try:
        with open(image_path, 'rb') as image_file:
            tags = exifread.process_file(image_file)
            for tag in tags.keys():
                metadata[tag] = str(tags[tag])
    except Exception as e:
        print(f"[!] Error reading {image_path}: {e}")
    return metadata

def save_metadata_report(image_path, metadata, output_dir="output"):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    image_name = os.path.basename(image_path)
    report_path = os.path.join(output_dir, f"{os.path.splitext(image_name)[0]}_metadata.txt")
    with open(report_path, 'w') as report:
        report.write(f"Metadata Report for {image_name}\n")
        report.write("=" * 50 + "\n\n")
        for tag, value in metadata.items():
            report.write(f"{tag}: {value}\n")
    print(f"[+] Metadata report saved: {report_path}")

def image_info(image_path):
    try:
        with Image.open(image_path) as img:
            print(f"Image: {os.path.basename(image_path)}")
            print(f"Format: {img.format}")
            print(f"Mode: {img.mode}")
            print(f"Size: {img.size}")
            print("-" * 40)
    except Exception as e:
        print(f"[!] Could not open image: {e}")

def main():
    print("\n=== Image Metadata Extractor (Cyber Security Project) ===")
    image_path = input("Enter image path (nature1.jpg): ").strip()
    if not os.path.exists(image_path):
        print("[!] File not found.")
        return
    image_info(image_path)
    metadata = extract_metadata(image_path)
    if metadata:
        print(f"[+] Extracted {len(metadata)} metadata tags.")
        save_metadata_report(image_path, metadata)
    else:
        print("[-] No metadata found or file type unsupported.")
    sensitive_tags = ["GPS GPSLatitude", "GPS GPSLongitude", "GPS GPSAltitude"]
    for tag in sensitive_tags:
        if tag in metadata:
            print("\n⚠️ Warning: GPS data found! This image may reveal location information.")
    print("\nProcess Completed Successfully.")

if __name__ == "__main__":
    main()
