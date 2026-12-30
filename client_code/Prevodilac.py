# E2I PREVODILAC 
#https://gorgeous-small-dog.anvil.app
import re


try:

    import sys
    import os
    IMA_OS = True
except ImportError:
    IMA_OS = False

_BEZ_E_OSNOVE = (
    'nisa','nisi','nisu',
    'sutr','naks','nism'
)


EXACT = {
    #'anae': 'anaeee',
     'razmenama': 'razmjenama', 'bezgrešan': 'bezgriješan',
    'nesvestan': 'nesvjestan', 'verovatan': 'vjerovatan', 'zahtevima': 'zahtjevima',
    'izvestan': 'izvjestan', 'netrezan': 'netrijezan', 'neutešan': 'neutješan',
    'razmenom': 'razmjenom', 'svetlost': 'svjetlost', 'zasedama': 'zasjedama',
    'cvetnom': 'cvjetnom','nemošću': 'nijemošću', 'preseći': 'presjeći', 'razmena': 'razmjena',
    'razmenu': 'razmjenu', 'senkama': 'sjenkama', 'svestan': 'svjestan',
    'svećama': 'svijećama', 'verzija': 'verzija', 'zahteve': 'zahtjeve',
    'zahtevu': 'zahtjevu', 'zahtevi': 'zahtjevi', 'zavesom': 'zavjesom',
    'belima': 'bijelima', 'celima': 'cijelima','cvetan': 'cvjetan','cvetnu': 'cvjetnu', 'dedama': 'djedovima',
    'drugde': 'drugdje', 'grešan': 'griješan', 'gdegod': 'gdjegod',
    'najpre': 'najprije', 'napred': 'naprijed', 'nemima': 'nijemima',
    'oduvek': 'oduvijek', 'peskom': 'pijeskom', 'odseći': 'odsjeći',
    'peškir': 'peškir', 'poseći': 'posjeći','preveo': 'preveo', 'prosek': 'prosijek',
    'rečima': 'riječima', 'rekama': 'rijekama', 'senkom': 'sjenkom',
    'smešan': 'smiješan', 'sredom': 'srijedom', 'srećan': 'srećan',
    'svećom': 'svijećom', 'trezan': 'trijezan', 'utešan': 'utješan',
    'zaseći': 'zasjeći', 'zaseda': 'zasjeda', 'zasede': 'zasjede',
    'zasedi': 'zasjedi', 'zasedu': 'zasjedu', 'zahtev': 'zahtjev',
    'zauvek': 'zauvijek', 'zavesa': 'zavjesa', 'zavese': 'zavjese',
    'zavesi': 'zavjesi', 'zavesu': 'zavjesu', 'beloj': 'bijeloj',
    'celoj': 'cijeloj','celom': 'cijelom', 'dedom': 'djedom',
    'donde': 'donde','doveo': 'doveo', 'iseći': 'isjeći',
    'nigde': 'nigdje', 'odeća': 'odjeća', 'odeći': 'odjeći',
    'odeću': 'odjeću', 'otpre': 'otprije', 'pesak': 'pijesak',
    'peska': 'pijeska', 'pesku': 'pijesku', 'pevac': 'kokot',
    'petao': 'pijetao','počeo': 'počeo','redak': 'rijedak',
    'rekao': 'rekao', 'rekla': 'rekla', 'rekom': 'rijekom',
    'razne': 'razne', 'rečju': 'riječju', 'senka': 'sjenka',
    'senke': 'sjenke', 'senci': 'sjenci', 'senku': 'sjenku',
    'sreda': 'srijeda', 'sredu': 'srijedu', 'svest': 'svijest',
    'sveća': 'svijeća', 'sveće': 'svijeće', 'sveću': 'svijeću',
    'sveći': 'svijeći', 'svećo': 'svijećo', 'tesan': 'tijesan',
    'vreme': 'vrijeme', 'beda': 'bijeda','bedi': 'bijedi',
    'bedu': 'bijedu','bede': 'bijede','bela': 'bijela', 
    'bele': 'bijele',
    'beli': 'bijeli', 'belo': 'bijelo', 'belu': 'bijelu',
    'cela': 'cijela', 'cele': 'cijele', 'celi': 'cijeli',
    'celo': 'cijelo', 'celu': 'cijelu', 'cvet': 'cvijet',
    'cvetu': 'cvijetu','cvete': 'cvijete','cveti': 'cvijeti', 
    'cveće': 'cvijeće','cveću': 'cvijeću','cveća': 'cvijeća', 'deca': 'djeca',
    'dece': 'djece', 'deci': 'djeci', 'deco': 'djeco',
    'decu': 'djecu', 'deda': 'djed', 'dede': 'djedovi',
    'dedu': 'djedu', 'dedi': 'djedi', 'dele': 'dijele',
    'dete': 'dijete', 'dole': 'dolje', 'hteo': 'htio',
    'igde': 'igdje', 'lepa': 'lijepa', 'lepe': 'lijepe',
    'lepi': 'lijepi', 'lepo': 'lijepo', 'lepu': 'lijepu',
    'leta': 'ljeta', 'leto': 'ljeto', 'mera': 'mjera',
    'mere': 'mjere', 'meri': 'mjeri', 'meru': 'mjeru',
    'neme': 'nijeme', 'nemi': 'nijemi', 'nemo': 'nijemo',
    'nisu': 'nijesu', 'plen': 'plijen', 'reči': 'riječi',
    'reka': 'rijeka', 'reke': 'rijeke', 
    'reku': 'rijeku', 'seći': 'sjeći', 'smeo': 'smio',
    'tela': 'tijela', 'telo': 'tijelo', 'telu': 'tijelu',
    'umeo': 'umio', 'uvek': 'uvijek', 'uvid': 'uvid','uzeo': 'uzeo',
    'veka': 'vijeka', 'veku': 'vijeku', 'vide': 'vide',
    'vole': 'vole', 'žele': 'žele', 'beo': 'bijel',
    'bes': 'bijes', 'ceo': 'cio', 'cev': 'cijev',
    'deo': 'dio', 'dev': 'djev', 'dve': 'dvije',
    'gde': 'gdje', 'lek': 'lijek', 'lep': 'lijep',
    'leš': 'leš', 'obe': 'obje', 'pre': 'prije',
    'reč': 'riječ', 'seo': 'sio','sme': 'smije', 'ume': 'umije',
    'vek': 'vijek',
}

