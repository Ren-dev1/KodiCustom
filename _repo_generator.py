import os
import shutil
import hashlib
import zipfile
import xml.etree.ElementTree as ET

# Configuration
REPO_DIR = os.path.dirname(os.path.abspath(__file__))
ZIPS_DIR = os.path.join(REPO_DIR, 'zips')
IGNORE_DIRS = ['.git', 'zips', '__pycache__']

def create_zips():
    if not os.path.exists(ZIPS_DIR):
        os.makedirs(ZIPS_DIR)

    addons_xml_content = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>', '<addons>']

    for folder in os.listdir(REPO_DIR):
        folder_path = os.path.join(REPO_DIR, folder)
        
        # Only process directories that contain an addon.xml
        if not os.path.isdir(folder_path) or folder in IGNORE_DIRS:
            continue
            
        addon_xml_path = os.path.join(folder_path, 'addon.xml')
        if not os.path.exists(addon_xml_path):
            continue

        # Parse addon.xml to get id and version
        tree = ET.parse(addon_xml_path)
        root = tree.getroot()
        addon_id = root.attrib.get('id')
        version = root.attrib.get('version')

        if not addon_id or not version:
            print(f"Skipping {folder}: Missing id or version in addon.xml")
            continue

        print(f"Processing: {addon_id} v{version}")

        # Add to addons.xml
        with open(addon_xml_path, 'r', encoding='utf-8') as f:
            xml_lines = f.readlines()
            # Remove xml declaration
            if xml_lines[0].startswith('<?xml'):
                xml_lines = xml_lines[1:]
            addons_xml_content.append(''.join(xml_lines).strip())

        # Create output directory for this addon's zip
        addon_zip_dir = os.path.join(ZIPS_DIR, addon_id)
        if not os.path.exists(addon_zip_dir):
            os.makedirs(addon_zip_dir)

        # Create ZIP file
        zip_filename = f"{addon_id}-{version}.zip"
        zip_filepath = os.path.join(addon_zip_dir, zip_filename)

        with zipfile.ZipFile(zip_filepath, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root_dir, _, files in os.walk(folder_path):
                for file in files:
                    file_path = os.path.join(root_dir, file)
                    arcname = os.path.relpath(file_path, REPO_DIR)
                    zipf.write(file_path, arcname)

        # Copy icon/fanart to zip dir if they exist
        for img in ['icon.png', 'fanart.jpg']:
            img_path = os.path.join(folder_path, img)
            if os.path.exists(img_path):
                shutil.copy(img_path, os.path.join(addon_zip_dir, img))

    addons_xml_content.append('</addons>')
    
    # Write addons.xml
    addons_xml_path = os.path.join(ZIPS_DIR, 'addons.xml')
    with open(addons_xml_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(addons_xml_content))

    # Generate MD5
    m = hashlib.md5()
    with open(addons_xml_path, 'rb') as f:
        m.update(f.read())
    
    md5_path = os.path.join(ZIPS_DIR, 'addons.xml.md5')
    with open(md5_path, 'w', encoding='utf-8') as f:
        f.write(m.hexdigest())

    print("Repository generation complete!")

if __name__ == '__main__':
    create_zips()
