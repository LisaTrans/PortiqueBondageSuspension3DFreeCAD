import sys
import math
import datetime

kFreeCADImportsSucceed = None
try:
  import FreeCAD
  import Sketcher
  kFreeCADImportsSucceed = True
except:
  kFreeCADImportsSucceed = False
else:
  kFreeCADImportsSucceed = True

kLanguage = 0 # EN=0 FR=1 ES=2 DE=3
              # [ [ Code, EN, FR, ES, DE ], [ Code, EN, FR, ES, DE ], ... ]
kErrorsMessages = [
  [ 1,
   "[ERROR]: You need to provide exactly 18 arguments to this program. Run '--help' for more info or read the documentation",
   "[ERREUR]: You devez fournir exactement 18 arguments à ce programme. Essayez '--help' pour plus d'informations ou lisez la documentation",
   "[ERROR]: Debe proporcionar exactamente 18 argumentos a este programa. Ejecute '--help' para obtener más información o consulte la documentación",
   "[FEHLER]: Sie müssen diesem Programm genau 18 Argumente übergeben. Führen Sie '--help' für weitere Informationen aus oder lesen Sie die Dokumentation"
  ],
  [ 2,
    "[ERROR]: Script argument #1: Invalid language provided or language is not   handle at this moment. Language must be written on 2 characters matching a valid ISO 639 language code. For english, it would be 'EN'. French: 'FR', Spanish: 'ES' or Deutch: 'DE'",
    "[ERREUR]: Argument de script #1: Langue non valide ou langue non gérée actuellement. La langue doit être écrite sur deux caractères correspondant à un code de langue ISO 639 valide. Pour l'anglais, ça sera 'EN'. Français: 'FR', Espagnol: 'ES' ou Allemand: 'DE'",
    "[ERROR]: Argumento de script #1: Idioma proporcionado no válido o no gestionado en este momento. El idioma debe escribirse en 2 caracteres que coincidan con un código de idioma ISO 639 válido. Para inglés, sería 'EN'. Para francés: 'FR', para español: 'ES' o para alemán: 'DE'.",
    "[FEHLER]: Skriptargument #1: Ungültige Sprache angegeben oder Sprache wird derzeit nicht verarbeitet. Die Sprache muss mit 2 Zeichen angegeben werden, die einem gültigen ISO 639-Sprachcode entsprechen. Für Englisch wäre es 'EN', für Französisch 'FR', für Spanisch 'ES' oder für Deutsch 'DE'."
  ],
  [ 3,
    "[ERROR]: Script argument #2: Invalid country code provided about the location where you wish to build this portico. Country code must be on 2 characters matching a valid ISO 3166-1 (alpha-2 or alpha-3) country code. For UK, it would be 'UK'. Canada: 'CA', USA: 'US', France: 'FR', Spain: 'ES', Belgium: 'BE', etc.",
    "[ERREUR]: Argument de script #2: Code pays non valide pour le lieu de construction de ce portique. Ce code doit comporter deux caractères correspondant à un code pays ISO 3166-1 (alpha-2 ou alpha-3) valide. Pour l'Angleterre, ça sera 'UK'. Canada: 'CA', États-Unis d'Amérique: 'US', France: 'FR', Espagne: 'ES', Belgique: 'BE', etc.",
    "[ERROR]: Argumento de script #2: El código de país proporcionado para la ubicación donde se desea construir este pórtico no es válido. El código de país debe tener 2 caracteres que coincidan con un código de país ISO 3166-1 (alpha-2 o alpha-3) válido. Para el Reino Unido, sería 'UK'. Canadá: 'CA', USA: 'US', Francia: 'FR', España: 'ES', Bélgica: 'BE', etc.",
    "[FEHLER]: Skriptargument #2: Ungültiger Ländercode für den Standort, an dem Sie diesen Portikus bauen möchten. Der Ländercode muss aus zwei Zeichen bestehen und einem gültigen ISO 3166-1 (alpha-2 oder alpha-3) Ländercode entsprechen. Für Großbritannien wäre es 'UK', für Kanada: 'CA', für die USA: 'US', für Frankreich: 'FR', für Spanien: 'ES', für Belgien: 'BE' usw."
  ],
  [ 4,
    "[ERROR]: Script argument #3: Invalid country code provided about the location where you will buy all necessary parts to build this portico. Country code must be on 2 characters matching a valid ISO 3166-1 (alpha-2 or alpha-3) country code. For UK, it would be 'UK'. Canada: 'CA', USA: 'US', France: 'FR', Spain: 'ES', Belgium: 'BE', etc.",
    "[ERREUR]: Argument de script #3: Code pays non valide pour le lieu où vous acheterez le matériel nécessaire pour construire de ce portique. Ce code doit comporter deux caractères correspondant à un code pays ISO 3166-1 (alpha-2 ou alpha-3) valide. Pour l'Angleterre, ça sera 'UK'. Canada: 'CA', États-Unis d'Amérique: 'US', France: 'FR', Espagne: 'ES', Belgique: 'BE', etc.",
    "[ERROR]: Argumento de script #3: Código de país no válido proporcionado sobre la ubicación donde comprarás todas las piezas necesarias para construir este pórtico.. El código de país debe tener 2 caracteres que coincidan con un código de país ISO 3166-1 (alpha-2 o alpha-3) válido. Para el Reino Unido, sería 'UK'. Canadá: 'CA', USA: 'US', Francia: 'FR', España: 'ES', Bélgica: 'BE', etc.",
    "[FEHLER]: Skriptargument #3: Ungültiger Ländercode für den Ort, an dem Sie alle notwendigen Teile zum Bau dieses Portikus kaufen werden. Der Ländercode muss aus zwei Zeichen bestehen und einem gültigen ISO 3166-1 (alpha-2 oder alpha-3) Ländercode entsprechen. Für Großbritannien wäre es 'UK', für Kanada: 'CA', für die USA: 'US', für Frankreich: 'FR', für Spanien: 'ES', für Belgien: 'BE' usw."
  ],
  [ 5,
    "[ERROR]: Script argument #4: Invalid portico build location. Must be INDOOR (if you build it inside your house), OUTDOOR (in your garden, uncovered terrace, etc.) or OUTDOOR/PROTECTED (build outdoor but the portico has a roof or a something protecting from rain)",
    "[ERREUR]: Argument de script #4: Emplacement de construction du portique non valide. L'emplacement doit être INDOOR (si vous le construisez à l'intérieur de votre maison), OUTDOOR (dans votre jardin, sur une terrasse non couverte, etc.) ou OUTDOOR/PROTECTED (si vous le construisez à l'extérieur, mais que le portique est doté d'un toit ou d'une protection contre la pluie).",
    "[ERROR]: Argumento de script #4: La ubicación de construcción del pórtico no es válida. Debe ser INDOOR (si lo construye dentro de su casa), OUTDOOR (en su jardín, terraza descubierta, etc.) o OUTDOOR/PROTECTED (si lo construye en el exterior, pero el pórtico tiene techo o protección contra la lluvia).",
    "[FEHLER]: Skriptargument #4: Ungültiger Bauort für den Portikus. Muss INDOOR (wenn Sie ihn in Ihrem Haus bauen), OUTDOOR (in Ihrem Garten, auf einer nicht überdachten Terrasse usw.) oder OUTDOOR/PROTECTED (im Freien bauen, aber der Portikus hat ein Dach oder etwas, das vor Regen schützt) sein."
  ],
  [ 6,
    "[ERROR]: Script argument #5: Invalid surrounding walls. Must exactly have 11 characters with 3 comas such as: 'aa,bb,cc,dd'. Must be 4 groups of 2 letters. Each group of 2 etters be either 'NW' for no wall, either 'WW' for weak wall (non-load-bearing wall) or either 'SW' for strong wall (load-bearing wall). For instance: inside: 'WW:NW:SW:NW' or in your garden: 'NW:NW:NW:NW'",
    "[ERREUR]: Argument de script #5: Murs environnants invalides. Doit exactement avoir 11 caractères avec 3 virgules, style: 'aa,bb,cc,dd'. Doit être 4 groupes de 2 lettres. Chaque groupe de 2 lettres peut-être 'NW' pour pas de mur, ou 'WW' pour un mur non porteur (souvent du BA-13 ou équivalent) ou bien 'SW' pour un mur porteur. Par exemple: en intérieur: 'WW:NW:SW:NW' ou dans un jardin: 'NW:NW:NW:NW'",
    "[ERROR]: Argumento de script #5: Muros circundantes no válidos. Debe tener exactamente 11 caracteres con 3 comas, como: 'aa,bb,cc,dd'. Deben ser 4 grupos de 2 letras. Cada grupo de 2 letras debe ser 'NW' si no hay muro, 'WW' si es un muro débil (muro no portante) o 'SW' si es un muro fuerte (muro portante). Por ejemplo: dentro: 'WW:NW:SW:NW' o en su jardín: 'NW:NW:NW:NW'",
    "[FEHLER]: Skriptargument #5: Ungültige Umfassungsmauern. Muss genau 11 Zeichen mit 3 Kommas enthalten, z. B.: 'aa,bb,cc,dd'. Es müssen 4 Gruppen mit je 2 Buchstaben vorhanden sein. Jede Gruppe mit 2 Buchstaben muss entweder 'NW' für keine Mauer, 'WW' für schwache Mauer (nicht tragende Mauer) oder 'SW' für starke Mauer (tragende Mauer) sein. Zum Beispiel: drinnen: 'WW:NW:SW:NW' oder in Ihrem Garten: 'NW:NW:NW:NW'"
  ],
  [ 7,
    "[ERROR]: Script argument #6: Invalid dimension for portico width. Must be a valid (floating number or not) number following a valid unit ('mm', 'm') or a retarded unit ('in', 'inch', 'feet', 'foot', 'yard', 'yards'). Floating indicator must be ',' or a '.'. If no unit provided, by default, it is 'mm' (aka millimeters). Minimum: 600mm (60cm) - Maximum: 5000mm (5m) - For instance: '3450 mm', '298cm', '3.02yards', '61,6 inch'",
    "[ERREUR]: Argument de script #6: Dimension non valide pour la longueur du portique. Doit être un nombre (à virgule ou non) valide suivi d'une unité valide ('mm', 'm') ou d'une unité d'attardé mental ('in', 'inch', 'feet', 'foot', 'yard', 'yards'). La virgule doit soit être un ',' ou un '.'. Si aucune unité n'est fournie, l'unité par défaut est le 'mm' (ou millimètres). Minimum: 600mm (60cm) - Maximum: 5000mm (5m) - Par exemple: '3450 mm', '298cm', '3.02 yards', '61,6 inch'",
    "[ERROR]: Argumento de script #6: Dimensión no válida para el ancho del pórtico. Debe ser un número válido (con coma flotante or no) seguido de una unidad válida ('mm', 'm') o una estúpida unidad ('in', 'inch', 'feet', 'foot', 'yard', 'yards'). El indicador flotante debe ser ',' o un '.'. Si no se proporciona ninguna unidad, por defecto es 'mm' (milímetros). Mínimo: 600mm (60cm) - Máximo: 5000mm (5m) - Por ejemplo: '3450 mm', '298cm', '3.02 yards', '61,6 inch'",
    "[FEHLER]: Skriptargument #6: Ungültige Abmessung für die Portikusbreite. Muss eine gültige (Float-)Zahl sein, die einer gültigen Einheit ('mm', 'm') oder einer verzögerten Einheit ('in', 'inch', 'feet', 'foot', 'yard', 'yards') folgt. Der Floating-Indikator muss ein ',' oder ein '.' sein. Wenn keine Einheit angegeben ist, ist die Standardeinstellung 'mm' (auch bekannt als Millimeter). Minimum: 600mm (60cm) - Maximum: 5000mm (5m) - Par exemple: '3450 mm', '298cm', '3.02 yards', '61,6 inch'",
  ],
  [ 8,
    "[ERROR]: Script argument #7: Invalid dimension for portico length. Must be a valid (floating number or not) number following a valid unit ('mm', 'm') or a retarded unit ('in', 'inch', 'feet', 'foot', 'yard', 'yards'). Floating indicator must be ',' or a '.'. If no unit provided, by default, it is 'mm' (aka millimeters). Minimum: 600mm (60cm) - Maximum: 5000mm (5m) - For instance: '3450 mm', '298cm', '3.02yards', '61,6 inch'",
    "[ERREUR]: Argument de script #7: Dimension non valide pour la largeur du portique. Doit être un nombre (à virgule ou non) valide suivi d'une unité valide ('mm', 'm') ou d'une unité d'attardé mental ('in', 'inch', 'feet', 'foot', 'yard', 'yards'). La virgule doit soit être un ',' ou un '.'. Si aucune unité n'est fournie, l'unité par défaut est le 'mm' (ou millimètres). Minimum: 600mm (60cm) - Maximum: 5000mm (5m) - Par exemple: '3450 mm', '298cm', '3.02 yards', '61,6 inch'",
    "[ERROR]: Argumento de script #7: Dimensión no válida para el largo del pórtico. Debe ser un número válido (con coma flotante or no) seguido de una unidad válida ('mm', 'm') o una estúpida unidad ('in', 'inch', 'feet', 'foot', 'yard', 'yards'). El indicador flotante debe ser ',' o un '.'. Si no se proporciona ninguna unidad, por defecto es 'mm' (milímetros). Mínimo: 600mm (60cm) - Máximo: 5000mm (5m) - Por ejemplo: '3450 mm', '298cm', '3.02 yards', '61,6 inch'",
    "[FEHLER]: Skriptargument #7: Ungültige Abmessung für die Portikuslänge. Muss eine gültige (Float-)Zahl sein, die einer gültigen Einheit ('mm', 'm') oder einer verzögerten Einheit ('in', 'inch', 'feet', 'foot', 'yard', 'yards') folgt. Der Floating-Indikator muss ein ',' oder ein '.' sein. Wenn keine Einheit angegeben ist, ist die Standardeinstellung 'mm' (auch bekannt als Millimeter). Minimum: 600mm (60cm) - Maximum: 5000mm (5m) - Par exemple: '3450 mm', '298cm', '3.02 yards', '61,6 inch'",
  ],
  [ 9,
    "[ERROR]: Script argument #8: Invalid dimension for portico height. Must be a valid (floating number or not) number following a valid unit ('mm', 'm') or a retarded unit ('in', 'inch', 'feet', 'foot', 'yard', 'yards'). Floating indicator must be ',' or a '.'. If no unit provided, by default, it is 'mm' (aka millimeters). Minimum: 600mm (60cm) - Maximum: 5000mm (5m) - For instance: '3450 mm', '298cm', '3.02yards', '61,6 inch'",
    "[ERREUR]: Argument de script #8: Dimension non valide pour la hauteur du portique. Doit être un nombre (à virgule ou non) valide suivi d'une unité valide ('mm', 'm') ou d'une unité d'attardé mental ('in', 'inch', 'feet', 'foot', 'yard', 'yards'). La virgule doit soit être un ',' ou un '.'. Si aucune unité n'est fournie, l'unité par défaut est le 'mm' (ou millimètres). Minimum: 600mm (60cm) - Maximum: 5000mm (5m) - Par exemple: '3450 mm', '298cm', '3.02 yards', '61,6 inch'",
    "[ERROR]: Argumento de script #8: Dimensión no válida para la altura del pórtico. Debe ser un número válido (con coma flotante or no) seguido de una unidad válida ('mm', 'm') o una estúpida unidad ('in', 'inch', 'feet', 'foot', 'yard', 'yards'). El indicador flotante debe ser ',' o un '.'. Si no se proporciona ninguna unidad, por defecto es 'mm' (milímetros). Mínimo: 600mm (60cm) - Máximo: 5000mm (5m) - Por ejemplo: '3450 mm', '298cm', '3.02 yards', '61,6 inch'",
    "[FEHLER]: Skriptargument #8: Ungültige Abmessung für die Portikushöhe. Muss eine gültige (Float-)Zahl sein, die einer gültigen Einheit ('mm', 'm') oder einer verzögerten Einheit ('in', 'inch', 'feet', 'foot', 'yard', 'yards') folgt. Der Floating-Indikator muss ein ',' oder ein '.' sein. Wenn keine Einheit angegeben ist, ist die Standardeinstellung 'mm' (auch bekannt als Millimeter). Minimum: 600mm (60cm) - Maximum: 5000mm (5m) - Par exemple: '3450 mm', '298cm', '3.02 yards', '61,6 inch'",
  ],
  # TO DO: #9 , #10 , #11 , #12 , #13 , #14 ,
  [ 20,
    "[ERROR]: Failed to load FreeCAD libraries (aka 'import FreeCAD') - Did you run this script with FreeCAD >= 1.0.0 ?",
    "[ERREUR]: Échec du chargement des bibliothèques FreeCAD (càd 'import FreeCAD') - Avez-vous exécuté ce script avec FreeCAD >= 1.0.0 ?",
    "[ERROR]: Error al cargar las bibliotecas de FreeCAD (como 'import FreeCAD'): ¿Ejecutó este script con FreeCAD >= 1.0.0?",
    "[FEHLER]: Das Laden der FreeCAD-Bibliotheken (auch bekannt als 'import FreeCAD') ist fehlgeschlagen. Haben Sie dieses Skript mit FreeCAD >= 1.0.0 ausgeführt?"
  ]
]