STEMS = {
    'drugostepen': 'drugostepen', 'međuzvezdan': 'međuzvjezdan', 'predstavnik': 'predstavnik',
    'nepogrešiv': 'nepogrešiv', 'nepoverenj': 'nepovjerenj', 'obaveštenj': 'obavještenj',
    'pretpostav': 'pretpostav', 'najzahtev': 'najzahtjev', 'podrazume': 'podrazumije',
    'pravoverc': 'pravovjern', 'presecanj': 'presijecanj','pripovedk': 'pripovjedk', 'razrešenj': 'razrješenj',
    'snabdeven': 'snabdjeven', 'sprečavanj': 'sprječavanj', 'unapređenj': 'unaprjeđenj',
    'dodeljen': 'dodijeljen', 'doprinos': 'doprinos', 'dragocen': 'dragocjen',
     'opredeli': 'opredijeli', 'opredelj': 'opredjelj',
    'petomese': 'petomjese', 'pomeranj': 'pomjeranj', 'ponedelj': 'ponedjelj',
    'potkolen': 'potkoljen', 'potpreds': 'potpredsj', 'poverenj': 'povjerenj',
    'predvide': 'predvidje', 'pregreja': 'pregrija', 'preteran': 'pretjeran',
    'pretrpel': 'pretrpjel', 'primenju': 'primjenju','pripoved': 'pripovijed', 
    'pripovet': 'pripovjet','privredn': 'privredn',
    'prosveti': 'prosvjeti', 'ravnomer': 'ravnomjer','razmenit': 'razmijenit', 'sporazum': 'sporazum',
    'svestran': 'svestran', 'verovatn': 'vjerovatn', 'zahtevat': 'zahtijevat',
    'zakasnel': 'zakašnjel', 'zasenjen': 'zasjenjen', 'zastarel': 'zastarjel',
    'zaveštan': 'zavještan', 'bezuspe': 'bezuspje', 'crvenet': 'crvenjet',
    'crvenel': 'crvenjel', 'delegat': 'delegat', 'delikat': 'delikat',
    'doprine': 'doprinije',  'doživel': 'doživjel',
    'doživet': 'doživjet', 'izbegav': 'izbjegav',  'leticij': 'leticij',
    'malolet': 'maloljet', 'nadžive': 'nadživje', 'naleplj': 'naljeplj',
    'napredn': 'napredn', 'napredo': 'napredo', 'napretk': 'napretk',
    'nasledn': 'nasljedn', 'neizmer': 'neizmjer', 'neizbež': 'neizbjež',
    'neverov': 'nevjerov', 'obavest': 'obavijest', 'obavešt': 'obavješt',
    'obezbed': 'obezbijed', 'obezbeđ': 'obezbjeđ', 'ocenjen': 'ocijenjen',
    'ocenjiv': 'ocjenjiv', 'odeljak': 'odjeljak','oslepel': 'oslijepil',
    'oslepet': 'oslijepjet','ostaret': 'ostarjet',
    'ostarat': 'ostarit','ostaret': 'ostarit', 'osvedoč': 'osvjedoč',
    'osvetli': 'osvijetli', 'osvetlj': 'osvjetlj', 'penelop': 'penelop',
    'podsmeh': 'podsmjeh', 'pogreši': 'pogriješi', 'pogrešk': 'pogrešk',
    'poletet': 'poletjet', 'pomešan': 'pomiješan','poprek': 'poprijek', 'poverlj': 'povjerlj',
    'povreda': 'povreda', 'povredu': 'povredu', 'prebole': 'prebolje',
    'predlog': 'prijedlog', 'premest': 'premjest', 'premešt': 'premješt',
    'prethod': 'prethod', 'primedb': 'primjedb', 'primeni': 'primijeni',
    'primeno': 'primjeno', 'primenj': 'primijenj', 'primeti': 'primijeti',
    'procena': 'procjena', 'procenj': 'procjenj', 'procenu': 'procjenu',
    'promeni': 'promijeni', 'prosvet': 'prosvjet', 'punolet': 'punoljet',
    'rascepi': 'rascijepi', 'rasejan': 'rasijan', 'razbole': 'razbolje',
    'razmenj': 'razmjenj', 'sedelac': 'sjedelac','smešten': 'smješten', 'snabdev': 'snabdijev',
    'telefon': 'telefon', 'tromese': 'tromjese', 'umetnik': 'umjetnik',
    'ubeđenj': 'ubjeđenj',
    'verenik': 'vjerenik', 'vrednov': 'vrednov','zanemet': 'zanijemjet',
    'zanemel': 'zanijemjel','zamenic': 'zamjenic',
    'zamenik': 'zamjenik', 'zaplena': 'zapljena', 'zaplene': 'zapljene',
    'zapleni': 'zaplijeni', 'zaplenu': 'zapljenu','zvezdan': 'zvjezdan', 'belešk': 'bilješk',
    'bekstv': 'bjekstv', 'bezbed': 'bezbjed','bledet': 'blijedjet', 'cepnut': 'cjepnut',
    'dedukt': 'dedukt', 'delimi': 'djelimi', 'delima': 'djelima',
    'detalj': 'detalj', 'detinj': 'djetinj', 'dodeli': 'dodijeli',
    'dodelj': 'dodjelj', 'dospel': 'dospjel','dospet': 'dospjet', 'eksten': 'eksten',
    'gnezdo': 'gnijezdo', 'grejat': 'grijat', 'izgore': 'izgorje','izelic' : 'iźelic',
    'izmena': 'izmjena', 'izvesn': 'izvjesn', 'kolevk': 'kolijevk',
    'lepljiv': 'ljepljiv', 'letarg': 'letarg', 'letimi': 'letimi',
    'medved': 'medvjed', 'menjač': 'mjenjač', 'mleven': 'mljeven',
    'najlep': 'najljep', 'nalepi': 'nalijepi', 'nalepn': 'naljepn',
    'namenj': 'namijenj', 'namešt': 'namješt', 'nasled': 'naslijed','nasmej': 'nasmij',
    'navest': 'navest', 'navode': 'navode', 'nedelj': 'nedjelj','negova': 'njegova',
    'neizbe': 'neizbje', 'neretk': 'nerijetk', 'neuspe': 'neuspje',
    'nevest': 'nevjest','obelod': 'objelod', 'odeven': 'odjeven','odmena': 'odmjena',
    'odmene': 'odmijene','odmeni': 'odmijeni','odmenu': 'odmjenu',
    'oslepe': 'oslijepe','otpeva': 'otpjeva',
    'pesnik': 'pjesnik','plenid': 'pljenid', 'pesnič': 'pjesnič', 'pesnic': 'pjesnic',
    'pešačk': 'pješačk', 'peščan': 'pješčan','peščar': 'pješčar', 'pevanj': 'pjevanj',
    'pismen': 'pismen', 'pobedi': 'pobijedi', 'pobegl': 'pobjegl',
    'podela': 'podjela', 'podelj': 'podijelj', 'podseć': 'podsjeć',
   'polude': 'poludje' ,'pomera': 'pomijera', 'porekl': 'porijekl', 'poretk': 'poretk',
    'posled': 'posljed', 'posred': 'posred', 'posvet': 'posvet',
     'povest': 'povijest', 'predse': 'predsje',
    'predst': 'predst', 'preduz': 'preduz', 'prenes': 'prenes',
    'prener': 'prener','prepev': 'prepjev','presej': 'presij',
    'presel': 'presel', 'prevar': 'prevar', 'preživ': 'preživj',
    'pridev': 'pridjev', 'primer': 'primjer', 'primet': 'primjet',
    'prispe': 'prispje', 'procen': 'procjen', 'promen': 'promjen',
     'prosle': 'proslije', 'proter': 'protjer',
    'prover': 'provjer', 'rascep': 'rascjep', 'razmer': 'razmjer',
    'razume': 'razumije', 'redosl': 'redoslj', 'reklam': 'reklam',
    'rešenj': 'rješenj', 'revers': 'revers', 
    'savest': 'savjest', 'sečenj': 'sječenj', 'sedišt': 'sjedišt',
    'sedeoc': 'sjedioc','sedelac': 'sjedilac',
    'semest': 'semest', 'smatra': 'smatra', 'smejat': 'smijat',
    'stepen': 'stepen', 'strelj': 'strijelj', 'svetlo': 'svjetlo',
    'svetsk': 'svjetsk', 'svećnj': 'svijećnj', 'svugde': 'svugdje',
    'stedet': 'stedjet', 'stidet': 'stidjet', 'stidel': 'stidjel',
    'štedet': 'štedjet', 'štedel': 'štedjel', 'ubeđen': 'ubijeđen',
    'unapre': 'unaprije', 'unešen': 'unešen', 'usmeni': 'usmeni',
    'uživel': 'uživjel', 'vaspit': 'vaspit', 'venčal': 'vjenčal',
    'venčan': 'vjenčan', 'verand': 'verand','verbal': 'verbal', 'vernic': 'vjernic',
    'verova': 'vjerova', 'volont': 'volont', 'vremen': 'vremen',
    'zabele': 'zabilje', 'zameni': 'zamijeni', 'zamenj': 'zamjenj',
    'zaplen': 'zaplijen', 'zapose': 'zaposje', 'zaposl': 'zapošlj',
    'zaseok': 'zasiok','zasnež': 'zasnjež',
    'železn': 'željezn', 'ameri': 'ameri', 'beleg': 'biljeg',
    'belež': 'biljež', 'belil': 'bjelil', 'belog': 'bjelog','belom': 'bijelom',
    'bolet': 'boljet', 'bolel': 'boljel', 'cedil': 'cjedil',
    'celin': 'cjelin', 'celob': 'celob', 'celog': 'cijelog',
    'celok': 'celok', 'cenar': 'cenar', 'cenit': 'cijenit','cepka': 'cjepka',
    # 'cepan': 'cjepan', 'cepaj': 'cijepaj', 
    'cveta': 'cvijeta','dalek': 'dalek',
    'decem': 'decem', 'dečac': 'dječac','dečač': 'dječač',
    'dečak': 'dječak','delat': 'djelat', 'delim': 'dijelim',
    'delov': 'djelov', 'deluj': 'djeluj', 'detet': 'djetet',
    'devet': 'devet', 'devoj': 'djevoj', 'dečač': 'dječač',
    'dodel': 'dodjel', 'donel': 'donijel', 'dones': 'dones','doter': 'dotjer',
    'goret': 'gorjet', 'gorel': 'gorjel', 'greja': 'grija',
    'greši': 'griješi', 'grešn': 'griješn', 'hlepč': 'hljepč','izest' : 'iźest',
    'inves': 'inves', 'isten': 'isten', 'izmen': 'izmjen','izmer': 'izmjer',
    'izned': 'izned', 'iznet': 'iznijet', 'izves': 'izvjes',
    'izveš': 'izvješ', 'kamer': 'kamer', 'karak': 'karak',
    'kolen': 'koljen', 'kolev': 'kolijev', 'koren': 'korijen',
    'kvenc': 'kvenc', 'lebde': 'lebdje','lekar': 'ljekar', 'lekov': 'ljekov',
    'lepil': 'ljepil','lepim': 'lijepim', 'lepit': 'lijepit',
    'lepog': 'lijepog', 'lepoj': 'ljepoj',
    'lepot': 'ljepot', 'lestv': 'ljestv', 'letak': 'letak',
    'letal': 'letal', 'letel': 'letjel', 'letet': 'letjet',
    'letis': 'letis', 'letnj': 'ljetnj', 'leton': 'leton',
    'levic': 'ljevic', 'levič': 'ljevič', 'lečeć': 'liječeć',
    'liter': 'liter', 'menja': 'mijenja', 'meram': 'mjeram',
    'meril': 'mjeril', 'mesec': 'mjesec', 'meseč': 'mjeseč',
    'mešav': 'mješav', 'milev': 'milev','mlečn': 'mlječn', 'model': 'model',
    'molek': 'molek', 'mrzet': 'mrzjet', 'mrzel': 'mrzjel',
    'namer': 'namjer', 'napad': 'napad', 'nared': 'nared',
    'nasme': 'nasmije','navej': 'navij', 'nedel': 'nedjel', 'negde': 'negdje',
    'nemac': 'njemac', 'nemač': 'njemač', 'nemoć': 'nemoć',
    'never': 'nevjer', 'numer': 'numer', 'obele': 'obilje',
    'obesh': 'obesh', 'obest': 'obijest', 'obeše': 'obješe',
    'obole': 'obolje', 'oceni': 'ocijeni', 'ocenu': 'ocjenu',
    'ocenj': 'ocjenj', 'odelj': 'odjelj', 'odnel': 'odnijel',
    'odnet': 'odnijet','odneć': 'odnijeć', 'odole': 'odolje',
    'odves': 'odves', 'opsed': 'opsjed',
    'oseća': 'osjeća', 'osmeh': 'osmjeh',
    'osvet': 'osvjet','pesko': 'pjesko',
    'pesam': 'pjesam', 'pevuš': 'pjevuš', 'pevuc': 'pjevuc',
    'pevač': 'pjevač','pleni': 'plijeni',  'pobeg': 'pobjeg', 'podel': 'podijel',
    'podne': 'podne', 'pomer': 'pomjer','ponet': 'ponijet',
    'ponel': 'ponijel', 'posed': 'posjed',
    'poset': 'posjet', 'poseć': 'posjeć', 'posle': 'poslije','poter': 'potjer',
    'pover': 'povjer', 'povre': 'povrije', 'požel': 'poželj',
    'prene': 'prenije', 'preti': 'prijeti', 'prese': 'presje',
    'preve': 'preve', 'prole': 'prolje', 'prose': 'prosje','puteš': 'puteš',
    'rasej': 'rasijan', 'razne': 'raznje', 'razre': 'razrije',
    'rešav': 'rješav', 'rešen': 'riješen', 'saose': 'saosje',
    'saves': 'savjes','savet': 'savjet', 'scena': 'scena', 'scene': 'scene',
    'sceni': 'sceni', 'sceno': 'sceno', 'scenu': 'scenu',
    'sečiv': 'sječiv', 'sedeć': 'śedeć','sedom': 'sijedom', 
    'sejat': 'sijat','sekir': 'śekir',
    'sever': 'śever', 'sleta': 'slijeta', 'smeni': 'smijeni',
    'smenj': 'smjenj', 'smest': 'smjest', 'smešt': 'smješt',
    'smeši': 'smiješi', 'smeše': 'smiješe', 'smešn': 'smiješn',
    'snešk': 'snješk', 'sneži': 'snježi', 'sneža': 'snježa',
    'spreč': 'spriječ', 'stale': 'stale','strel': 'strijel', 
    'sutra': 'śutra','sused': 'susjed',
    'svedo': 'svjedo', 'svesn': 'svjesn', 'svest': 'svijest',
    'svetl': 'svijetl', 'sveža': 'svježa', 'sveže': 'svježe',
    'sveži': 'svježi', 'svežu': 'svježu', 'svide': 'svidje',
    'teles': 'tjeles','telev': 'telev', 'telim': 'tijelim', 
    'teraz': 'teraz','tešnj': 'tješnj',
    'trezn': 'trijezn', 'trpel': 'trpjel', 'trpet': 'trpjet',
    'ubeđe': 'ubijeđe', 'ubeđu': 'ubjeđu', 'ucena': 'ucjena',
    'ucene': 'ucjene', 'uceni': 'ucijeni', 'ucenu': 'ucjenu',
    'umere': 'umjere', 'umest': 'umjest', 'umeti': 'umjeti',
    'umetn': 'umjetn', 'usled': 'usljed', 'usmen': 'usmen',
    'usmer': 'usmjer', 'uspeh': 'uspjeh', 'uspev': 'uspijev',
    'uvest': 'uvest','uvežb': 'uvježb', 'uvide': 'uvidje', 
    'uvred': 'uvrijed', 'uvređ': 'uvrijeđ','vekov': 'vjekov','večit': 'vječit',
    'venac': 'vijenac', 'venča': 'vjenča','veran': 'vjeran', 'verid': 'vjerid',
    'veruj': 'vjeruj', 'vetar': 'vjetar', 'vesti': 'vijesti',
    'vežba': 'vježba','vejav': 'vijav','vever': 'vjever',
    'videl': 'vidjel', 'videt': 'vidjet',
    'videv': 'vidjev', 'vredn': 'vrijedn', 'vređa': 'vrijeđa',
    'vreme': 'vrijeme', 'vrtet': 'vrtjet', 'vrtel': 'vrtjel',
    'zamen': 'zamjen', 'zamer': 'zamjer', 'zapev': 'zapjev','zapre': 'zapre',
    'zased': 'zasijed','zasel': 'zasjel','zases': 'zasjes','zavej': 'zavij',
    'zaver': 'zavjer', 'zaves': 'zavjes','zavet': 'zavjet',
    'zvezd': 'zvijezd', 'čovek': 'čovjek', 'želel': 'željel',
    'želet': 'željet', 'živel': 'živjel', 'živet': 'živjet',
    'živev': 'živjev', 'žudel': 'žudel', 'žutet': 'žutjet',
    'žutel': 'žutjel', 'wonde': 'wonde', 'beda': 'bijeda',
    'bedn': 'bijedn', 'besk': 'besk', 'besn': 'bijesn',
    'besp': 'besp', 'besv': 'besvj','beše': 'bješe', 
    'behu': 'bjehu','beža': 'bježa',
    'bled': 'blijed', 'bleđ': 'bljeđ', 'breg': 'brijeg',
    'cedi': 'cijedi','celc': 'cjelc', 'cena': 'cijena', 
    'ceni': 'cijeni','cent': 'cent', 'cenu': 'cijenu',
    'cepa': 'cijepa', 'crev': 'crijev',  'deci': 'deci',
    'deco': 'djeco', 'deli': 'dijeli', 'dele': 'dijele',
     'deči': 'dječi','dečj': 'dječij',
    'deob': 'diob', 'done': 'donije',
    'dozv': 'dozv','dren': 'drijen', 'dvem': 'dvjem', 'gnev': 'gnjev',
    'greh': 'grijeh', 'hleb': 'hljeb', 'htel': 'htjel',
    'isec': 'isijec', 'izbe': 'izbje', 'izel' : 'iźel',
    'lepš': 'ljepš','leka': 'lijeka', 'leku': 'lijeku', 'lenj': 'lijen',
    'letv': 'letv', 'leva': 'lijeva', 'leve': 'lijeve',
    'levi': 'lijevi', 'levo': 'lijevo', 'levu': 'lijevu',
    'leče': 'liječe', 'leči': 'liječi', 'lešn': 'lješn',
    'mehu': 'mjehu', 'mese': 'mjese','mesi': 'mijesi',
    'mese': 'mijese', 'mesn': 'mjesn',
    'mest': 'mjest', 'meša': 'miješa', 'mlek': 'mlijek',
    'nemc': 'njemc', 'neme': 'nijeme', 'nega': 'njega',
    'nežn': 'nježn', 'nezi': 'njezi','nisa': 'nijesa',
    'nisi': 'nijesi','nism': 'nijesm','niste': 'nijeste',
    'nisu': 'nijesu', 'obes': 'objes',
    'ocen': 'ocjen', 'odel': 'odijel', 'odse': 'odsje',
    'onde': 'ondje', 'oset': 'osjet', 'ovde': 'ovdje',
    'over': 'ovjer', 'pesm': 'pjesm', 'pena': 'pjena',
    'peno': 'pjeno', 'peni': 'pjeni', 'pene': 'pjene',
    'penu': 'pjenu','petl': 'pijetl', 'peva': 'pjeva', 
    'peša': 'pješa',
    'peši': 'pješi','prst': 'prst', 'retk': 'rijetk', 'reči': 'riječi',
    'rečn': 'rječn', 'reši': 'riješi', 'scen': 'scen',
    'sedn': 'śedn', 'seme': 'śeme', 'sest': 'śest',
    'seti': 'sjeti','seća': 'sjeća',
    'slep': 'slijep', 'smeh': 'smijeh', 'smej': 'smij',
    'smel': 'smjel', 'smem': 'smijem','smen': 'smjen', 'smer': 'smjer',
    'smes': 'smjes','smet': 'smijet', 'sneg': 'snijeg', 'sten': 'stijen',
    'teme': 'tjeme', 'tera': 'tjera', 'tesn': 'tijesn',
    'ubed': 'ubijed', 'umem': 'umijem','umet': 'umjet',
    'unel': 'unijel','unet': 'unijet',
    'uspe': 'uspje', 'uteh': 'utjeh','uteš': 'utješ', 'uver': 'uvjer',
    'čove': 'čovje', 'večn': 'vječn','venc': 'vijenc', 'vers': 'vjers',
    'vera': 'vjera', 'vere': 'vjere', 'veri': 'vjeri','vern': 'vjern',
    'veru': 'vjeru', 'vetr': 'vjetr', 'veći': 'veći',
    'veče': 'veče', 'večn': 'vječn', 'vešt': 'vješt',
    'vode': 'vode', 'vole': 'volje', 'volj': 'volj',
    'vred': 'vrijed', 'zdel': 'zdjel','zeva': 'zijeva', 
    'zver': 'zvijer','žele': 'žele',
}



