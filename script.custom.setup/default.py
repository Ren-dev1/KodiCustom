import xbmc
import xbmcgui
import xbmcaddon

def main_menu():
    dialog = xbmcgui.Dialog()
    options = [
        "1. Authorize Real-Debrid (ResolveURL - For The Crew/Scrubs)",
        "2. Authorize Real-Debrid (Fen Light)",
        "3. Authorize Real-Debrid (Seren)",
        "4. Authorize Trakt",
        "5. Exit"
    ]
    
    choice = dialog.select("Easy Setup - Login Hub", options)
    
    if choice == 0:
        # Opens the ResolveURL settings directly to the Real-Debrid authorization page
        xbmc.executebuiltin('Addon.OpenSettings(script.module.resolveurl)')
        dialog.ok("Instruction", "In the settings menu that just opened, go to 'Universal Resolvers 2', scroll down to Real-Debrid, and click '(Re)Authorize My Account'.")
    elif choice == 1:
        # Opens Fen Light authorization (example hook)
        xbmc.executebuiltin('RunPlugin(plugin://plugin.video.fenlight/?mode=build_settings&action=open_settings&query=0.0)')
        dialog.ok("Instruction", "Go to Accounts -> Real Debrid -> Authorize.")
    elif choice == 2:
        # Opens Seren authorization
        xbmc.executebuiltin('RunPlugin(plugin://plugin.video.seren/?action=auth_rd)')
    elif choice == 3:
        # Opens Trakt Manager
        xbmc.executebuiltin('RunPlugin(plugin://script.trakt/?mode=auth)')
    else:
        return

if __name__ == '__main__':
    main_menu()
