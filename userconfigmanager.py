def add_setting(settings, key_val):
    
        ##--Make lower case dictionaries:  --##
        ##--low_settings + low_new_settings--##

    for value in key_val:
        low_new_settings = tuple(map(str.lower, key_val))
    
    low_settings = {k.lower(): str(v).lower() for k, v in settings.items()}  

        ##--Check for existing settings--##
    for setting in low_new_settings:
        if setting in low_settings:
            return f"Setting '{setting}' already exists! Cannot add a new setting with this name."
    
        ##--Adds new settings--##
    if low_new_settings not in settings:
        settings.update([low_new_settings])
        for key in low_new_settings:
            return f"Setting '{key}' added with value '{value}' successfully!"

        ##-- Update Settings --##
def update_setting(settings, key_val):
    key = key_val[0].lower()
    value = key_val[1].lower()

    if key in settings:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."


        ##-- Delete Settings --##
def delete_setting(settings, key):
    key = key.lower()

    if key not in settings:
        return "Setting not found!"
    else:
        del settings[key]
        return f"Setting '{key}' deleted successfully!"


        ##-- View Settings --##
def view_settings(setting):
    if not setting:
        return 'No settings available.'

    def format_settings(setting:str):
        start = 'Current User Settings:\n'
        for key in setting:
            start += f'{key.capitalize()}: {setting[key]}\n' 
        return start
        
    return format_settings(setting)
    
    







test_settings = {'theme':'light}'}
print('--Testing add_settings.--')
print('Test 1:',add_setting(test_settings, ('THEME', 'dark')))
print('Test 2:',add_setting(test_settings,('volume','high')))

test_settings = {'theme':'light',}
print('--Testing update_settings.--')
print('Test 3:',update_setting(test_settings, ('Theme', 'Dark')))

print('--Testing delete_settings.--')
print('Test 4:',delete_setting(test_settings, ('Theme')))

test_settings = {'theme': 'dark', 'notifications': 'enabled', 'volume': 'high'}
print('--Testing view_settings.--')
print('Test 5:',view_settings(test_settings))