STEM_FRAZE = {
    # --- Fraze koje se IJEKAVIZIRAJU ---
    'Savet za ljudska prava UN': 'Savjet za ljudska prava UN',
    'Savet bezbednosti UN': 'Savjet bezbjednosti UN',
    'Savet Evropsk unij': 'Savjet Evropske unije',
    'Bel kraljic': 'Bijel kraljic',
    'Savet Evrop': 'Savjet Evrop',
    'Deda Mraz': 'Djed Mraz',
    'Snešk Beli': 'Snješk Bijeli',
    'Snesk Belic': 'Snješk Bijelić',
    'Mlečn put': 'Mlječn put',
    'Mlecn put': 'Mlječn put',
    'Već Evrop': 'Vijeć Evrop',
    'Vec Evrop': 'Vijeć Evrop',
    'Bel kuć': 'Bijel kuć',
'Savet za nacionaln bezbednost': 'Savjet za nacionaln bezbjednost',
'Savet za odbranu i bezbednost': 'Savjet za odbranu i bezbjednost',
'Savet za regionaln saradnj': 'Savjet za regionaln saradnj',
'Savet za stran investitor': 'Savjet za stran investitor',
'Svetsk zdravstven organizacij': 'Svjetsk zdravstven organizacij',
'Svetsk trgovinsk organizacij': 'Svjetsk trgovinsk organizacij',
'Svetsk bank': 'Svjetsk bank',

    # --- Fraze koje se NE IJEKAVIZIRAJU (ostaju ekavske i zaštićene od daljeg prevoda) ---
    'Crven zvezd': 'Crven zvezd',
    'Svet kompjuter': 'Svet kompjuter',
}







