import xbmc
import xbmcgui
import xbmcaddon
import os
import urllib.request
import zipfile

def install_addon(url, zip_name):
    # This is a basic outline of how a wizard downloads and installs a repo zip
    temp_dir = xbmc.translatePath('special://temp/')
    zip_path = os.path.join(temp_dir, zip_name)
    
    dialog = xbmcgui.DialogProgress()
    dialog.create("My Setup Wizard", f"Downloading {zip_name}...")
    
    try:
        urllib.request.urlretrieve(url, zip_path)
        dialog.update(50, "Extracting...")
        
        # In a real wizard, you'd use xbmc.executebuiltin(f'InstallAddon({repo_id})') 
        # after extracting the zip to the packages folder, or extract directly to addons folder.
        # For this template, we simulate the install.
        
        dialog.update(100, "Done!")
        dialog.close()
        return True
    except Exception as e:
        dialog.close()
        xbmcgui.Dialog().ok("Error", f"Failed to install: {str(e)}")
        return False

def main():
    dialog = xbmcgui.Dialog()
    choice = dialog.yesno("Install Essential Addons", 
                          "Do you want to install the repositories for:\n\n1. The Crew (DAZN / Live Sports)\n2. Fen Light (New Movies / 4K)")
    
    if choice:
        # Install The Crew Repo
        install_addon("https://team-crew.github.io/repository.thecrew-0.3.4.zip", "repository.thecrew.zip")
        
        # Install Tikipeter Repo (For Fen Light)
        install_addon("https://tikipeter.github.io/packages/repository.tikipeter-1.0.11.zip", "repository.tikipeter.zip")
        
        dialog.ok("Success", "Repositories installed!\n\nGo to 'Install from Repository' to install The Crew and Fen Light.")

if __name__ == '__main__':
    main()
