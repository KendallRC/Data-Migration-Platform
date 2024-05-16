from firebase_admin import credentials, db, initialize_app

def get_username(uuid):
  try:
    cred = credentials.Certificate("./app-mobile-6a371-firebase-adminsdk-tval3-cf0415f917.json")

    initialize_app(cred, {
      'databaseURL': 'https://app-mobile-6a371-default-rtdb.firebaseio.com/'
      }
    )

    datos = db.reference("/").get()

    name = datos[uuid]['nombre']
    
    return name
    
  except Exception as e:
    return e

print(get_username('W8FVxfeueLRfC2VmOTjSXUKFHFC2'))