KONTEKST_MAPE = [
    {'ekavski': {'sedela', 'sedeli', 'sedeo', 'sedio', 'sede', 'sedu', 'sedi', 'sedog', 'sedoh', 'sedeti', 'sedenje', 'sedenju', 'sedite','seda'},
     'kljucevi1': ('brad', 'zalisc', 'star', 'godin', 'glav', 'vlas', 'obrv', 'mrsi', 'kosa', 'kose', 'kosi', 'kosu', 'kosom'),
     'mape_grupa1': {'sedela': 'sijedila', 'sedeli': 'sijedili', 'sedeo': 'sijedio', 'sedio': 'sijedio', 'sede': 'sijede', 'sedu': 'sijedu', 'sedi': 'sijedi', 'sedog': 'sijedog', 'sedoh': 'sijedoh', 'sedeti': 'sijedjeti','sedenje':'sijedjenje','sedenju':'sijedjenju','sedite':'sijedite','seda':'sijeda'},
     'mape_grupa2': {'sedela': 'sjedjela', 'sedeli': 'sjedjeli', 'sedeo': 'sjedio', 'sedio': 'sjedio', 'sede': 'sjede', 'sedu': 'sjedu', 'sedi': 'sjedi', 'sedog': 'sjedog', 'sedoh': 'sjedoh', 'sedeti': 'sjedjeti','sedenje':'sjedjenje','sedenju':'sjedjenju','sedite':'sjedite','seda':'sjeda'}},
    {'ekavski': {'svet', 'sveta', 'svetu', 'svetom', 'svetovi', 'svetova', 'svetovima','svete'},
     'kljucevi1': ("čitav", "citav", "celog", "celom", "celim", "cijel",
    "savremen", "modern", "današnj", "danasnj",
    "stvarn", "realn", "spoljn", "spoljašnj", "spoljasnj", "unutrašnj", "unutrasnj",
    "podzemn", "životinjsk", "zivotinjsk", "biljn", "digitaln", "virtueln", "treć", "trec",
    "star", "novog", "novom", "novim", "novi",
    "obić", "obic", "obiš", "obis", "proputov", "osvoj", "osvaj",
    "promen", "promjen", "spas", "spasil", "upozn", "vide", "vidje", "vidj", "posmatr","vidi",
    "napust", "napušt", "menj", "mjenj", "okreć", "okrec", "okret",
    "funkcioniš", "funkcionis", "propad", "propast", "napred", "gled", "prat",
    "kraj", "početak", "pocetak", "početk", "pocetk", "čudo", "cudo", "čuda", "cuda", "čudu", "cudu", "mapu", "mape", "mapi", "mapom",
    "prvenstv", "prvak", "stanovnik", "stanovnic", "građanin", "gradjanin", "građan", "gradjan",
    "otvoren", "pogled",
    "običn", "obicn", "običan", "obican", "prost", "dobr", "dobar", "pošten", "posten",
    "finog", "finom", "finim", "kulturn", "kulturan", "mlad", "radn", "seljačk", "seljack", "gradsk",
    "radoznal", "zlobn", "zloban", "pokvaren", "svakakv", "svakakav", "svog", "svom", "svim", "sveg",
    "prič", "pric", "govor", "ogovar", "misl", "kaže", "kaze", "kažu", "kazu", "reče", "rece", "rekla", "rekli", "reklo",
    "sudi", "sude", "zamer", "zamjer", "okuplj", "okup", "prolaz", "proš", "pros", "žuri", "zuri", "žure", "zure",
    "navik", "izać", "izac", "izaš", "izas", "izlaz", "meša", "miješ", "mijes",
    "sklon", "sklanj", "brin", "brig", "stid", "gomil", "masu", "mase", "masi", "masom", "puno", "punog", "punom", "gužv", "guzv",
    "mišljenj", "misljenj", "očim", "ocim", "očiju", "ociju", "okom", "sramot", "dođi", "uđi", "zaboga", "celom", "cijelo", "na"),
     'mape_grupa2': {'svet': 'svet', 'sveta': 'sveta', 'svetu': 'svetu', 'svetom': 'svetom', },
     'mape_grupa1': {'svet': 'svijet', 'sveta': 'svijeta', 'svetu': 'svijetu', 'svetom': 'svijetom', 'svetovi': 'svjetovi', 'svetova': 'svjetova', 'svetovima': 'svjetovima', 'svete': 'svijete'}},
    {'ekavski': {'selo', 'sela', 'selu', 'selom', 'selima'},
     'kljucevi1': ('stolic', 'fotelj', 'klup',  'sto', 'sof', 'park', 'sati', 'mirn', 'prozor', 'pod', 'kuć', 'ispred', 'ptica', 'dete', 'dijete'),
     'mape_grupa1': {'selo': 'sjelo', 'sela': 'sjela', 'selu': 'sjelu', 'selom': 'sjelom', 'selima': 'sjelima'},
     'mape_grupa2': {}},
    {'ekavski': {'dela', 'delu', 'delo', 'delima', 'delom','delovima'},
     'kljucevi1': ('kuć', 'poslovn', 'prostor', 'imovin', 'zemljišt', 'plac', 'soba', 'sprat', 'zgrad', 'dvorišt', 'ispit', 'prijemn', 'završn', 'dipl', 'posl', 'centr', 'donj', 'ošte','optužnic', 'iskaz', 'spis', 'tužb', 'presud', 'zahtjev', 'zahtev', 'obrazloženj', 'izrek', 'dokaz', 'roman'),
     'mape_grupa1': {'dela': 'dijela', 'delu': 'dijelu', 'delom': 'dijelom','delovima': 'djelovima'},
     'mape_grupa2': {'dela': 'djela', 'delu': 'djelu', 'delo': 'djelo', 'delima': 'djelima', 'delom': 'djelom'}},
    {'ekavski': {'veće', 'veća', 'veću', 'većim', 'većeg', 'većoj'},
     'kljucevi1': ('glomazn', 'gabarit', 'velik', 'poras', 'poveć', 'broj', 'dimenzij', 'tež', 'vis', 'šir', 'manj', 'dupl', 'obim', 'malo', 'pažnj','nesreć','cijen','cena','cene','ceni','cenu'),
     'mape_grupa1': {},
     'mape_grupa2': {'veće': 'vijeće', 'veća': 'vijeća', 'veću': 'vijeću', 'većim': 'vijećima', 'većeg': 'vijeća', 'većoj': 'vijeću'}},
    {'ekavski': {'primene', 'primena', 'primeni', 'primenu', 'primenom', 'primenama'},
     'kljucevi1': ('alat', 'oruđ', 'kupil', 'sprem', 'priprem', 'planir', 'kazn', 'mjer', 'mjere', 'sankcij','štet',  'iznos', 'vrijednost', 'vrednost', 'opasnost', 'odgovornost', 'količin'),
     'mape_grupa1': {'primene': 'primijene', 'primeni': 'primijeni'},
     'mape_grupa2': {'primene': 'primjene', 'primena': 'primjena', 'primeni': 'primjeni', 'primenu': 'primjenu', 'primenom': 'primjenom', 'primenama': 'primjenama'}},
    {'ekavski': {'reci', 'recima'},
     'kljucevi1': ("meni", "njemu", "njoj", "nama", "vama", "njima",
    "nekom", "nikom", "svima", "svakom",
    "koga", "kome", "kako", "zašto", "zasto", "kada", "gdje", "kolik",
    "istin", "laži", "lazi", "riječ", "rijec", "reči", "reci", "rečju", "recju", "imena", "imenu",
    "mišljenj", "misljenj", "stav", "razlog", "tajn", "šifr", "sifr", "broj", "cijen", "cjen", "cenu", "cene", "ceni",
    "zbogom", "zdrav", "hval", "izvol",
    "iskren", "otvoren", "pošten", "posten", "slobodn", "mirn", "tiho", "glasn",
    "odmah", "sada", "brzo", "ukratk", "tačn", "tacn", "precizn", "jasn",
    "hajd", "ajde", "samo", "molim", "joj"),
     'mape_grupa1': {'reci': 'reci'},
     'mape_grupa2': {'reci': 'rijeci', 'recima': 'riječima'}},
    {'ekavski': {'preko', 'preka', 'preke', 'preku', 'preki', 'prekog', 'prekom'},
     'kljucevi1': ('ljut', 'pogled', 'mrštit', 'osion', 'gled', 'izraz', 'oči', 'reč', 'riječ', 'narav', 'gnev', 'gnijev', 'prekor', 'hladn'),
     'mape_grupa1': {'preko': 'prijeko', 'preka': 'prijeka', 'preke': 'prijeke', 'preku': 'prijeku', 'preki': 'prijeki', 'prekog': 'prijekog', 'prekom': 'prijekom'},
     'mape_grupa2': {'preko': 'preko', 'prekog': 'prekog', 'prekom': 'prekom'}},
    {'ekavski': {'slede', 'sledi', 'slediti', 'sledile', 'sledila', 'sledilo', 'sledili'},
     'kljucevi1': ('krv', 'strah', 'užas', 'šok', 'hladnoć', 'mraz', 'ledu', 'pogled'),
     'mape_grupa1': {},
     'mape_grupa2': {'slede': 'slijede', 'sledi': 'slijedi', 'slediti': 'slijediti', 'sledile': 'slijedile', 'sledila': 'slijedila', 'sledilo': 'slijedilo', 'sledili': 'slijedili'}},
    {'ekavski': {'sledeća', 'sledeći', 'sledeće', 'sledeću', 'sledećih', 'sledećem', 'sledećeg', 'sledećima'},
     'kljucevi1': ('prim', 'uputstv', 'pravil', 'savjet', 'savet', 'korak', 'trag', 'put', 'vođ', 'mentor'),
     'mape_grupa1': {'sledeća': 'slijedeća', 'sledeći': 'slijedeći', 'sledeće': 'slijedeće', 'sledeću': 'slijedeću', 'sledećih': 'slijedećih', 'sledećem': 'slijedećem', 'sledećeg': 'slijedećeg', 'sledećima': 'slijedećima'},
     'mape_grupa2': {'sledeća': 'sljedeća', 'sledeći': 'sljedeći', 'sledeće': 'sljedeće', 'sledeću': 'sljedeću', 'sledećih': 'sljedećih', 'sledećem': 'sljedećem', 'sledećeg': 'sljedećeg', 'sledećima': 'sljedećima'}},
    {'ekavski': {'nema'},
     'kljucevi1': ('ust', 'sved', 'svjed', 'ostal', 'posta', 'stoj', 'gled', 'sluš', 'glu', 'slep', 'slijep', 'hlad', 'nepom'),
     'mape_grupa1': {'nema': 'nijema'},
     'mape_grupa2': {}},
    {'ekavski': {'izvesti'},
     'kljucevi1': ('doga', 'inform', 'medij', 'program', 'uživo', 'javnost', 'gledaoc', 'narod', 'izvešt'),
     'mape_grupa1': {'izvesti': 'izvijesti'},
     'mape_grupa2': {}},
    {'ekavski': {'nem'},
     'kljucevi1': ('ust', 'sved', 'svjed', 'ostal', 'posta', 'stoj', 'gled', 'sluš', 'glu', 'slep', 'slijep', 'hlad', 'nepom'),
     'mape_grupa1': {'nem': 'nijem'},
     'mape_grupa2': {'nem': 'njem'}},
    {'ekavski': {'letu', 'leti'},
     'kljucevi1': ('ptic', 'avio', 'neb', 'heli', 'balo', 'inse', 'pilo', 'eska'),
     'mape_grupa1': {},
     'mape_grupa2': {'letu': 'ljetu', 'leti': 'ljeti'}},
    {'ekavski': {'zahteva'},
     'kljucevi1': ('služb', 'zvanič', 'pism', 'opravd', 'neopravd', 'ponovlj', 'skromn', 'pretjer', 'nereal', 'podnij', 'predat', 'odobri', 'prihvat', 'odbi', 'odbac', 'uputi', 'povuć', 'razmotr', 'ispun', 'udovolj', 'posebn', 'lice', 'rešav', 'rješav', 'izuzeć', 'posebnog', 'podnošenj', 'zaštit', 'dostav', 'podnosioc', 'broj', 'zakon'),
     'mape_grupa1': {'zahteva': 'zahtjeva'},
     'mape_grupa2': {'zahteva': 'zahtijeva'}},
    {'ekavski': {'izmene', 'izmeni'},
     'kljucevi1': ('potpun', 'koren', 'korijen', 'delimič', 'djelimič', 'značaj', 'bitn', 'minim', 'neznat', 'smest', 'naknad', 'unapre', 'unaprije', 'vrem', 'vrijem', 'dopuni', 'stanj'),
     'mape_grupa1': {'izmene': 'izmijene', 'izmeni': 'izmijeni'},
     'mape_grupa2': {'izmene': 'izmjene', 'izmeni': 'izmjeni'}},
    {'ekavski': {'razmene', 'razmeni'},
     'kljucevi1': ('reč', 'riječ', 'mišlj', 'utisk', 'telefon', 'kontakt', 'adres', 'poklon', 'nežn', 'nježn', 'pogled', 'novac', 'iskustv', 'među', 'brzo', 'srdačno', 'otvoren'),
     'mape_grupa1': {'razmene': 'razmijene', 'razmeni': 'razmijeni'},
     'mape_grupa2': {'razmene': 'razmjene', 'razmeni': 'razmjeni'}},
    {'ekavski': {'procene', 'proceni'},
     'kljucevi1': ('praviln', 'objektiv', 'realn', 'pogrešn', 'brzo', 'odokativ', 'situac', 'rizik', 'štet', 'vredn', 'vrijedn', 'tužil'),
     'mape_grupa1': {'procene': 'procijene', 'proceni': 'procijeni'},
     'mape_grupa2': {'procene': 'procjene', 'proceni': 'procjeni'}},
    {'ekavski': {'povrede', 'povredi'},
     'kljucevi1': ('ljud', 'igrač', 'riječ', 'reč', 'često', 'lako', 'namern', 'namjern', 'slučajn', 'nekog', 'prijatelj', 'ponos', 'osjeć', 'oseć'),
     'mape_grupa1': {'povrede': 'povrijede', 'povredi': 'povrijedi'},
     'mape_grupa2': {}},
    {'ekavski': {'video'},
     'kljucevi1': ('nadzo', 'sistem', 'oprem', 'kamer', 'live', 'digit', 'mutan', 'dugi', 'kratki', 'pokrenu', 'pustit', 'premot', 'snimi', 'montir', 'skinut', 'snim', 'zapis', 'signal', 'produkc', 'bim', 'strim', 'objekt', 'zgrad', 'ulic', 'bank'),
     'mape_grupa1': {},
     'mape_grupa2': {'video': 'vidio'}},
    {'ekavski': {'vest'},
     'kljucevi1': ('orindž', 'orange', 'palm', 'bič', 'beach', 'virdžin', 'virgin', 'point', 'indi', 'bank', 'end', 'sajd', 'side', 'hem', 'junaj', 'unite', 'brom', 'kany', 'jerr', 'tarib'),
     'mape_grupa1': {},
     'mape_grupa2': {'vest': 'vijest'}},
    {'ekavski': {'besan'},
     'kljucevi1': ('noć', 'sati', 'dani', 'zora', 'oči', 'pogled', 'misli', 'umor', 'provesti', 'dočekati', 'jutro', 'muči', 'neispavan', 'budan', 'nesan', 'probdjeve'),
     'mape_grupa1': {'besan': 'bijesan'},
     'mape_grupa2': {'besan': 'bijesan'}},
    {'ekavski': {'srede', 'sredi'},
     'kljucevi1': ('prostor', 'namješ', 'stvar', 'nered', 'temelj', 'hitro', 'vremen', 'general', 'haos', 'papir', 'posprem', 'očisti', 'čist', 'rasprem', 'počist', 'složi', 'sortir', 'raspored', 'organiz'),
     'mape_grupa1': {},
     'mape_grupa2': {'srede': 'srijede', 'sredi': 'srijedi'}}
,
    {'ekavski': {'cveta'},
     'kljucevi1': ('bujno', 'raskošno', 'obilno', 'jedva', 'ponovo', 'neprestano', 'tiho', 'rano', 'kasno', 'ljeti', 'zimi', 'godišnje', 'posao', 'ljubav', 'trgovina', 'kriminal'),
     'mape_grupa1': {'cveta': 'cvjeta'},
     'mape_grupa2': {'cveta': 'cvijeta'}}
,
    {'ekavski': {'Vera','Veru','Veri','Verin','Verina','Verine','Verinu','Verini','Verino'},
     'kljucevi1': ('nada','ljuba','bog','stvorite','svevišnj','gospod','duša','duhovn','spasenj','blagosl','molitv','ispovije','crkva','svetiš', 'džamij','bogosluž','liturg','biblij','kuran','svešten','svećen','monah','vjernik','religij','vjeroispov','ateiz','hrišćans','kršćanstv','islam'),
     'mape_grupa1': {'Vera': 'Vjera','Veru': 'Vjeru','Veri': 'Vjeri'},
     'mape_grupa2': {'Vera': 'Vera','Veru': 'Vjeru','Veri': 'Vjeri','Verina': 'Verina','Verine': 'Verine','Verinu': 'Verinu','Verini': 'Verini','Verino': 'Verino','Verin': 'Verin'}}
,
    {'ekavski': {'Sneža','Snežo','Sneži','Snežu'},
     'kljucevi1': ('zima','decemba','janua','februa','vetar','vjetar','mećav','vejav','vijav','oluja','pahulj','mraz','stude','hladno','čarolij','grudv','sank','skij'),
     'mape_grupa1': {'Sneža': 'Snježa','Snežo': 'Snježo','Sneži': 'Snježi','Snežu': 'Snježu'},
     'mape_grupa2': {'Sneža': 'Sneža','Snežo': 'Snježo','Sneži': 'Snježi','Snežu': 'Snježu'}}
,
    {'ekavski': {'Senka','Senki','Senko','Senku'},
     'kljucevi1': ('svjetlos','svetlos','sunc','mjese','mesec','meseč','svijeć','sveć','lamp','vatr','drvo','krošnj','šuma','planin','oblak','oblac','zid','zemlj','ulic','mrak','mrač','tama','sumra','polutam','hlad','duga','kratk','tamn','gust','blijed','bled','nejasn','prijete','preteć','tiha','vjern','vern','nevidljiv','hladn','prijatn','pada','pruža','izduž','nestaj','pratit','vreba','skriva','baca','sumnj'),
     'mape_grupa1': {'Senka': 'Sjenka','Senki': 'Sjenki','Senko': 'Sjenko','Senku': 'Sjenku'},
     'mape_grupa2': {'Senka': 'Senka','Senki': 'Senki','Senko': 'Senko','Senku': 'Senku'}}
,
    {'ekavski': {'Lepa','Lepi','Lepo','Lepu'},
     'kljucevi1': ('žena','djevojk','devojk','duša','narav','riječ','misao','priča','bajk','pjesm','buduć','sudbin','umjetn','umetn','književ','slik','vijest','vest','poruk','prirod','zemlj','kuća','bašt','plaž','obal','riječ','reč','svota','odist','lep','lijep','molim'),
     'mape_grupa1': {'Lepa': 'Lijepa','Lepi': 'Lijepi','Lepo': 'Lijepo','Lepu': 'Lijepu'},
     'mape_grupa2': {'Lepa': 'Lepa','Lepi': 'Lepi','Lepo': 'Lepo','Lepu': 'Lepu'}}
,
    {'ekavski': {'Bela','Beli','Belo','Belu'},
     'kljucevi1': ('vino','meso','brašn','mlijek','jaje','peciv','čokolad','kafa','zlat','srebr','rublj','pranj','inje','snije','pahulj','svijetl','svetl'),
     'mape_grupa1': {'Bela': 'Bijela','Beli': 'Bijeli','Belo': 'Bijelo','Belu': 'Bijelu'},
     'mape_grupa2': {'Bela': 'Bela','Beli': 'Beli','Belo': 'Belo','Belu': 'Belu'}}
,
    {'ekavski': {'Cvetan'},
     'kljucevi1': ('vrt','park','voćnja','grm','žbun','brijeg','breg','proplan','pejza','krajoli','tepih','pokriva','ćilim','maj','april','vijena','venac','aranžma','buket','ukras','detalj','livad','bašt','poljan','haljin','staz','alej','oaza','polj','drvo','proljeć','dvorišt','šarenil'),
     'mape_grupa1': {'Cvetan': 'Cvjetan'},
     'mape_grupa2': {'Cvetan': 'Cvetan'}}
,
    {'ekavski': {'Cvetić','Cvetića','Cvetiću','Cvetići','Cvetiće'},
     'kljucevi1': ('miris','poljsk','šumsk','livad','uvel','suvi','trav','polj','proljeć','sunc','rosa','pčel','leptir','bubama','list','stablji','pupolj','latic','buket','vijena','saksij','granč','drvo','procvjet','procvet','cvjetat','cvetat','ubrat','zalit','nići','izrast','uvenut','opast','ukras','detalj'),
     'mape_grupa1': {'Cvetić': 'Cvjetić','Cvetića': 'Cvjetića','Cvetiću': 'Cvjetiću','Cvetići': 'Cvjetići','Cvetiće': 'Cvjetiće'},
     'mape_grupa2': {'Cvetić': 'Cvetić','Cvetića': 'Cvetića','Cvetiću': 'Cvetiću','Cvetići': 'Cvetići','Cvetiće': 'Cvetiće'}}
,
    {'ekavski': {'Mesi','Mese','Mesij'},
     'kljucevi1': (  "tijest", "test", "brašn", "kvas", "kvac", "vod", "mlijek", "mlek", "jaj",
    "ulj", "maslac", "put", "mast", "sol", "so", "šećer", "prašk", "praš",
    "hljeb", "hleb", "kruh", "pogač", "pit", "kifl", "burek", "kolač", "štrudl",
    "peciv", "đevrek", "perec", "lepinj", "uštip", "krofn", "somun", "projar",
    "česnic", "slavsk", "kor", "razvij", "oklagij", "narast", "nadoš", "nadođ",
    "nadolaz", "peč", "pek", "ispeč", "ispek", "premaz", "posip", "posp",
    "oblik", "jufk", "loptic", "odmor", "odmar", "zakuv", "zames", "zamijes",
    "premes", "premijes", "tepsij", "pleh", "rern", "pećnic", "dask", "vangl",
    "zdjel", "zdel", "činij", "posud", "ruk", "dlan", "prst", "mek", "glatk",
    "elastičn", "ljepljiv", "lepljiv", "tvrd", "vazdušast"),
     'mape_grupa1': {'Mesi': 'Mijesi','Mese': 'Mijese'},
     'mape_grupa2': {'Mesi': 'Mesi','Mesij': 'Mesij'}}
,
    {'ekavski': {'seli'},
     'kljucevi1': (  "stolic", "klup", "fotelj", "kauč", "trosjed", "trosed", "dvosjed", "dvosj",
    "dvosed", "krevet", "ležaj", "sećij", "tabur", "jastuk", "pod", "zemlj",
    "trav", "kamen", "stepenic", "rub", "ivic", "sto", "stol", "šank", "kafić",
    "kafan", "restoran", "auto", "automobil", "vozil", "kol", "autobus", "voz",
    "vlak", "avion", "tramvaj", "taks", "bicikl", "motor", "sjedišt", "sedišt",
    "mjest", "mest", "red", "učionic", "sal", "dvoran", "pozorišt", "bioskop",
    "čekaonic", "čekaon", "odmor", "predah", "poprič", "razgov", "ruč",
    "večer", "doručk", "kaf", "kav", "čaj", "pić", "ćoš", "ugl", "kraj", "pored"),
     'mape_grupa1': {'seli': 'sjeli'},
     'mape_grupa2': {'seli': 'seli'}}
,
    {'ekavski': {'Zvezdan','Zvezdana','Zvezdane','Zvezdanu','Zvezdani','Zvezdano'},
     'kljucevi1': (   "neb", "noć", "več", "svemir", "kosmos", "vasionsk", "galaksij", "mliječn",
    "mlečn", "put", "sazviježđ", "sazvežđ", "planet", "mjesec", "mesec", "sunc",
    "sjaj", "treper", "svjetl", "svetl", "tama", "tamn", "mrak", "horizont",
    "svod", "visin", "beskraj", "teleskop", "astronom", "astrolog", "horoskop",
    "znak", "sudbin", "trenut", "čas", "uspjeh", "uspeh", "slav", "karijer",
    "status", "holivud", "film", "ulog", "glum", "pjevač", "pevač", "scensk",
    "ratov", "staz", "flote", "flot", "prašin", "kiš", "roj", "padalic", "komet",
    "meteor", "sistem", "sustav", "katalog", "kart", "map"),
     'mape_grupa1': {'Zvezdan': 'Zvjezdan','Zvezdana': 'Zvjezdana','Zvezdani': 'Zvjezdani','Zvezdane': 'Zvjezdane','Zvezdanu': 'Zvjezdanu','Zvezdano': 'Zvjezdano'},
     'mape_grupa2': {'Zvezdan': 'Zvezdan','Zvezdana': 'Zvezdana','Zvezdani': 'Zvezdani','Zvezdane': 'Zvezdane','Zvezdanu': 'Zvezdanu','Zvezdano': 'Zvezdano'}}
]