def exitWithCodeError(iCode):
  for aCode in kErrorsMessages:
    if (aCode[0] == iCode):
      print(aCode[kLanguage + 1])
      break
  sys.exit(iCode)

kPiecesAvailableInDIYStores = [
 [ "GRIPPER", "3663602993094", [ "Castorama" ], 100, 100, 15,  8.59, "https://www.castorama.fr/carre-mousse-diall-10-x-10-x-1-5-cm-x4-noir/3663602993094_CAFR.prd" ],
 [ "GRIPPER", "0628291440000", [ "Castorama" ],  95,  95, 14, 12.90, "https://www.castorama.fr/carre-anti-vibration-9-5-x-9-5-cm-lot-de-4/0628291440000_CAFR.prd"  ],
 [ None ]
]

class PorticoOptions:
  def __init__(self, iArguments):
    self.__arguments              = iArguments # Equivalent to C 'main(char** argv, int argc)'
    self.__countryBuilding        = None # String 2 letters country as 'FR', 'UK', 'ES', 'DE', 'US', etc.
    self.__countryBuying          = None # String 2 letters country as 'FR', 'UK', 'ES', 'DE', 'US', etc.
    self.__indoorOutdoor          = None # String as 'INDOOR', 'OUTDOOR' or 'OUTDOOR PROTECTED'
    self.__surroundingWalls       = None # String as 'ww,xx,yy,zz'
    self.__dimensionsMaxWidth     = None # Number (NOT floating !!) in mm
    self.__dimensionsMaxLength    = None # Number (NOT floating !!) in mm
    self.__dimensionsMaxHeight    = None # Number (NOT floating !!) in mm
    self.__clearanceMinHeight     = None # Number (NOT floating !!) in mm
    self.__suspensionWeight       = None # Number (NOT floating !!) in kg
    self.__addReinforcements      = None # False
    self.__addSaintAndrewCross    = None # False
    self.__addPulleysSystem       = None # False
    self.__addElectricHoists      = None # False
    self.__addCurtains            = None # False
    self.__paintingWood           = None # Color in string '#a8b403'
    self.__paintingReinforcements = None # Color in string '#a8b403'
    self.__paintingCurtains       = None # Color in string '#a8b403'
    self.__parseArguments()

  def __parseArgument01Language(self, iArgument):
    iArgumentSave = str(iArgument)
    iArgument = iArgument.strip().upper()
    if (iArgument == ""):
      print("[ERROR]: PorticoOptions.__parseArgument01Language: Argument is empty. Got [" + iArgumentSave + "]")
      return
    global kLanguage
    if (iArgument in [ "EN", "ENG", "UK", "US", "U.S", "U.S.", "USA", "U.S.A", "U.S.A.", "ENM", "ANG", "AUS", "GLA", "GD", "GB", "GA", "GLE", "ENGL",  "ENGLAND", "ENGLISH", "AUSTRALIA", "AUSTRALIAN", "GREAT BRITAIN", "UNITED KINGDOM", "UNITED STATES OF AMERICA" ]):
      kLanguage = 0
    elif (iArgument in [ "FR", "FRA", "FRE", "FRM", "FRO", "FRANCAIS", "FRANÇAIS", "FRANCE", "FRENCH", "CANADA", "CANADIAN", "CANADIEN" ]):
      kLanguage = 1
    elif (iArgument in [ "ES", "ESP", "SPA", "SPAIN", "SPANISH", "ESPAGNOL", "ESPANOL", "ESPAÑOL", "ESPANA", "ESPAÑA", "CATALAN", "CA", "CAT" ]):
      kLanguage = 2
    elif (iArgument in [ "DE", "DEU", "GER", "GERMAN", "GERMANY", "DEUTSCH", "DEUTSCHLAND" ]):
      kLanguage = 3
    else:
      print("[WARNING]: PorticoOptions.__parseArgument01Language: We do not handle language [" + iArgumentSave + "]")

  def __parseArgument02CountryBuilding(self, iArgument):
    iArgumentSave = str(iArgument)
    iArgument = iArgument.strip().upper()
    if (iArgument == ""):
      print("[ERROR]: PorticoOptions.__parseArgument02CountryBuilding: Argument is empty. Got [" + iArgumentSave + "]")
      return
    if (iArgument in [ "PT", "PRT", "PORTUGAL" ]):
      self.__countryBuilding = "PT"
    elif (iArgument in [ "ES", "ESP", "SPAIN", "ESPANA", "ESPAÑA" ]):
      self.__countryBuilding = "ES"
    elif (iArgument in [ "AD", "AND", "ANDORRA" ]):
      self.__countryBuilding = "AD"
    elif (iArgument in [ "FR", "FRA", "FRANCE", "FRANCE METROPOLITAINE", "FRANCE MÉTROPOLITAINE", "REPUBLIQUE FRANCAISE", "REPUBLIQUE FRANÇAISE", "RÉPUBLIQUE FRANCAISE", "RÉPUBLIQUE FRANÇAISE", "CORSE", "CORSICA" ]):
      self.__countryBuilding = "FR"
    elif (iArgument in [ "LU", "LUX", "LUXEMBOURG", "GRAND DUCHY OF LUXEMBOURG", "LËTZEBUERG", "LETZEBUERG", "GROßHERZOGTUM LUXEMBURG", "GRAND-DUCHE DE LUXEMBOURG", "GRAND-DUCHÉ DE LUXEMBOURG" ]):
      self.__countryBuilding = "LU"
    elif (iArgument in [ "EN", "ENG", "ENGLAND", "UNITED KINGDOM", "GREAT BRITAIN", "SCOTLAND", "WALES", "NORTHERN IRELAND" ]):
      self.__countryBuilding = "UK"
    elif (iArgument in [ "IE", "IRL", "IRELAND" ]):
      self.__countryBuilding = "IE"
    elif (iArgument in [ "BE", "BEL", "BELGIUM", "BELGIQUE", "KINGDOM OF BELGIUM", "ROYAUME DE BELGIQUE" ]):
      self.__countryBuilding = "BE"
    elif (iArgument in [ "NL", "NLD", "NETHERLANDS",  "KINGDOM OF THE NETHERLANDS", "KONINKRIJK DER NEDERLANDEN", "KENINKRYK FAN DE NEDERLANNEN", "REINO HULANDES" ]):
      self.__countryBuilding = "NL"
    elif (iArgument in [ "DE", "DEU", "GER", "GERMANY", "DEUTSCHLAND", "FEDERAL REPUBLIC OF GERMANY", "BUNDESREPUBLIK DEUTSCHLAND", "BUNDESREPUBLIK DEUTSCHLAND" ]):
      self.__countryBuilding = "DE"
    elif (iArgument in [ "CH", "CHE", "SWITZERLAND", "SWISS", "SUISSE", "SCHWEIZERISCHE", "SVIZZERA", "HELVETICA", "SWISS CONFEDERATION", "SCHWEIZERISCHE EIDGENOSSENSCHAFT", "CONFEDERATION SUISSE", "CONFÉDERATION SUISSE", "CONFEDÉRATION SUISSE", "CONFÉDÉRATION SUISSE", "CONFEDERAZIONE SVIZZERA", "CONFOEDERATIO HELVETICA", "CONFEDERAZIUN SVIZRA" ]):
      self.__countryBuilding = "CH"
    elif (iArgument in [ "IT", "ITA", "ITALY", "ITALIA", "ITALIAN REPUBLIC", "REPUBBLICA ITALIANA", "SICILIA", "SICILY", "SECELIA", "SARDEGNA", "SARDIGNA", "SARDINNIA", "SARDÌGNA", "SARDÌNNIA" ]):
      self.__countryBuilding = "IT"
    elif (iArgument in [ "MC", "MCO", "MONACO", "PRINCIPALITY OF MONACO", "PRINCIPAUTE DE MONACO", "PRINCIPAUTÉ DE MONACO", "PRINCIPATU DE MUNEGU", "PRINÇIPATU DE MUNEGU", "PRINCIPATU DE MÙNEGU", "PRINÇIPATU DE MÙNEGU", "PRINCIPATO DI MONACO" ]):
      self.__countryBuilding = "MC"
    elif (iArgument in [ "CA", "CAN", "CANADA" ]):
      self.__countryBuilding = "CA"
    elif (iArgument in [ "US", "U.S", "U.S.", "USA", "U.S.A", "U.S.A.", "UNITED STATES", "UNITED STATES OF AMERICA", "UM", "UMI", "AS", "ASM", "SAMOA", "AMERICAN SAMOA", "GU", "GUM", "GUAM", "MP", "MNP", "MARIANA", "NORTHERN MARIANA ISLANDS", "PR", "PRI", "PUERTO RICO", "COMMONWEALTH OF PUERTO RICO", "UM", "UMI", "MINOR OUTLYING", "VI", "VIR", "VIRGIN ISLANDS" ]):
      self.__countryBuilding = "US"
    else:
      print("[WARNING]: PorticoOptions.__parseArgument02CountryBuilding: We do not handle country [" + iArgumentSave + "]")

  def __parseArgument03CountryBuying(self, iArgument):
    iArgumentSave = str(iArgument)
    iArgument = iArgument.strip().upper()
    if (iArgument == ""):
      print("[ERROR]: PorticoOptions.__parseArgument03CountryBuying: Argument is empty. Got [" + iArgumentSave + "]")
      return
    if (iArgument in [ "FR", "FRA", "FRANCE"  ]):
      self.__countryBuying = "FR"
    else:
      print("[WARNING]: PorticoOptions.__parseArgument03CountryBuying: We do not handle country [" + iArgumentSave + "]")

  def __parseArgument04IndoorOutdoor(self, iArgument):
    iArgumentSave = str(iArgument)
    iArgument = iArgument.strip().upper().replace(" ", "/")
    if (iArgument == ""):
      print("[ERROR]: PorticoOptions.__parseArgument04IndoorOutdoor: Argument is empty. Got [" + iArgumentSave + "]")
      return
    if ((iArgument == "INSIDE") or (iArgument == "INDOOR")):
      self.__indoorOutdoor = "INDOOR"
    elif ((iArgument == "OUTSIDE") or (iArgument == "OUTDOOR")):
      self.__indoorOutdoor = "OUTDOOR"
    elif (((iArgument == "INSIDE/OUTSIDE") or (iArgument == "INDOOR/OUTDOOR")) or (iArgument == "OUTDOOR/PROTECTED")):
      self.__indoorOutdoor = "OUTDOOR PROTECTED"
    elif (((iArgument == "OUTSIDE/INSIDE") or (iArgument == "OUTDOOR/INDOOR")) or (iArgument == "PROTECTED")):
      self.__indoorOutdoor = "OUTDOOR PROTECTED"
    else:
      print("[WARNING]: PorticoOptions.__parseArgument04IndoorOutdoor: We do not handle indoor/outdoor option [" + iArgumentSave + "]")

  def __parseArgument05SurroundingWalls(self, iArgument):
    iArgumentSave = str(iArgument)
    iArgument = iArgument.strip().upper().replace(":", ",").replace(";", ",").replace(".", ",").replace("/", ",").replace("-", ",").replace(" ", "")
    while ((len(iArgument) > 0) and (iArgument[-1] == ",")):
      iArgument = iArgument[:-1]
    if (iArgument == ""):
      print("[ERROR]: PorticoOptions.__parseArgument05SurroundingWalls: Argument is empty. Got [" + iArgumentSave + "]")
      return
    aArgumentSplitted = iArgument.split(",")
    if (len(aArgumentSplitted) != 4):
      print("[ERROR]: PorticoOptions.__parseArgument05SurroundingWalls: Expecting 3 distinct separators or 4 groups separated by ',' (single coma). Got [" + iArgumentSave + "]")
      return
    aWallInfoRebuild = ""
    for aWallInfo in aArgumentSplitted:
      if ((aWallInfo == "NW") or (aWallInfo == "NOWALL")):
        aWallInfoRebuild = aWallInfoRebuild + "NW"
        continue
      elif ((aWallInfo == "WW") or (aWallInfo == "WEAKWALL")):
        aWallInfoRebuild = aWallInfoRebuild + "WW"
        continue
      elif (((aWallInfo == "SW") or (aWallInfo == "SOLIDWALL")) or ((aWallInfo == "STRONGWALL") or (aWallInfo == "LOADBEARINGWALL"))):
        aWallInfoRebuild = aWallInfoRebuild + "SW"
        continue
      else:
        print("[ERROR]: PorticoOptions.__parseArgument05SurroundingWalls: Was expecting a wall info 'NW', 'WW' or 'SW'. Got [" + aWallInfo + "] from [" + iArgumentSave + "]")
        return
    self.__surroundingWalls = str(aWallInfoRebuild)

  def __parseArgumentConvertStringToValue(self, iArgument, iDistanceTrueWeightFalse, iMin, iMax, iFunctionName):
    iArgumentSave = str(iArgument)
    iArgument = iArgument.strip().lower().replace(" ", "").replace(",", ".").replace("'", ".")
    if (iArgument == ""):
      print("[ERROR]: PorticoOptions." + iFunctionName + ": Argument is empty. Got [" + iArgumentSave + "]")
      return None
    if (iDistanceTrueWeightFalse is True):
      aUnit = "mm"
      if ((len(iArgument) >= 2) and (iArgument[-2:] == "mm")):
        aUnit == "mm"
        iArgument = iArgument[:-2]
      elif ((len(iArgument) >= 2) and (iArgument[-2:] == "cm")):
        aUnit == "m"
        iArgument = iArgument[:-2]
      elif ((len(iArgument) >= 1) and (iArgument[-1:] == "m")):
        aUnit == "m"
        iArgument = iArgument[:-1]
      # All others retarded units will be converted into international units
      # aka 'mm' millimeters - Fucking idiots Americans and Brits
      elif ((len(iArgument) >= 1) and (iArgument[-1:] == "\"")):
        aUnit == "in"
        iArgument = iArgument[:-1]
      elif ((len(iArgument) >= 2) and (iArgument[-2:] == "in")):
        aUnit == "in"
        iArgument = iArgument[:-2]
      elif ((len(iArgument) >= 4) and (iArgument[-4:] == "inch")):
        aUnit == "in"
        iArgument = iArgument[:-4]
      elif ((len(iArgument) >= 4) and ((iArgument[-4:] == "foot") or (iArgument[-4:] == "feet"))):
        aUnit == "foot"
        iArgument = iArgument[:-4]
      elif ((len(iArgument) >= 4) and (iArgument[-4:] == "yard")):
        aUnit == "yard"
        iArgument = iArgument[:-4]
      elif ((len(iArgument) >= 5) and (iArgument[-5:] == "yards")):
        aUnit == "yard"
        iArgument = iArgument[:-5]
      else:
        aUnit == "mm"
    else:
      aUnit = "kg"
      if ((len(iArgument) >= 2) and (iArgument[-2:] == "kg")):
        aUnit == "kg"
        iArgument = iArgument[:-2]
      elif ((len(iArgument) >= 1) and (iArgument[-1:] == "g")):
        aUnit == "g"
        iArgument = iArgument[:-1]
      elif ((len(iArgument) >= 2) and (iArgument[-2:] == "lb")):
        aUnit == "lb"
        iArgument = iArgument[:-2]
      elif ((len(iArgument) >= 2) and (iArgument[-2:] == "oz")):
        aUnit == "oz"
        iArgument = iArgument[:-2]
      else:
        aUnit == "kg"
    iArgument = iArgument.strip()
    if (iArgument == ""):
      print("[ERROR]: PorticoOptions." + iFunctionName + ": Argument is empty after removing unit. Got [" + iArgumentSave + "]")
      return None
    aValueParsed = None
    try:
      if ("." in iArgument):
        aValueParsed = float(iArgument)
      else:
        aValueParsed = float(int(iArgument))
    except:
      print("[ERROR]: PorticoOptions." + iFunctionName + ": Fail to convert argument into a number/float. Got [" + iArgumentSave + "]")
      return None
    if aValueParsed is None:
      print("[ERROR]: PorticoOptions." + iFunctionName + ": Fail to convert argument into a number/float after try. Got [" + iArgumentSave + "]")
      return None
    if (aUnit == "cm"):
      aValueParsed = aValueParsed * 10
    elif (aUnit == "m"):
      aValueParsed = aValueParsed * 1000
    elif (aUnit == "in"):
      aValueParsed = aValueParsed * 25.4
    elif (aUnit == "foot"):
      aValueParsed = aValueParsed * 304.8
    elif (aUnit == "yard"):
      aValueParsed = aValueParsed * 914.4
    elif (aUnit == "g"):
      aValueParsed = aValueParsed / 1000
    elif (aUnit == "lb"):
      aValueParsed = aValueParsed / 2.205
    elif (aUnit == "oz"):
      aValueParsed = aValueParsed / 35.274
    else:
      aValueParsed = aValueParsed
    aValueParsed = math.floor(aValueParsed)
    if (aValueParsed < iMin):
      print("[ERROR]: PorticoOptions." + iFunctionName + ": Value is too short. Got [" + iArgumentSave + "]")
      return None
    if (aValueParsed > iMax):
      print("[ERROR]: PorticoOptions." + iFunctionName + ": Value is too big. Got [" + iArgumentSave + "]")
      return None
    return aValueParsed

  def __parseArgument06DimensionMaxWidth(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToValue(iArgument, True, 60, 5000, "__parseArgument06DimensionMaxWidth")
    if (aValueConverted is None):
      return
    self.__dimensionsMaxWidth = aValueConverted

  def __parseArgument07DimensionMaxLength(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToValue(iArgument, True, 60, 5000, "__parseArgument07DimensionMaxLength")
    if (aValueConverted is None):
      return
    self.__dimensionsMaxLength = aValueConverted

  def __parseArgument08DimensionMaxHeight(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToValue(iArgument, True, 60, 5000, "__parseArgument08DimensionMaxHeight")
    if (aValueConverted is None):
      return
    self.__dimensionsMaxHeight = aValueConverted

  def __parseArgument09ClearanceMinHeight(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToValue(iArgument, True, 60, 5000, "__parseArgument09ClearanceMinHeight")
    if (aValueConverted is None):
      return
    self.__clearanceMinHeight = aValueConverted

  def __parseArgument10SuspensionWeight(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToValue(iArgument, False, 150, 500, "__parseArgument10SuspensionWeight")
    if (aValueConverted is None):
      return
    self.__suspensionWeight = aValueConverted

  def __parseArgumentConvertStringToBoolean(self, iArgument, iFunctionName):
    iArgumentSave = str(iArgument)
    iArgument = iArgument.strip().lower()
    if (iArgument in [ "1", "y", "true", "vrai", "wahr", "si", "sí", "ja", "yes", "oui" ]):
      return True
    if (iArgument in [ "0", "n", "false", "faux", "falsch", "falso", "no", "nein", "non" ]):
      return True
    print("[ERROR]: PorticoOptions." + iFunctionName + ": Failed to convert string [" + iArgumentSave + "] to a boolean type")
    return None

  def __parseArgument11AddReinforcements(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToBoolean(iArgument, "__parseArgument11AddReinforcements")
    if (aValueConverted is None):
      return
    self.__addReinforcements = aValueConverted

  def __parseArgument12AddSaintAndrewCross(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToBoolean(iArgument, "__parseArgument12AddSaintAndrewCross")
    if (aValueConverted is None):
      return
    self.__addSaintAndrewCross = aValueConverted

  def __parseArgument13AddPulleysSystem(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToBoolean(iArgument, "__parseArgument13AddPulleysSystem")
    if (aValueConverted is None):
      return
    self.__addPulleysSystem = aValueConverted

  def __parseArgument14AddElectricHoists(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToBoolean(iArgument, "__parseArgument14AddElectricHoists")
    if (aValueConverted is None):
      return
    self.__addElectricHoists = aValueConverted

  def __parseArgument15AddCurtains(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToBoolean(iArgument, "__parseArgument15AddCurtains")
    if (aValueConverted is None):
      return
    self.__addCurtains = aValueConverted

  def __parseArgumentConvertStringToColor(self, iArgument, iFunctionName):
    iArgumentSave = str(iArgument)
    iArgument = iArgument.strip().lower()
    if ((len(iArgument) > 1) and (iArgument[0] == "#")):
      iArgument = iArgument[1:]
    if (iArgument in [ "blanc", "blanco", "weiß", "white" ]):
      return "#ffffff"
    if (iArgument in [ "gris", "gris", "grau", "grey" ]):
      return "#808080"
    if (iArgument in [ "noir", "negro", "schwarz", "black" ]):
      return "#000000"
    if (iArgument in [ "rose", "rosa", "rosa", "pink" ]):
      return "#ffc0cb"
    if (iArgument in [ "magenta", "magenta", "magenta", "magenta" ]):
      return "#ff00ff"
    if (iArgument in [ "rouge", "rojo", "rot", "red" ]):
      return "#ff0000"
    if (iArgument in [ "orange", "naranja", "orange", "orange" ]):
      return "#ff8000"
    if (iArgument in [ "jaune", "amarillo", "gelb", "yellow" ]):
      return "#ffff00"
    if (iArgument in [ "vert", "verde", "grün", "green" ]):
      return "#008000"
    if (iArgument in [ "cyan", "cian", "cyan", "cyan" ]):
      return "#00ffff"
    if (iArgument in [ "bleu", "azul", "blau", "blue" ]):
      return "#0000ff"
    if (iArgument in [ "violet", "violeta", "lila", "purple" ]):
      return "#7f00ff"
    if (iArgument in [ "aluminium", "aluminio", "aluminium", "aluminum" ]):
      return "#848789"
    if (iArgument in [ "cuivre", "cuivre", "kupfer", "copper" ]):
      return "#b87333"
    if (iArgument in [ "métal", "metal", "metall", "metal" ]):
      return "#888b90"
    if (iArgument in [ "bois", "madera", "holz", "wood" ]):
      return "#966f33"
    if (iArgument in [ "marron", "marrón", "braun", "brown" ]):
      return "#a52a2a"
    if (iArgument in [ "beige", "beis", "beige", "beige" ]):
      return "#f5f5dc"
    if ((len(iArgument) == 6) and
        ((((iArgument[0] in [ "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f"])   and
           (iArgument[1] in [ "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f"]))  and
          ((iArgument[2] in [ "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f"])   and
           (iArgument[3] in [ "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f"]))) and
          ((iArgument[4] in [ "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f"])   and
           (iArgument[5] in [ "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f"])))):
      return iArgument
    print("[ERROR]: PorticoOptions." + iFunctionName + ": Failed to convert string [" + iArgumentSave + "] to a color type")
    return None

  def __parseArgument16PaintingWood(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToColor(iArgument, "__parseArgument16PaintingWood")
    if (aValueConverted is None):
      return
    self.__paintingWood = aValueConverted

  def __parseArgument17PaintingReinforcements(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToColor(iArgument, "__parseArgument17PaintingReinforcements")
    if (aValueConverted is None):
      return
    self.__paintingReinforcements = aValueConverted

  def __parseArgument18AddCurtains(self, iArgument):
    aValueConverted = self.__parseArgumentConvertStringToColor(iArgument, "__parseArgument18AddCurtains")
    if (aValueConverted is None):
      return
    self.__paintingCurtains = aValueConverted

  def __parseArguments(self):
    self.__parseArgument01Language              (self.__arguments[ 1])
    self.__parseArgument02CountryBuilding       (self.__arguments[ 2])
    self.__parseArgument03CountryBuying         (self.__arguments[ 3])
    self.__parseArgument04IndoorOutdoor         (self.__arguments[ 4])
    self.__parseArgument05SurroundingWalls      (self.__arguments[ 5])
    self.__parseArgument06DimensionMaxWidth     (self.__arguments[ 6])
    self.__parseArgument07DimensionMaxLength    (self.__arguments[ 7])
    self.__parseArgument08DimensionMaxHeight    (self.__arguments[ 8])
    self.__parseArgument09ClearanceMinHeight    (self.__arguments[ 9])
    self.__parseArgument10SuspensionWeight      (self.__arguments[10])
    self.__parseArgument11AddReinforcements     (self.__arguments[11])
    self.__parseArgument12AddSaintAndrewCross   (self.__arguments[12])
    self.__parseArgument13AddPulleysSystem      (self.__arguments[13])
    self.__parseArgument14AddElectricHoists     (self.__arguments[14])
    self.__parseArgument15AddCurtains           (self.__arguments[15])
    self.__parseArgument16PaintingWood          (self.__arguments[16])
    self.__parseArgument17PaintingReinforcements(self.__arguments[17])
    self.__parseArgument18AddCurtains           (self.__arguments[18])

  def __isInvalid(self, iValueToTest):
    if (iValueToTest is None):
      return True
    if ((isinstance(iValueToTest, str  )) and (iValueToTest == "" )):
      return True
    if ((isinstance(iValueToTest, int  )) and (iValueToTest == 0  )):
      return True
    if ((isinstance(iValueToTest, float)) and (iValueToTest == 0.0)):
      return True
    return False

  def Validate(self):
    if ((self.__isInvalid(kLanguage)) and (kLanguage != 0)):
      exitWithCodeError(2)
   #if (self.__isInvalid(self.__countryBuilding)):
   #  exitWithCodeError(3)
   #if (self.__isInvalid(self.__countryBuying)):
   #  exitWithCodeError(4)
    if (self.__isInvalid(self.__indoorOutdoor)):
      exitWithCodeError(5)
    if (self.__isInvalid(self.__surroundingWalls)):
      exitWithCodeError(6)
    if (self.__isInvalid(self.__dimensionsMaxWidth)):
      exitWithCodeError(7)
    if (self.__isInvalid(self.__dimensionsMaxLength)):
      exitWithCodeError(8)
    if (self.__isInvalid(self.__dimensionsMaxHeight)):
      exitWithCodeError(9)
    if (self.__isInvalid(self.__clearanceMinHeight)):
      exitWithCodeError(10)
    if (self.__isInvalid(self.__suspensionWeight)):
      exitWithCodeError(11)
    if (self.__isInvalid(self.__addReinforcements)):
      exitWithCodeError(12)
    if (self.__isInvalid(self.__addSaintAndrewCross)):
      exitWithCodeError(13)
    if (self.__isInvalid(self.__addPulleysSystem)):
      exitWithCodeError(14)
    if (self.__isInvalid(self.__addElectricHoists)):
      exitWithCodeError(15)
    if (self.__isInvalid(self.__addCurtains)):
      exitWithCodeError(16)
    if (self.__isInvalid(self.__paintingWood)):
      exitWithCodeError(17)
    if (self.__isInvalid(self.__paintingReinforcements)):
      exitWithCodeError(18)
    if (self.__isInvalid(self.__paintingCurtains)):
      exitWithCodeError(19)

class FreeCAD():
  def __init__(self, iOptions):
    self.__options                     = iOptions
    self.__documentName                = [ "MyPortico", "MonPortique", "MiPortico", "MeinPortikus" ][kLanguage]
    self.__groupPortico                = None
    self.__groupWallsFloorCeiling      = None
    self.__groupWalls                  = None
    self.__groupFloor                  = None
    self.__groupCeiling                = None
    self.__groupBeams                  = None
    self.__groupBeamsUpper             = None
    self.__groupBeamsLower             = None
    self.__groupBeamsJambs             = None
    self.__groupReinforcements         = None
    self.__groupReinforcementsBrackets = None
    self.__groupReinforcementsPlates   = None
    self.__groupAccessories            = None
    self.__groupAccessoriesHoists      = None
    self.__groupAccessoriesLights      = None
    self.__groupAccessoriesCurtains    = None
    self.__groupAccessoriesFelts       = None

  def createDocument(self):
    if (kFreeCADImportsSucceed is True):
      try:
        App.closeDocument(self.__documentName)
      except:
        print("[INFO]: Closing old version of document " + str(self.__documentName))
      try:
        App.newDocument(self.__documentName)
      except:
        return False
      return True

  def createGroups(self):
    if (kFreeCADImportsSucceed is True):
      self.__groupPortico                      = App.ActiveDocument.addObject(           "App::DocumentObjectGroup", "Group")
      self.__groupPortico.Label                = [ "Portico", "Portique", "Portico", "Portikus" ][kLanguage]
      self.__groupWallsFloorCeiling            = App.ActiveDocument.addObject(           "App::DocumentObjectGroup", "Group")
      self.__groupWallsFloorCeiling.Label      = [ "Walls_Floor_Ceiling", "Murs_Sol_Plafond", "Paredes_Suelo_Techo",  "WandeBodenDecke" ][kLanguage]
      self.__groupBeams                        = self.__groupPortico.newObject(          "App::DocumentObjectGroup", "Group")
      self.__groupBeams.Label                  = [ "Beams", "Poutres", "Vigas", "Balken" ][kLanguage]
      self.__groupReinforcements               = self.__groupPortico.newObject(          "App::DocumentObjectGroup", "Group")
      self.__groupReinforcements.Label         = [ "MetalReinforcements", "RenforcementsEnMetal", "RefuerzosMetalicos", "Metallverstarkungen" ][kLanguage]
      self.__groupAccessories                  = self.__groupPortico.newObject(          "App::DocumentObjectGroup", "Group")
      self.__groupAccessories.Label            = [ "Accessories", "Accessoires", "Accesorios", "Zubehor" ][kLanguage]
      self.__groupBeamsLower                   = self.__groupBeams.newObject(            "App::DocumentObjectGroup", "Group")
      self.__groupBeamsLower.Label             = [ "BeamsLowerPart", "PoutresPartieBasse", "VigasParteInferior", "BalkenUnterteil" ][kLanguage]
      self.__groupBeamsUpper                   = self.__groupBeams.newObject(            "App::DocumentObjectGroup", "Group")
      self.__groupBeamsUpper.Label             = [ "BeamsUpperPart", "PoutresPartieHaute", "VigasParteSuperior", "BalkenOberteil" ][kLanguage]
      self.__groupBeamsJambs                   = self.__groupBeams.newObject(            "App::DocumentObjectGroup", "Group")
      self.__groupBeamsJambs.Label             = [ "BeamsJambs", "PoutresJambages", "VigasJambas", "Balkenpfostenteil" ][kLanguage]
      self.__groupReinforcementsBrackets       = self.__groupReinforcements.newObject(   "App::DocumentObjectGroup", "Group")
      self.__groupReinforcementsBrackets.Label = [ "MetalBracket", "EquerresEnMetal", "SoportesDeMetal", "Metallklammern" ][kLanguage]
      self.__groupReinforcementsPlates         = self.__groupReinforcements.newObject(   "App::DocumentObjectGroup", "Group")
      self.__groupReinforcementsPlates.Label   = [ "MetalFlatPlates", "PlaquesDeMetalPlates", "PlacasPlanasDeMetal", "FlacheMetallplatten" ][kLanguage]
      self.__groupAccessoriesHoists            = self.__groupAccessories.newObject(      "App::DocumentObjectGroup", "Group")
      self.__groupAccessoriesHoists.Label      = [ "ElectricHoists", "PalansElectriques", "PolipastosElectricos", "ElektrischeHebezeuge" ][kLanguage]
      self.__groupAccessoriesLights            = self.__groupAccessories.newObject(      "App::DocumentObjectGroup", "Group")
      self.__groupAccessoriesLights.Label      = [ "Lights", "Lumieres", "Luces", "Lichter" ][kLanguage]
      self.__groupAccessoriesCurtains          = self.__groupAccessories.newObject(      "App::DocumentObjectGroup", "Group")
      self.__groupAccessoriesCurtains.Label    = [ "Curtains", "Rideaux", "Cortinas", "Vorhange" ][kLanguage]
      self.__groupAccessoriesFelts             = self.__groupAccessories.newObject(      "App::DocumentObjectGroup", "Group")
      self.__groupAccessoriesFelts.Label       = [ "Felts", "Feutrines", "Fieltros", "Filze" ][kLanguage]
      self.__groupFloor                        = self.__groupWallsFloorCeiling.newObject("App::DocumentObjectGroup", "Group")
      self.__groupFloor.Label                  = [ "Floor", "Sol", "Suelo", "Boden" ][kLanguage]
      self.__groupCeiling                      = self.__groupWallsFloorCeiling.newObject("App::DocumentObjectGroup", "Group")
      self.__groupCeiling.Label                = [ "Ceiling", "Plafond", "Techo", "Decke" ][kLanguage]
      self.__groupWalls                        = self.__groupWallsFloorCeiling.newObject("App::DocumentObjectGroup", "Group")
      self.__groupWalls.Label                  = [ "Walls", "Murs", "Paredes", "Wande" ][kLanguage]

  def createAntiSlipRubbers(self):
    return

def main(iArguments):
  print(  "[INFO]: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " => Starting portico generator script")
  aOptions = PorticoOptions(iArguments)
  aOptions.Validate()
  print(  "[INFO]: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " => Validating script arguments...........[SUCCESS]")
  if (kFreeCADImportsSucceed is False):
    print("[INFO]: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " => Importing FreeCAD libraries...........[FAILURE]")
    exitWithCodeError(20)
  print(  "[INFO]: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " => Importing FreeCAD libraries...........[SUCCESS]")
  aFreeCAD = FreeCAD(aOptions)
  if (aFreeCAD.createDocument() is False):
    print("[INFO]: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " => Creating FreeCAD document.............[FAILURE]")
    exitWithCodeError(21)
  print(  "[INFO]: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " => Creating FreeCAD document.............[SUCCESS]")
  if (aFreeCAD.createGroups() is False):
    print("[INFO]: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " => Creating FreeCAD groups...............[FAILURE]")
    exitWithCodeError(22)
  print(  "[INFO]: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " => Creating FreeCAD groups...............[SUCCESS]")
  if (aFreeCAD.createAntiSlipRubbers() is False):
    print("[INFO]: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " => Creating Anti-slip rubber.............[FAILURE]")
    exitWithCodeError(23)
  print(  "[INFO]: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " => Creating Anti-slip rubber.............[SUCCESS]")
  return (0)

if (kFreeCADImportsSucceed is True):
	main([ "", "FR", "FRANCE", "FRANCE", "INSIDE", "WW:NW:SW:NW", "3470mm", "2000", "2450", "1850", "180", "YES", "TRUE", "1", "YES", "TRUE", "WOOD", "METAL", "BLACK" ])
else:
  if (__name__ == '__main__'):
    if (((len(sys.argv) == 1) or ((len(sys.argv) == 2) and (sys.argv[1] == "TEST")))):
      sys.exit(main([ "", "FR", "FRANCE", "FRANCE", "INSIDE", "WW:NW:SW:NW", "3470mm", "2000", "2450", "1850", "180", "YES", "TRUE", "1", "YES", "TRUE", "WOOD", "METAL", "BLACK" ]))
    if (len(sys.argv) != 19):
      exitWithCodeError(1)
    sys.exit(main(sys.argv))