# --- REGEX MAPE ZA ANVIL/SKULPT KOMPATIBILNOST ---


CIR_U_LAT_MAPA = {
    'Љ': 'Lj', 'Њ': 'Nj', 'Џ': 'Dž', 'љ': 'lj', 'њ': 'nj', 'џ': 'dž',
    'А': 'A', 'а': 'a', 'Б': 'B', 'б': 'b', 'В': 'V', 'в': 'v', 'Г': 'G', 'г': 'g',
    'Д': 'D', 'д': 'd', 'Ђ': 'Đ', 'ђ': 'đ', 'Е': 'E', 'е': 'e', 'Ж': 'Ž', 'ж': 'ž',
    'З': 'Z', 'з': 'z', 'И': 'I', 'и': 'i', 'Ј': 'J', 'ј': 'j', 'К': 'K', 'к': 'k',
    'Л': 'L', 'л': 'l', 'М': 'M', 'м': 'm', 'Н': 'N', 'н': 'n', 'О': 'O', 'о': 'o',
    'П': 'P', 'п': 'p', 'Р': 'R', 'р': 'r', 'С': 'S', 'с': 's', 'Т': 'T', 'т': 't',
    'Ћ': 'Ć', 'ћ': 'ć', 'У': 'U', 'у': 'u', 'Ф': 'F', 'ф': 'f', 'Х': 'H', 'х': 'h',
    'Ц': 'C', 'ц': 'c', 'Ч': 'Č', 'ч': 'č', 'Ш': 'Š', 'ш': 'š'
}

LAT_U_CIR_MAPA = {
    'lj': 'љ', 'nj': 'њ', 'dž': 'џ', 'Lj': 'Љ', 'Nj': 'Њ', 'Dž': 'Џ', 'LJ': 'Љ', 'NJ': 'Њ', 'DŽ': 'Џ',
    'С́': 'С́', 'с́': 'с́', 'Ś': 'С́', 'ś': 'с́',
    'A': 'А', 'a': 'а', 'B': 'Б', 'b': 'б', 'V': 'В', 'v': 'в', 'G': 'Г', 'g': 'г',
    'D': 'Д', 'd': 'д', 'Đ': 'Ђ', 'đ': 'ђ', 'E': 'Е', 'e': 'е', 'Ž': 'Ж', 'ž': 'ж',
    'Z': 'З', 'z': 'з', 'I': 'И', 'i': 'и', 'J': 'Ј', 'j': 'ј', 'K': 'К', 'k': 'к',
    'L': 'Л', 'l': 'л', 'M': 'М', 'm': 'м', 'N': 'Н', 'n': 'н', 'O': 'О', 'o': 'о',
    'P': 'П', 'p': 'п', 'R': 'Р', 'r': 'р', 'S': 'С', 's': 'с', 'T': 'Т', 't': 'т',
    'Ć': 'Ћ', 'ć': 'ћ', 'U': 'У', 'u': 'у', 'F': 'Ф', 'f': 'ф', 'H': 'Х', 'h': 'х',
    'C': 'Ц', 'c': 'ц', 'Č': 'Ч', 'č': 'ч', 'Š': 'Ш', 'š': 'ш'
}

CIR_U_LAT_REGEX = re.compile('|'.join(re.escape(k) for k in sorted(CIR_U_LAT_MAPA.keys(), key=len, reverse=True)))
LAT_U_CIR_REGEX = re.compile('|'.join(re.escape(k) for k in sorted(LAT_U_CIR_MAPA.keys(), key=len, reverse=True)))
CIR_DETEKCIJA = re.compile(r'[Ѐ-ӿ]')
E_DETEKCIJA = re.compile(r'[eEеЕ]')

FRAZE_OKIDACI = ('Savet', 'Bel', 'Deda', 'Snešk', 'Snesk', 'Mlečn', 'Mlecn', 'Već', 'Vec', 'Svetsk', 'Crven', 'Svet')
_FRAZE_OKIDACI_SVE = FRAZE_OKIDACI + tuple(
    LAT_U_CIR_REGEX.sub(lambda m: LAT_U_CIR_MAPA[m.group(0)], x) for x in FRAZE_OKIDACI
)
FRAZE_OKIDACI_REGEX = re.compile('|'.join(re.escape(x) for x in _FRAZE_OKIDACI_SVE))


def _ima_cir(s):
    return bool(CIR_DETEKCIJA.search(s))

def cirilica_u_latinicu(tekst):
    t = CIR_U_LAT_REGEX.sub(lambda m: CIR_U_LAT_MAPA[m.group(0)], tekst)
    if 'С́' in t or 'с́' in t:
        t = t.replace('С́', 'Ś').replace('с́', 'ś')
    return t



def latinica_u_cirilicu(tekst):
    return LAT_U_CIR_REGEX.sub(lambda m: LAT_U_CIR_MAPA[m.group(0)], tekst)


RIJECI_BEZ_E_PREFIKSI = tuple(
    _BEZ_E_OSNOVE + tuple(latinica_u_cirilicu(x) for x in _BEZ_E_OSNOVE)
)






# --- INDEKSIRANJE I PREKOMPAJLOVANJE ---
BRZI_KONTEKST = {}
for m in KONTEKST_MAPE:
    kljucevi_tup = tuple([k.lower() for k in m['kljucevi1']])
    g1 = {k.lower(): v.lower() for k, v in m['mape_grupa1'].items()}
    g2 = {k.lower(): v.lower() for k, v in m['mape_grupa2'].items()}
    for rjec in m['ekavski']:
        BRZI_KONTEKST[rjec.lower()] = (kljucevi_tup, g1, g2)




RIJECI_REGEX = re.compile(r'([a-zA-ZčćžšđČĆŽŠĐŚśЀ-ӿ]+)')



EO_IZUZECI = {"pepeo", "video", "stereo", "rodeo", "cameo", "kameo", "paleo", "neo", "geodeo", "seo", "sedeo"}

# Vlastita imena i prezimena
IMENA_IZUZECI_SET = frozenset({
    'vera', 'veri', 'veru', 'vere', 'vero', 'verom',
    'senka', 'senke', 'senki', 'senku', 'senko', 'senkom',
    'lepa', 'lepe', 'lepi', 'lepu', 'lepo', 'lepom',
    'sneža', 'sneže', 'sneži', 'snežu', 'snežo', 'snežom',
    'sneza', 'sneze', 'snezi', 'snezu', 'snezo', 'snezom',
    'snežan', 'snezan',
    'bela', 'bele', 'beli', 'belo', 'belu', 'belom',
})

IMENA_IZUZECI_PREFIKSI = (
    'slepč', 'slepc', 'sedić', 'sedic', 'seden', 'sedlar', 'unesk', 'cvetk',
    'penelop', 'meri', 'penezi', 'svetlan', 'cvetan', 'senk', 'nedeljk',
    'delimi', 'delivoj', 'mate', 'rome', 'sretk', 'jelisav',
    'verić', 'veroljub', 'zvezdan', 'savet', 'zvezdosl', 'mesi', 'vetrani', 'volter', 'zvezdara'
)

DOZVOLJENI_VELIKO_SET = frozenset({'nemci', 'nemcima', 'nemaca', 'belil', 'verova'})






# --- KEŠ MEMORIJA ZA BEZKONTEKSTNE RIJEČI ---
RIJEC_KES = {}
CAPS_KES = {}
_CAPS_KES_POTPIS = None
MAX_KES_VELICINA = 35000

_SVE_DIREKTNE_RIJECI = frozenset(EXACT.keys()) | frozenset(STEMS.keys()) | frozenset(BRZI_KONTEKST.keys())

for _w in (
    'je', 'se', 'ne', 'me', 'te', 'sve', 'ove', 'one', 'tebe', 'sebe', 'mene',
    'koje', 'kojem', 'kojeg', 'njemu', 'njene', 'njegove', 'njegov', 'njegova',
    'је', 'се', 'не', 'ме', 'те', 'све', 'ове', 'оне', 'тебе', 'себе', 'мене',
    'које', 'којем', 'којег', 'њему', 'њене', 'његове', 'његов', 'његова'
):
    RIJEC_KES[_w] = _w
    RIJEC_KES[_w.capitalize()] = _w.capitalize()



def _je_pocetak_recenice(tokeni, indeks):
    """Provjerava da li je riječ na indeksu na početku teksta ili nakon . ! ? \n"""
    for j in range(indeks - 1, -1, -1):
        tok = tokeni[j]
        if not tok:
            continue
        if j % 2 == 1:
            return False
        cisto = tok.strip()
        if not cisto:
            continue
        return '.' in cisto or '!' in cisto or '?' in cisto or '\n' in cisto
    return True

def _je_veliko_slovo_str(s):
    return s == s.upper() and s != s.lower()

def _sacuvaj_velika_slova(izv, zam):
    if not izv or not zam:
        return zam
    if _je_veliko_slovo_str(izv):
        return zam.upper()
    if izv == izv.lower():
        return zam.lower()
    if _je_veliko_slovo_str(izv[0]) and (len(izv) == 1 or izv[1:] == izv[1:].lower()):
        return zam[0].upper() + zam[1:].lower()
    last_upper = _je_veliko_slovo_str(izv[-1])
    len_izv = len(izv)
    return "".join(
        c.upper() if (_je_veliko_slovo_str(izv[i]) if i < len_izv else last_upper) else c.lower()
        for i, c in enumerate(zam)
    )




FRAZE_INDEKS_3 = None

def _get_fraze_indeks():
    global FRAZE_INDEKS_3
    if FRAZE_INDEKS_3 is None:
        indeks = {}
        for fraza, zamjena in sorted(STEM_FRAZE.items(), key=lambda x: len(x[0]), reverse=True):
            ek_words = fraza.lower().split()
            ij_words = zamjena.lower().split()
            kljuc3 = ek_words[0][:3]
            if kljuc3 not in indeks:
                indeks[kljuc3] = []
            indeks[kljuc3].append((ek_words, ij_words))
        FRAZE_INDEKS_3 = indeks
    return FRAZE_INDEKS_3

def _primijeni_fraze_nad_tokenima(tokeni):
    """Primjenjuje STEM_FRAZE (ijekavizirane i zaštićene) direktno nad tokenima."""
    indeks = _get_fraze_indeks()
    n = len(tokeni)
    zasticeni_indeksi = set()
    cir_det = CIR_DETEKCIJA.search

    i = 1
    while i < n:
        tok = tokeni[i]
        if len(tok) >= 3 and _je_veliko_slovo_str(tok[0]):
            je_cir0 = bool(cir_det(tok))
            w0_lat = (cirilica_u_latinicu(tok) if je_cir0 else tok).lower()
            kandidati = indeks.get(w0_lat[:3])

            if kandidati:
                for ek_words, ij_words in kandidati:
                    if not w0_lat.startswith(ek_words[0]):
                        continue
                    broj_rijeci = len(ek_words)
                    zadnji_indeks = i + (broj_rijeci - 1) * 2
                    if zadnji_indeks >= n:
                        continue

                    samo_razmaci = True
                    for s_idx in range(i + 1, zadnji_indeks, 2):
                        if tokeni[s_idx].strip():
                            samo_razmaci = False
                            break
                    if not samo_razmaci:
                        continue

                    poklapa_se = True
                    for k in range(1, broj_rijeci):
                        wk = tokeni[i + k * 2]
                        wk_lat = (cirilica_u_latinicu(wk) if cir_det(wk) else wk).lower()
                        if not wk_lat.startswith(ek_words[k]):
                            poklapa_se = False
                            break

                    if poklapa_se:
                        for k in range(broj_rijeci):
                            idx_r = i + k * 2
                            orig_r = tokeni[idx_r]
                            if ek_words[k] != ij_words[k]:
                                je_cir = bool(cir_det(orig_r))
                                orig_lat = cirilica_u_latinicu(orig_r) if je_cir else orig_r
                                nastavak = orig_lat[len(ek_words[k]):] if len(orig_lat) >= len(ek_words[k]) else ""
                                novi_lat = _sacuvaj_velika_slova(orig_lat, ij_words[k] + nastavak)
                                tokeni[idx_r] = latinica_u_cirilicu(novi_lat) if je_cir else novi_lat
                            zasticeni_indeksi.add(idx_r)
                        i = zadnji_indeks
                        break
        i += 2

    return zasticeni_indeksi






def _provjeri_ime_obicni_tekst(rijec_lat, r_low, tokeni, indeks):
    """Vraća (treba_preskociti, je_dvosmisleno_ime, preskoci_exact_i_stems)."""
    if not _je_veliko_slovo_str(rijec_lat[0]):
        return False, False, False

    je_dozvoljeno = (r_low in DOZVOLJENI_VELIKO_SET) or r_low.startswith("veruj")
    if je_dozvoljeno or not (r_low in IMENA_IZUZECI_SET or r_low.startswith(IMENA_IZUZECI_PREFIKSI)):


        return False, False, False

    # U sredini rečenice: veliko slovo je sigurno vlastito ime
    if not _je_pocetak_recenice(tokeni, indeks):
        return True, True, False

    # Na početku rečenice: ako je riječ u BRZI_KONTEKST, provjeri kontekst
    if r_low in BRZI_KONTEKST:
        return False, True, True

    return True, True, False





def _izvuci_kontekst_prozor(tokeni, indeks):
    prozor = []
    # Unazad do 4 riječi, ali stani na kraju prethodne rečenice
    brojac = 0
    for j in range(indeks - 1, -1, -1):
        tok = tokeni[j]
        if not tok:
            continue
        if j % 2 == 0:
            if "." in tok or "!" in tok or "?" in tok or "\n" in tok:
                break
        else:
            w_lat = cirilica_u_latinicu(tok) if CIR_DETEKCIJA.search(tok) else tok
            prozor.append(w_lat.lower())
            brojac += 1
            if brojac >= 4:
                break

    # Unaprijed do 4 riječi, ali stani na kraju trenutne rečenice
    brojac = 0
    for j in range(indeks + 1, len(tokeni)):
        tok = tokeni[j]
        if not tok:
            continue
        if j % 2 == 0:
            if "." in tok or "!" in tok or "?" in tok or "\n" in tok:
                break
        else:
            w_lat = cirilica_u_latinicu(tok) if CIR_DETEKCIJA.search(tok) else tok
            prozor.append(w_lat.lower())
            brojac += 1
            if brojac >= 4:
                break

    return prozor








_STEMS_TACNO_4 = frozenset(k for k in STEMS if len(k) == 4)
_STEMS_PO_4PREFIKSU = {}
for _k in sorted(STEMS.keys(), key=len, reverse=True):
    if len(_k) > 4:
        _STEMS_PO_4PREFIKSU.setdefault(_k[:4], []).append(_k)

def _nadji_korijen(tekst_low):
    n = len(tekst_low)
    if n < 4:
        return None, -1
    po_pref = _STEMS_PO_4PREFIKSU
    tacno_4 = _STEMS_TACNO_4
    for i in range(n - 3):
        p4 = tekst_low[i:i+4]
        kandidati = po_pref.get(p4)
        if kandidati:
            ostatak = tekst_low[i:]
            for k in kandidati:
                if ostatak.startswith(k):
                    return k, i
        if p4 in tacno_4:
            return p4, i
    return None, -1


def _formatiraj_rijec(izv, cilj, je_all_caps):
    return cilj.upper() if je_all_caps else _sacuvaj_velika_slova(izv, cilj)


def _prevedi_lat_rijec(rijec_lat, r_low, tokeni, indeks, je_all_caps, preskoci_exact_i_stems, nadjeni_korijen):
    """Vraća (prevedena_latinica, je_kontekstna)."""
    if not preskoci_exact_i_stems:
        if r_low in EXACT:
            return _formatiraj_rijec(rijec_lat, EXACT[r_low], je_all_caps), False
        if r_low in STEMS:
            return _formatiraj_rijec(rijec_lat, STEMS[r_low], je_all_caps), False
    if r_low in BRZI_KONTEKST:
        kljucevi1, grupa1, grupa2 = BRZI_KONTEKST[r_low]
        prozor = _izvuci_kontekst_prozor(tokeni, indeks)
        ima_kontekst_1 = False
        for w in prozor:
            for kljuc in kljucevi1:
                if w.startswith(kljuc):
                    ima_kontekst_1 = True
                    break
            if ima_kontekst_1:
                break


        baza = grupa1 if ima_kontekst_1 else grupa2
        return _formatiraj_rijec(rijec_lat, baza.get(r_low, r_low), je_all_caps), True
    if r_low.endswith("eo") and len(r_low) > 3 and r_low not in EO_IZUZECI:
        osnova = rijec_lat[:-2]
        korijen, idx = _nadji_korijen(osnova.lower())
        if korijen is not None:
            osnova = (
                osnova[:idx]
                + _formatiraj_rijec(osnova[idx:idx + len(korijen)], STEMS[korijen], je_all_caps)
                + osnova[idx + len(korijen):]
            )
        return osnova + _formatiraj_rijec(rijec_lat[-2:], "io", je_all_caps), False

    korijen, idx = nadjeni_korijen
    if korijen is None:
        return rijec_lat, False

    prefiks = rijec_lat[:idx]
    sufiks = rijec_lat[idx + len(korijen):]
    zamjena = STEMS[korijen]

    if korijen.endswith("e") and zamjena.endswith("e") and sufiks.lower().startswith("o"):
        baza = zamjena[:-3] if zamjena.endswith("ije") else (zamjena[:-2] if zamjena.endswith("je") else zamjena)
        sufiks = _formatiraj_rijec(sufiks[:1], "io", je_all_caps) + sufiks[1:]
        return prefiks + _formatiraj_rijec(rijec_lat[idx:idx + len(korijen)], baza, je_all_caps) + sufiks, False

    return prefiks + _formatiraj_rijec(rijec_lat[idx:idx + len(korijen)], zamjena, je_all_caps) + sufiks, False



def zamijeni_rijeci(tekst, poznata_imena=None):
    if not tekst:
        return tekst

    je_all_caps = poznata_imena is not None
    kes = CAPS_KES if je_all_caps else RIJEC_KES

    tokeni = RIJECI_REGEX.split(tekst)

    if FRAZE_OKIDACI_REGEX.search(tekst):
        zasticeni_fraze = _primijeni_fraze_nad_tokenima(tokeni)
    else:
        zasticeni_fraze = None

    cir_det = CIR_DETEKCIJA.search
    e_det = E_DETEKCIJA.search

    for i in range(1, len(tokeni), 2):
        if zasticeni_fraze and i in zasticeni_fraze:
            continue

        dio = tokeni[i]
        if not dio:
            continue

        if kes is not None and dio in kes:
            tokeni[i] = kes[dio]
            continue

        if not e_det(dio):
            if not dio.lower().startswith(RIJECI_BEZ_E_PREFIKSI):
                continue

        je_cirilica = bool(cir_det(dio))

        rijec_lat = cirilica_u_latinicu(dio) if je_cirilica else dio
        r_low = rijec_lat.lower()

        if not je_all_caps and rijec_lat == r_low and r_low in EXACT:
            zam = EXACT[r_low]
            izlaz = latinica_u_cirilicu(zam) if je_cirilica else zam
            if kes is not None and len(kes) < MAX_KES_VELICINA:
                kes[dio] = izlaz
            tokeni[i] = izlaz
            continue

        nadjeni_korijen = (None, -1)
        if r_low in _SVE_DIREKTNE_RIJECI:
            pass
        elif r_low.endswith("eo") and len(r_low) > 3:
            pass
        else:
            nadjeni_korijen = _nadji_korijen(r_low)
            if nadjeni_korijen[0] is None:
                if len(kes) < MAX_KES_VELICINA:
                    kes[dio] = dio
                continue



        je_dvosmisleno_ime = False
        preskoci_exact_i_stems = False

        if je_all_caps:
            if _je_ime_ili_prezime_u_caps(r_low, poznata_imena):
                continue
        elif rijec_lat[0] != rijec_lat[0].lower():

            preskoci, je_dvosmisleno_ime, preskoci_exact_i_stems = _provjeri_ime_obicni_tekst(
                rijec_lat, r_low, tokeni, i
            )
            if preskoci:
                continue

        tekst_ijekavski, je_kontekstna = _prevedi_lat_rijec(
            rijec_lat, r_low, tokeni, i, je_all_caps, preskoci_exact_i_stems, nadjeni_korijen
        )

        if tekst_ijekavski == rijec_lat:
            izlaz = dio
        else:
            izlaz = latinica_u_cirilicu(tekst_ijekavski) if je_cirilica else tekst_ijekavski

        if kes is not None and not je_kontekstna and not je_dvosmisleno_ime:
            if len(kes) < MAX_KES_VELICINA:
                kes[dio] = izlaz

        tokeni[i] = izlaz

    return "".join(tokeni)

# --- OBRADA TEKSTA PISANOG VELIKIM SLOVIMA (NASLOVI I ALL CAPS PASUSI) ---

PREZIMENA_SUFIKSI_REGEX = re.compile(
    r'^[a-zčćžšđ]{2,}(?:ović|ević|ić|ski|čki|ški|ov|ev|in)$'
)

NIJE_PREZIME_IZUZECI = {
     'dečak', 'devojčić',  'petlić', 
        'dečji',  'svetski',  'pesnički',  'mlečni',
     'dedov',  'sneg', 'led', 'vetar', 'cvet', 'svet', 'vek', 'lek'
}

ALL_CAPS_LINIJA_REGEX = re.compile(
    r'^(?=[^a-zčćžšđа-шђјљњћџ]*[A-ZČĆŽŠĐŚА-ШЂЈЉЊЋЏ]{2})[^a-zčćžšđа-шђјљњћџ]+$',
    re.MULTILINE
)

def _je_all_caps_blok(blok):
    return blok == blok.upper() and blok != blok.lower()


def _izvuci_imena_i_prezimena(pasusi):
    pronadjena = set()
    pregledano = 0
    for p in pasusi:
        if _je_veliko_slovo_str(p):
            continue
        pregledano += 1
        if pregledano > 50:
            break
        tokeni = RIJECI_REGEX.split(p)
        for i in range(1, len(tokeni), 2):
            dio = tokeni[i]
            if dio and _je_veliko_slovo_str(dio[0]) and (len(dio) == 1 or dio[1:] == dio[1:].lower()):
                if not _je_pocetak_recenice(tokeni, i):
                    rijec_lat = cirilica_u_latinicu(dio) if _ima_cir(dio) else dio
                    r_low = rijec_lat.lower()
                    if r_low not in DOZVOLJENI_VELIKO_SET:
                        pronadjena.add(r_low)
    return pronadjena





def _je_ime_ili_prezime_u_caps(r_low, poznata_imena):
    """Odlučuje da li je riječ u ALL CAPS tekstu vlastito ime ili prezime."""
    if r_low in poznata_imena:
        return True
    if r_low in DOZVOLJENI_VELIKO_SET or r_low.startswith("veruj"):

        return False
    if r_low in IMENA_IZUZECI_SET or r_low.startswith(IMENA_IZUZECI_PREFIKSI):

        return True
    if r_low not in NIJE_PREZIME_IZUZECI and PREZIMENA_SUFIKSI_REGEX.match(r_low):
        return True
    return False









def prevedi_cijeli_tekst(tekst):
    if not tekst:
        return tekst

    # Brzi prolaz: ako u cijelom dokumentu nema nijedne ALL CAPS linije, nema potrebe za splitlines()
    if not ALL_CAPS_LINIJA_REGEX.search(tekst):
        n = len(tekst)
        if n <= 50000:
            return zamijeni_rijeci(tekst)
        rez = []
        pos = 0
        while pos < n:
            kraj = tekst.find('\n', pos + 50000)
            if kraj == -1:
                rez.append(zamijeni_rijeci(tekst[pos:]))
                break
            rez.append(zamijeni_rijeci(tekst[pos:kraj + 1]))
            pos = kraj + 1
        return "".join(rez)

    linije = tekst.splitlines(True)
    poznata_imena = None
    rezultat = []
    obicni_bafer = []
    bafer_duzina = [0]

    def isprazni_bafer():
        
        if not obicni_bafer:
            return
        blok = "".join(obicni_bafer)
        del obicni_bafer[:]
        bafer_duzina[0] = 0
        rezultat.append(zamijeni_rijeci(blok))

    for linija in linije:
        if len(linija) < 3 or not linija.strip():
            obicni_bafer.append(linija)
            bafer_duzina[0] += len(linija)
            continue

        if _je_all_caps_blok(linija):
            isprazni_bafer()
            if poznata_imena is None:
                poznata_imena = _izvuci_imena_i_prezimena(linije)
            rezultat.append(zamijeni_rijeci(linija, poznata_imena=poznata_imena))
        else:
            obicni_bafer.append(linija)
            bafer_duzina[0] += len(linija)
            if bafer_duzina[0] >= 50000:
                isprazni_bafer()

    isprazni_bafer()
    return "".join(rezultat)

if IMA_OS:
    def a_datoteku(ulaz, izlaz):
        if not os.path.isfile(ulaz):
            print(f"Greška: '{ulaz}'...")
            sys.exit(1)
        with open(ulaz, encoding="utf-8") as f:
            t = f.read()
        with open(izlaz, "w", encoding="utf-8") as f:
            f.write(prevedi_cijeli_tekst(t))
        print(f"Završeno: '{ulaz}' -> '{izlaz}'")

    if __name__ == "__main__":
        if len(sys.argv) == 3:
            a_datoteku(sys.argv[1], sys.argv[2])
def probudi_server():
    # Ova funkcija namjerno ne radi ništa.
    # Samim tim što je klijent pozove, Anvil mora da podigne Python i učita cijeli ovaj modul u memoriju.
    pass
 
def ijekavizuj_tekst(tekst):
    import time
    t0 = time.time()
    try:
        rezultat = prevedi_cijeli_tekst(tekst)
        dt = round(time.time() - t0, 2)
        return rezultat + "\n" + str(dt) + "s"
    except Exception as e:
        return "[GRESKA: " + str(e) + "]\n" + tekst





           
