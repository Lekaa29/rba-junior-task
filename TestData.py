from TestCase import TestCase
from dataclasses import dataclass
from typing import List, Dict
from typing import List, Dict, Optional



class TestData:
    """Container for all test data organized by intent and category"""
    
    @staticmethod
    def get_all_test_cases() -> List[TestCase]:
        """Returns all test cases for all intents and categories"""
        test_cases = []
        
        # Add test cases for each intent
        test_cases.extend(TestData._get_radno_vrijeme_tests())
        test_cases.extend(TestData._get_ulaznice_tests())
        test_cases.extend(TestData._get_adresa_tests())
        test_cases.extend(TestData._get_danas_izlozbe_tests())
        test_cases.extend(TestData._get_kafic_tests())
        test_cases.extend(TestData._get_toaleti_tests())
        test_cases.extend(TestData._get_pristupacnost_tests())
        test_cases.extend(TestData._get_parking_tests())
        test_cases.extend(TestData._get_clanstvo_tests())
        test_cases.extend(TestData._get_kontakt_tests())
        
        return test_cases
    
    @staticmethod
    def get_test_cases_by_intent(intent: str) -> List[TestCase]:
        """Returns test cases for a specific intent"""
        all_cases = TestData.get_all_test_cases()
        return [case for case in all_cases if case.intent == intent]
    
    @staticmethod
    def get_test_cases_by_category(category: str) -> List[TestCase]:
        """Returns test cases for a specific category"""
        all_cases = TestData.get_all_test_cases()
        return [case for case in all_cases if case.category == category]
    
    # Intent-specific test data methods
    @staticmethod
    def _get_radno_vrijeme_tests() -> List[TestCase]:
        answer = "Otvoreni smo uto–ned 10:00–18:00. Ponedjeljkom zatvoreno."
        return [
            # TRIVIAL
            TestCase("radno_vrijeme", "trivial", "Kad radite?", answer, "Basic opening question"),
            TestCase("radno_vrijeme", "trivial", "Koje je radno vrijeme?", answer, "Direct working hours question"),
            TestCase("radno_vrijeme", "trivial", "Do kada ste otvoreni danas?", answer, "Closing time question"),

            # Synonymity Easy
            TestCase("radno_vrijeme", "synonymity_easy", "Koliko košta ulaznica?", answer, "Basic opening question"),
            TestCase("radno_vrijeme", "synonymity_easy", "Koje su radne sate?", answer, "Direct working hours question"),
            TestCase("radno_vrijeme", "synonymity_easy", "Kad zatvarate?", answer, "Closing time question"),
            TestCase("radno_vrijeme", "synonymity_easy", "Radno vrijeme?", answer, "Simple working hours"),
            TestCase("radno_vrijeme", "synonymity_easy", "Kad ste otvoreni?", answer, "When are you open"),
            TestCase("radno_vrijeme", "synonymity_easy", "Do koliko radite?", answer, "Until when do you work"),
            TestCase("radno_vrijeme", "synonymity_easy", "Sat otvaranja?", answer, "Opening hour"),

            # Synonymity Hard
            TestCase("radno_vrijeme", "synonymity_hard", "Mogu li doći ujutro?", answer, "Morning visit inquiry"),
            TestCase("radno_vrijeme", "synonymity_hard", "Jeste li dostupni popodne?", answer, "Afternoon availability"),
            TestCase("radno_vrijeme", "synonymity_hard", "Radite li vikendom?", answer, "Weekend working"),
            TestCase("radno_vrijeme", "synonymity_hard", "Može li se ući navečer?", answer, "Evening entry"),
            TestCase("radno_vrijeme", "synonymity_hard", "Kakav vam je raspored?", answer, "Schedule inquiry"),
            TestCase("radno_vrijeme", "synonymity_hard", "Jeste li otvoreni za praznike?", answer, "Holiday hours"),
            TestCase("radno_vrijeme", "synonymity_hard", "Koliko dugo ste na usluzi?", answer, "Service duration"),
            
            # Case Sensitivity
            TestCase("radno_vrijeme", "case_sensitivity", "kad RADITE?", answer, "All caps"),
            TestCase("radno_vrijeme", "case_sensitivity", "KOJE JE RaDNO Vrijeme?", answer, "All lowercase"),
            TestCase("radno_vrijeme", "case_sensitivity", "do KADA ste OtVOREni DAnas?", answer, "Mixed case"),
         
            # Letter Synonymity (typos)
            TestCase("radno_vrijeme", "letter_synonymity", "Radno vrime?", answer, "Typo in working hours"),
            TestCase("radno_vrijeme", "letter_synonymity", "Koje je radno vrime?", answer, "Missing letter"),
            TestCase("radno_vrijeme", "letter_synonymity", "Do kad radite", answer, "Different form"),
            TestCase("radno_vrijeme", "letter_synonymity", "Kad zatvarate?", answer, "Typo in closing"),
   
            # Excess Info
            TestCase("radno_vrijeme", "excess_info", "Možete li mi molim vas reći kad radite jer planiram doći rano?", answer, "Long question with context"),
            TestCase("radno_vrijeme", "excess_info", "Pozdrav, zanima me radno vrijeme vašeg muzeja jer dolazim iz drugog grada", answer, "Greeting with context"),
            TestCase("radno_vrijeme", "excess_info", "Htio bih posjetiti muzej sa obitelji, pa me zanima do kada ste otvoreni danas?", answer, "Family visit context"),
            TestCase("radno_vrijeme", "excess_info", "Imam malo vremena danas, pa bih htio znati do kada ste otvoreni?", answer, "Time constraint context"),
            
            # Deprived Info
            TestCase("radno_vrijeme", "deprived_info", "Koje radno vrijeme?", answer, "Just when"),
            TestCase("radno_vrijeme", "deprived_info", "Do kada ste danas?", answer, "Just hours"),
            TestCase("radno_vrijeme", "deprived_info", "kada ste otvoreni?", answer, "Just opens"),
        
            # Implication
            TestCase("radno_vrijeme", "implication", "Mogu li doći sada?", answer, "Can I come now"),
            TestCase("radno_vrijeme", "implication", "Ako danas dođem hoću li poljubiti vrata?", answer, "Are you there"),
        ]
    
    @staticmethod
    def _get_ulaznice_tests() -> List[TestCase]:
        answer = "Opća ulaznica iznosi 12 €, studenti/umirovljenici 8 €, djeca do 12 g. besplatno."
        return [
            # TRIVIAL
            TestCase("ulaznice", "trivial", "Koliko košta ulaznica?", answer, "Basic ticket price question"),
            TestCase("ulaznice", "trivial", "Cijena karata?", answer, "Ticket price question"),
            TestCase("ulaznice", "trivial", "Imate li popust za studente?", answer, "Student discount question"),

            # Synonymity Easy
            TestCase("ulaznice", "synonymity_easy", "Koliko stoji karta?", answer, "How much does ticket cost"),
            TestCase("ulaznice", "synonymity_easy", "Cijena ulaznica?", answer, "Ticket price"),
            TestCase("ulaznice", "synonymity_easy", "Koliko je ulaz?", answer, "How much is entry"),
            TestCase("ulaznice", "synonymity_easy", "Karte?", answer, "Just tickets"),
            TestCase("ulaznice", "synonymity_easy", "Ulaznice?", answer, "Just tickets"),
            TestCase("ulaznice", "synonymity_easy", "Što košta ulaz?", answer, "What does entry cost"),
            TestCase("ulaznice", "synonymity_easy", "Koliko plaćam?", answer, "How much do I pay"),

            # Synonymity Hard
            TestCase("ulaznice", "synonymity_hard", "Mogu li dobiti popust?", answer, "Can I get discount"),
            TestCase("ulaznice", "synonymity_hard", "Koliko za dijete od 8 godina?", answer, "Price for 8 year old"),
            TestCase("ulaznice", "synonymity_hard", "Ima li popusta za umirovljenike?", answer, "Discount for pensioners"),
            TestCase("ulaznice", "synonymity_hard", "Koliko platim ako sam student?", answer, "Student payment"),
            TestCase("ulaznice", "synonymity_hard", "Djeca plaćaju?", answer, "Do children pay"),
            TestCase("ulaznice", "synonymity_hard", "Ima li grupnih popusta?", answer, "Group discounts"),
            TestCase("ulaznice", "synonymity_hard", "Koliko za obitelj s djecom?", answer, "Family with children price"),
            
            # Case Sensitivity
            TestCase("ulaznice", "case_sensitivity", "KOLIKO košta ulaznica?", answer, "Mixed case"),
            TestCase("ulaznice", "case_sensitivity", "cijena KARATA?", answer, "Mixed case"),
            TestCase("ulaznice", "case_sensitivity", "IMATE li popust za studente?", answer, "Mixed case"),
        
            # Letter Synonymity (typos)
            TestCase("ulaznice", "letter_synonymity", "Koliko kosta ulaznica?", answer, "Missing diacritic"),
            TestCase("ulaznice", "letter_synonymity", "Cijena kart?", answer, "Missing letter"),
            TestCase("ulaznice", "letter_synonymity", "Imate li popst za studente?", answer, "Missing letter"),
            TestCase("ulaznice", "letter_synonymity", "Ulaznic?", answer, "Missing letter"),

            # Excess Info
            TestCase("ulaznice", "excess_info", "Planiram doći s obitelji od 4 osobe, koliko će nas koštati ulaznice?", answer, "Family of 4 context"),
            TestCase("ulaznice", "excess_info", "Student sam i imam ISIC karticu, mogu li dobiti popust na ulaznice?", answer, "Student ID context"),
            TestCase("ulaznice", "excess_info", "Imam dijete od 10 godina, trebam li kupiti ulaznicu i za njega?", answer, "Child age context"),
            TestCase("ulaznice", "excess_info", "Umirovljenik sam pa me zanima koliko košta ulaznica za mene?", answer, "Pensioner context"),
            
            # Deprived Info
            TestCase("ulaznice", "deprived_info", "Cijena?", answer, "Just price"),
            TestCase("ulaznice", "deprived_info", "Karte?", answer, "Just tickets"),
            TestCase("ulaznice", "deprived_info", "Koliko?", answer, "Just how much"),
        
            # Implication
            TestCase("ulaznice", "implication", "Student sam", answer, "I am student implication"),
            TestCase("ulaznice", "implication", "Imam malu djecu", answer, "Have small children implication"),
        ]
    
    @staticmethod
    def _get_adresa_tests() -> List[TestCase]:
        answer = "Gradski Muzej Rivertown, Riječka avenija 12, Zagreb."
        return [
        # TRIVIAL
        TestCase("adresa", "trivial", "Gdje se nalazite?", answer, "Basic location question"),
        TestCase("adresa", "trivial", "Koja je adresa muzeja?", answer, "Museum address question"),

        # Synonymity Easy
        TestCase("adresa", "synonymity_easy", "Vaša adresa?", answer, "Your address"),
        TestCase("adresa", "synonymity_easy", "Gdje je muzej?", answer, "Where is museum"),
        TestCase("adresa", "synonymity_easy", "Adresa?", answer, "Just address"),
        TestCase("adresa", "synonymity_easy", "Lokacija?", answer, "Location"),
        TestCase("adresa", "synonymity_easy", "Gdje ste?", answer, "Where are you"),
        TestCase("adresa", "synonymity_easy", "Na kojoj adresi ste?", answer, "On which address"),
        TestCase("adresa", "synonymity_easy", "Koja je lokacija?", answer, "What is location"),

        # Synonymity Hard
        TestCase("adresa", "synonymity_hard", "Kako doći do vas?", answer, "How to get to you"),
        TestCase("adresa", "synonymity_hard", "Gdje vas mogu pronaći?", answer, "Where can I find you"),
        TestCase("adresa", "synonymity_hard", "U kojem dijelu grada ste?", answer, "Which part of city"),
        TestCase("adresa", "synonymity_hard", "Na kojem se mjestu nalazite?", answer, "At which place are you"),
        TestCase("adresa", "synonymity_hard", "Koju adresu da upisem u GPS?", answer, "Which address for GPS"),
        TestCase("adresa", "synonymity_hard", "Kamo treba doći?", answer, "Where to come"),
        TestCase("adresa", "synonymity_hard", "Koji je vaš poštanski broj?", answer, "What is postal code"),
        
        # Case Sensitivity
        TestCase("adresa", "case_sensitivity", "GDJE se nalazite?", answer, "Mixed case"),
        TestCase("adresa", "case_sensitivity", "koja JE adresa MUZEJA?", answer, "Mixed case"),
        TestCase("adresa", "case_sensitivity", "gDjE SE NaLaZITE?", answer, "All caps"),
     
        # Letter Synonymity (typos)
        TestCase("adresa", "letter_synonymity", "Gde se nalazite?", answer, "Missing letter"),
        TestCase("adresa", "letter_synonymity", "Koja je adres muzeja?", answer, "Missing letter"),
        TestCase("adresa", "letter_synonymity", "Adres?", answer, "Missing letter"),
        TestCase("adresa", "letter_synonymity", "Lokacij?", answer, "Missing letter"),

        # Excess Info
        TestCase("adresa", "excess_info", "Planiram doći autobusom pa me zanima gdje se točno nalazite?", answer, "Bus travel context"),
        TestCase("adresa", "excess_info", "Dolazim iz drugog grada i trebam vašu adresu za GPS navigaciju?", answer, "GPS navigation context"),
        TestCase("adresa", "excess_info", "Imam susret s prijateljima kod muzeja, možete li mi reći točnu adresu?", answer, "Meeting context"),
        TestCase("adresa", "excess_info", "Prvi put dolazim u Zagreb pa me zanima gdje se muzej nalazi?", answer, "First time in Zagreb context"),
        
        # Deprived Info
        TestCase("adresa", "deprived_info", "Adresa?", answer, "Just address"),
        TestCase("adresa", "deprived_info", "Gdje?", answer, "Just where"),
        TestCase("adresa", "deprived_info", "Lokacija?", answer, "Just location"),
    
        # Implication
        TestCase("adresa", "implication", "Dolazim prvi put", answer, "First time coming implication"),
        TestCase("adresa", "implication", "Trebam upisati u GPS", answer, "GPS input implication"),
    ]
    
    # TODO: Implement remaining intent methods (_get_danas_izlozbe_tests, _get_kafic_tests, etc.)
    # Each should follow the same pattern with 7 test cases per category
    
    @staticmethod
    def _get_danas_izlozbe_tests() -> List[TestCase]:
        answer = "Današnji naglasci: 'Impresionisti Save' i 'Stari obrti Slavonije'."
        
        # TODO: Implement
        return [
        # TRIVIAL
        TestCase("danas_izlozbe", "trivial", "Što ima danas od izložbi?", answer, "Basic café question"),
        TestCase("danas_izlozbe", "trivial", "Što je danas na programu?", answer, "Where to drink coffee question"),

        # Synonymity Easy
        TestCase("danas_izlozbe", "synonymity_easy", "Koje su današnje izložbe?", answer, "Which are today's exhibitions"),
        TestCase("danas_izlozbe", "synonymity_easy", "Što mogu vidjeti danas?", answer, "What can I see today"),
        TestCase("danas_izlozbe", "synonymity_easy", "Danas izložbe?", answer, "Today exhibitions"),
        TestCase("danas_izlozbe", "synonymity_easy", "Program danas?", answer, "Program today"),
        TestCase("danas_izlozbe", "synonymity_easy", "Što je otvoreno danas?", answer, "What is open today"),
        TestCase("danas_izlozbe", "synonymity_easy", "Koje izložbe danas?", answer, "Which exhibitions today"),
        TestCase("danas_izlozbe", "synonymity_easy", "Današnje izložbe?", answer, "Today's exhibitions"),

        # Synonymity Hard
        TestCase("danas_izlozbe", "synonymity_hard", "Što preporučujete za danas?", answer, "What do you recommend for today"),
        TestCase("danas_izlozbe", "synonymity_hard", "Na što da se fokusiram danas?", answer, "What to focus on today"),
        TestCase("danas_izlozbe", "synonymity_hard", "Koji su današnji highlights?", answer, "Today's highlights"),
        TestCase("danas_izlozbe", "synonymity_hard", "Što je najbolje vidjeti danas?", answer, "What's best to see today"),
        TestCase("danas_izlozbe", "synonymity_hard", "Koje su aktualne izložbe?", answer, "Current exhibitions"),
        TestCase("danas_izlozbe", "synonymity_hard", "Što je novo danas?", answer, "What's new today"),
        TestCase("danas_izlozbe", "synonymity_hard", "Kakav je današnji sadržaj?", answer, "Today's content"),
        
        # Case Sensitivity
        TestCase("danas_izlozbe", "case_sensitivity", "što JE danas NA programu?", answer, "Mixed case"),
        TestCase("danas_izlozbe", "case_sensitivity", "Što IMA DANAS od izložbi?", answer, "All caps"),
     
        # Letter Synonymity (typos)
        TestCase("danas_izlozbe", "letter_synonymity", "Što ima danas od izlozbi?", answer, "Missing diacritic"),
        TestCase("danas_izlozbe", "letter_synonymity", "Sto je danas na programu?", answer, "Missing diacritic"),
        TestCase("danas_izlozbe", "letter_synonymity", "Danas izlozbe?", answer, "Missing diacritic"),
        TestCase("danas_izlozbe", "letter_synonymity", "Koje su danasnje izložbe?", answer, "Missing diacritic"),

        # Excess Info
        TestCase("danas_izlozbe", "excess_info", "Pozdrav, prvi put dolazim u vaš muzej pa me zanima što ima danas od izložbi?", answer, "First time visitor context"),
        TestCase("danas_izlozbe", "excess_info", "Imam ograničeno vrijeme danas, pa biste li mi mogli reći što je najbolje vidjeti?", answer, "Limited time context"),
        TestCase("danas_izlozbe", "excess_info", "Planiram provesti cijeli dan u muzeju, što je danas na programu?", answer, "Full day visit context"),
        TestCase("danas_izlozbe", "excess_info", "Doveo sam obitelj na izlet, što preporučujete za danas?", answer, "Family visit context"),
        
        # Deprived Info
        TestCase("danas_izlozbe", "deprived_info", "Danas?", answer, "Just today"),
        TestCase("danas_izlozbe", "deprived_info", "Izložbe?", answer, "Just exhibitions"),
        TestCase("danas_izlozbe", "deprived_info", "Program?", answer, "Just program"),
    
        # Implication
        TestCase("danas_izlozbe", "implication", "Prvi put dolazim", answer, "First time visit implication"),
        TestCase("danas_izlozbe", "implication", "Nemam puno vremena", answer, "Limited time implication"),
    ]
    
    @staticmethod
    def _get_kafic_tests() -> List[TestCase]:
        answer = "Kafić Riverbend u prizemlju nudi grickalice, kavu i čaj."

        return [
        # TRIVIAL
        TestCase("kafic", "trivial", "Imate li kafić?", answer, "Basic café question"),
        TestCase("kafic", "trivial", "Gdje mogu popiti kavu?", answer, "Where to drink coffee question"),

        # Synonymity Easy
        TestCase("kafic", "synonymity_easy", "Postoji li kafić?", answer, "Does café exist"),
        TestCase("kafic", "synonymity_easy", "Ima li kava?", answer, "Is there coffee"),
        TestCase("kafic", "synonymity_easy", "Gdje je kafić?", answer, "Where is café"),
        TestCase("kafic", "synonymity_easy", "Kafić?", answer, "Just café"),
        TestCase("kafic", "synonymity_easy", "Kava?", answer, "Just coffee"),
        TestCase("kafic", "synonymity_easy", "Mogu li popiti kavu?", answer, "Can I drink coffee"),
        TestCase("kafic", "synonymity_easy", "Imate li restoran?", answer, "Do you have restaurant"),

        # Synonymity Hard
        TestCase("kafic", "synonymity_hard", "Mogu li se negdje okrijepiti?", answer, "Can I refresh somewhere"),
        TestCase("kafic", "synonymity_hard", "Ima li mjesta za odmor?", answer, "Is there place to rest"),
        TestCase("kafic", "synonymity_hard", "Gdje mogu kupiti piće?", answer, "Where to buy drink"),
        TestCase("kafic", "synonymity_hard", "Trebam se osvježiti", answer, "Need to refresh"),
        TestCase("kafic", "synonymity_hard", "Ima li ugostiteljski objekt?", answer, "Is there catering facility"),
        TestCase("kafic", "synonymity_hard", "Možemo li nešto pojesti?", answer, "Can we eat something"),
        TestCase("kafic", "synonymity_hard", "Gdje mogu sjesti i odmoriti?", answer, "Where to sit and rest"),
        
        # Case Sensitivity
        TestCase("kafic", "case_sensitivity", "IMATE li kafić?", answer, "Mixed case"),
        TestCase("kafic", "case_sensitivity", "gdje MOGU popiti kavu?", answer, "Mixed case"),
        TestCase("kafic", "case_sensitivity", "KAFIĆ?", answer, "All caps"),
     
        # Letter Synonymity (typos)
        TestCase("kafic", "letter_synonymity", "Imate li kafic?", answer, "Missing diacritic"),
        TestCase("kafic", "letter_synonymity", "Gde mogu popiti kavu?", answer, "Missing letter"),
        TestCase("kafic", "letter_synonymity", "Kafic?", answer, "Missing diacritic"),
        TestCase("kafic", "letter_synonymity", "Mogu li popiti kav?", answer, "Missing letter"),

        # Excess Info
        TestCase("kafic", "excess_info", "Dugo smo u muzeju i umorno mi je dijete, imate li kafić gdje možemo sjesti?", answer, "Tired child context"),
        TestCase("kafic", "excess_info", "Planiramo duži posjet pa bih htio znati gdje mogu popiti kavu i odmoriti?", answer, "Long visit context"),
        TestCase("kafic", "excess_info", "Došli smo iz daleka i trebamo se okrijepiti, imate li kafić ili restoran?", answer, "Travel context"),
        TestCase("kafic", "excess_info", "Moja žena je trudna i često treba odmoriti, ima li kavana u muzeju?", answer, "Pregnant wife context"),
        
        # Deprived Info
        TestCase("kafic", "deprived_info", "Kafić?", answer, "Just café"),
        TestCase("kafic", "deprived_info", "Kava?", answer, "Just coffee"),
        TestCase("kafic", "deprived_info", "Piće?", answer, "Just drink"),
    
        # Implication
        TestCase("kafic", "implication", "Gladan sam", answer, "Hungry implication"),
        TestCase("kafic", "implication", "Umoran sam", answer, "Tired implication"),
    ]
    
    @staticmethod
    def _get_toaleti_tests() -> List[TestCase]:
        answer = "Toaleti su na svakom katu pokraj dizala."
        # TODO: Implement
        return [
        # TRIVIAL
        TestCase("toaleti", "trivial", "Gdje je WC?", answer, "Basic WC question"),
        TestCase("toaleti", "trivial", "Gdje su toaleti?", answer, "Toilet location question"),

        # Synonymity Easy
        TestCase("toaleti", "synonymity_easy", "Ima li WC?", answer, "Do you have WC"),
        TestCase("toaleti", "synonymity_easy", "Imate li toalete?", answer, "Do you have toilets"),
        TestCase("toaleti", "synonymity_easy", "Gdje je zahod?", answer, "Where is bathroom"),
        TestCase("toaleti", "synonymity_easy", "WC?", answer, "Just WC"),
        TestCase("toaleti", "synonymity_easy", "Toalet?", answer, "Just toilet"),
        TestCase("toaleti", "synonymity_easy", "Kupaonica?", answer, "Bathroom"),
        TestCase("toaleti", "synonymity_easy", "Gdje mogu ići u zahod?", answer, "Where to go to bathroom"),

        # Synonymity Hard
        TestCase("toaleti", "synonymity_hard", "Trebam na malu nuždu", answer, "Need to pee implication"),
        TestCase("toaleti", "synonymity_hard", "Možemo li se osvježiti?", answer, "Can we freshen up"),
        TestCase("toaleti", "synonymity_hard", "Ima li sanitarni čvor?", answer, "Sanitary facilities inquiry"),
        TestCase("toaleti", "synonymity_hard", "Gdje se mogu oprati?", answer, "Where to wash"),
        TestCase("toaleti", "synonymity_hard", "Hitno trebam WC", answer, "Urgently need WC"),
        TestCase("toaleti", "synonymity_hard", "Gdje su sanitarije?", answer, "Where are facilities"),
        TestCase("toaleti", "synonymity_hard", "Ima li nužnik?", answer, "Is there restroom"),
        
        # Case Sensitivity
        TestCase("toaleti", "case_sensitivity", "GDJE je WC?", answer, "Mixed case"),
        TestCase("toaleti", "case_sensitivity", "gdje SU toaleti?", answer, "Mixed case"),
     
        # Letter Synonymity (typos)
        TestCase("toaleti", "letter_synonymity", "Gde je WC?", answer, "Missing letter"),
        TestCase("toaleti", "letter_synonymity", "Gdje su toalet?", answer, "Missing letter"),
        TestCase("toaleti", "letter_synonymity", "Toaletti?", answer, "Extra letter"),
        TestCase("toaleti", "letter_synonymity", "Gdje je zahod?", answer, "Different term"),

        # Excess Info
        TestCase("toaleti", "excess_info", "Izvinjavam se, ali hitno trebam pronaći WC, gdje je?", answer, "Urgent need context"),
        TestCase("toaleti", "excess_info", "Moje dijete treba u zahod, možete li mi reći gdje su toaleti?", answer, "Child needs context"),
        TestCase("toaleti", "excess_info", "Planiramo duži posjet pa bih htio znati gdje su toaleti u muzeju?", answer, "Long visit context"),
        TestCase("toaleti", "excess_info", "Došli smo iz daleka i trebamo se osvježiti, imate li WC?", answer, "Travel context"),
        
        # Deprived Info
        TestCase("toaleti", "deprived_info", "WC?", answer, "Just WC"),
        TestCase("toaleti", "deprived_info", "Toalet?", answer, "Just toilet"),
        TestCase("toaleti", "deprived_info", "Zahod?", answer, "Just bathroom"),
    
        # Implication
        TestCase("toaleti", "implication", "Trebam se osvježiti", answer, "Need to freshen up implication"),
        TestCase("toaleti", "implication", "Dijete pita gdje može ići", answer, "Child asking implication"),
    ]
    
    @staticmethod
    def _get_pristupacnost_tests() -> List[TestCase]:
        answer = "Osiguran je pristup za invalidska kolica, dizala i besplatan ulaz za pratnju."
        # TODO: Implement
        return [
        # TRIVIAL
        TestCase("pristupacnost", "trivial", "Jeste li pristupačni za invalidska kolica?", answer, "Basic accessibility question"),
        TestCase("pristupacnost", "trivial", "Imate li dizalo?", answer, "Elevator question"),

        # Synonymity Easy
        TestCase("pristupacnost", "synonymity_easy", "Mogu li doći s invalidskim kolicima?", answer, "Can I come with wheelchair"),
        TestCase("pristupacnost", "synonymity_easy", "Imate li lift?", answer, "Do you have lift"),
        TestCase("pristupacnost", "synonymity_easy", "Pristupačnost?", answer, "Just accessibility"),
        TestCase("pristupacnost", "synonymity_easy", "Dizalo?", answer, "Just elevator"),
        TestCase("pristupacnost", "synonymity_easy", "Kolica?", answer, "Just wheelchair"),
        TestCase("pristupacnost", "synonymity_easy", "Postoji li pristup za invalidska kolica?", answer, "Is there wheelchair access"),
        TestCase("pristupacnost", "synonymity_easy", "Gdje je dizalo?", answer, "Where is elevator"),

        # Synonymity Hard
        TestCase("pristupacnost", "synonymity_hard", "Imam problema s kretanjem, mogu li posjetiti muzej?", answer, "Mobility issues inquiry"),
        TestCase("pristupacnost", "synonymity_hard", "Trebam pratnju, kakvi su uvjeti?", answer, "Companion conditions"),
        TestCase("pristupacnost", "synonymity_hard", "Koristim pomagala za kretanje", answer, "Using mobility aids"),
        TestCase("pristupacnost", "synonymity_hard", "Može li netko u kolicima obići muzej?", answer, "Wheelchair museum tour"),
        TestCase("pristupacnost", "synonymity_hard", "Kakva su prilagođenja za osobe s invaliditetom?", answer, "Disability accommodations"),
        TestCase("pristupacnost", "synonymity_hard", "Ima li stepenica na ulazu?", answer, "Stairs at entrance inquiry"),
        TestCase("pristupacnost", "synonymity_hard", "Prilagođen li je muzej hendikepiranim osobama?", answer, "Museum adapted for disabled"),
        
        # Case Sensitivity
        TestCase("pristupacnost", "case_sensitivity", "JESTE li pristupačni za invalidska kolica?", answer, "Mixed case"),
        TestCase("pristupacnost", "case_sensitivity", "imate LI DIZALO?", answer, "Mixed case"),
     
        # Letter Synonymity (typos)
        TestCase("pristupacnost", "letter_synonymity", "Jeste li pristupacni za invalidska kolica?", answer, "Missing diacritic"),
        TestCase("pristupacnost", "letter_synonymity", "Imate li dizal?", answer, "Missing letter"),
        TestCase("pristupacnost", "letter_synonymity", "Pristupacnost?", answer, "Missing diacritic"),
        TestCase("pristupacnost", "letter_synonymity", "Invalidska kolic?", answer, "Missing letter"),

        # Excess Info
        TestCase("pristupacnost", "excess_info", "Pozdrav, moja majka je u invalidskim kolicima pa me zanima jeste li pristupačni?", answer, "Family member context"),
        TestCase("pristupacnost", "excess_info", "Planiram dovesti skupinu osoba s invaliditetom, kakve mogućnosti imate?", answer, "Group visit context"),
        TestCase("pristupacnost", "excess_info", "Koristim štake za hodanje, mogu li normalno obići muzej ili ima problema?", answer, "Walking aids context"),
        TestCase("pristupacnost", "excess_info", "Moj prijatelj je u kolicima i htjeli bismo doći zajedno, imate li dizalo?", answer, "Friend in wheelchair context"),
        
        # Deprived Info
        TestCase("pristupacnost", "deprived_info", "Pristupačnost?", answer, "Just accessibility"),
        TestCase("pristupacnost", "deprived_info", "Kolica?", answer, "Just wheelchair"),
        TestCase("pristupacnost", "deprived_info", "Dizalo?", answer, "Just elevator"),
    
        # Implication
        TestCase("pristupacnost", "implication", "Imam problema s hodanjem", answer, "Walking difficulties implication"),
        TestCase("pristupacnost", "implication", "Trebam pratnju", answer, "Need companion implication"),
    ]
    
    @staticmethod
    def _get_parking_tests() -> List[TestCase]:
        # TODO: Implement
        answer = "Podzemna garaža je odmah do muzeja; prvi sat je besplatan."
        return [
        # TRIVIAL
        TestCase("parking", "trivial", "Ima li parking?", answer, "Basic parking question"),
        TestCase("parking", "trivial", "Gdje mogu parkirati?", answer, "Where to park question"),

        # Synonymity Easy
        TestCase("parking", "synonymity_easy", "Imate li parking?", answer, "Do you have parking"),
        TestCase("parking", "synonymity_easy", "Postoji li parking?", answer, "Does parking exist"),
        TestCase("parking", "synonymity_easy", "Gdje je parking?", answer, "Where is parking"),
        TestCase("parking", "synonymity_easy", "Parking?", answer, "Just parking"),
        TestCase("parking", "synonymity_easy", "Mogu li parkirati?", answer, "Can I park"),
        TestCase("parking", "synonymity_easy", "Gdje staviti auto?", answer, "Where to put car"),
        TestCase("parking", "synonymity_easy", "Parkiralište?", answer, "Parking lot"),

        # Synonymity Hard
        TestCase("parking", "synonymity_hard", "Dolazim autom, što s parkiranjem?", answer, "Coming by car inquiry"),
        TestCase("parking", "synonymity_hard", "Ima li mjesta za auto?", answer, "Space for car"),
        TestCase("parking", "synonymity_hard", "Koliko košta parkiranje?", answer, "Parking cost inquiry"),
        TestCase("parking", "synonymity_hard", "Mogu li ostaviti vozilo?", answer, "Can I leave vehicle"),
        TestCase("parking", "synonymity_hard", "Ima li garaža?", answer, "Is there garage"),
        TestCase("parking", "synonymity_hard", "Gdje je najbliže parkiralište?", answer, "Closest parking lot"),
        TestCase("parking", "synonymity_hard", "Treba li platiti parking?", answer, "Need to pay for parking"),
        
        # Case Sensitivity
        TestCase("parking", "case_sensitivity", "IMA li parking?", answer, "Mixed case"),
        TestCase("parking", "case_sensitivity", "gdje MOGU parkirati?", answer, "Mixed case"),
        TestCase("parking", "case_sensitivity", "PARKING?", answer, "All caps"),
     
        # Letter Synonymity (typos)
        TestCase("parking", "letter_synonymity", "Ima li parkin?", answer, "Missing letter"),
        TestCase("parking", "letter_synonymity", "Gdije mogu parkirati?", answer, "Typo in where"),
        TestCase("parking", "letter_synonymity", "Parkirng?", answer, "Letter swap"),
        TestCase("parking", "letter_synonymity", "Gdje mogu parkrat?", answer, "Typo in park"),

        # Excess Info
        TestCase("parking", "excess_info", "Pozdrav, dolazim autom iz drugog grada pa me zanima ima li parking kod muzeja?", answer, "Long question with context"),
        TestCase("parking", "excess_info", "Planiram posjet sa obitelji i trebamo doći autom, gdje mogu parkirati?", answer, "Family visit context"),
        TestCase("parking", "excess_info", "Imam problema s kretanjem pa mi treba parking blizu ulaza, ima li?", answer, "Mobility context"),
        TestCase("parking", "excess_info", "Dolazim na izložbu autom jer nosim opremu, gdje mogu parkirati?", answer, "Equipment transport context"),
        
        # Deprived Info
        TestCase("parking", "deprived_info", "Parking?", answer, "Just parking"),
        TestCase("parking", "deprived_info", "Auto?", answer, "Just car"),
        TestCase("parking", "deprived_info", "Parkiranje?", answer, "Just parking verb"),
    
        # Implication
        TestCase("parking", "implication", "Dolazim autom", answer, "Coming by car implication"),
        TestCase("parking", "implication", "Nosim veliku torbu", answer, "Heavy bag implication"),
    ]
    
    @staticmethod
    def _get_clanstvo_tests() -> List[TestCase]:
        # TODO: Implement
        answer = "Članarina od 45 € godišnje – besplatan ulaz i pozivnice za događaje."
        return [
        # TRIVIAL
        TestCase("clanstvo", "trivial", "Nudite li članstvo?", answer, "Basic membership question"),
        TestCase("clanstvo", "trivial", "Kako postati član?", answer, "How to become member question"),

        # Synonymity Easy
        TestCase("clanstvo", "synonymity_easy", "Imate li članstvo?", answer, "Do you have membership"),
        TestCase("clanstvo", "synonymity_easy", "Što je s članstvom?", answer, "What about membership"),
        TestCase("clanstvo", "synonymity_easy", "Kako se učlaniti?", answer, "How to join"),
        TestCase("clanstvo", "synonymity_easy", "Članarina?", answer, "Membership fee"),
        TestCase("clanstvo", "synonymity_easy", "Mogu li se učlaniti?", answer, "Can I become member"),
        TestCase("clanstvo", "synonymity_easy", "Kako biti član?", answer, "How to be member"),
        TestCase("clanstvo", "synonymity_easy", "Postoji li članstvo?", answer, "Does membership exist"),

        # Synonymity Hard
        TestCase("clanstvo", "synonymity_hard", "Imate li neke povlastice za redovne posjetitelje?", answer, "Benefits for regular visitors"),
        TestCase("clanstvo", "synonymity_hard", "Kako mogu dobiti popust na ulaznice?", answer, "How to get ticket discount"),
        TestCase("clanstvo", "synonymity_hard", "Postoji li neki program lojalnosti?", answer, "Loyalty program inquiry"),
        TestCase("clanstvo", "synonymity_hard", "Mogu li dobiti besplatan ulaz?", answer, "Free entry possibility"),
        TestCase("clanstvo", "synonymity_hard", "Imate li karticu člana?", answer, "Member card inquiry"),
        TestCase("clanstvo", "synonymity_hard", "Koje su prednosti redovitih posjeta?", answer, "Benefits of regular visits"),
        TestCase("clanstvo", "synonymity_hard", "Postoji li godišnja pretplata?", answer, "Annual subscription inquiry"),
        
        # Case Sensitivity
        TestCase("clanstvo", "case_sensitivity", "NUDITE li članstvo?", answer, "Mixed case"),
        TestCase("clanstvo", "case_sensitivity", "kako POSTATI član?", answer, "Mixed case"),
        TestCase("clanstvo", "case_sensitivity", "ČLANSTVO?", answer, "All caps"),
     
        # Letter Synonymity (typos)
        TestCase("clanstvo", "letter_synonymity", "Nudite li clanstvo?", answer, "Missing diacritic"),
        TestCase("clanstvo", "letter_synonymity", "Kako postati clan?", answer, "Missing diacritic"),
        TestCase("clanstvo", "letter_synonymity", "Clanstvo?", answer, "Missing diacritic"),
        TestCase("clanstvo", "letter_synonymity", "Kako se uclaniti?", answer, "Missing diacritic"),

        # Excess Info
        TestCase("clanstvo", "excess_info", "Pozdrav, zanima me nudite li možda neko članstvo jer često dolazim u muzej?", answer, "Long question with context"),
        TestCase("clanstvo", "excess_info", "Volim vaš muzej i često ga posjećujem, pa me zanima kako postati član?", answer, "Regular visitor context"),
        TestCase("clanstvo", "excess_info", "Planiram redovito dolaziti sa obitelji, pa bih htio znati imate li članstvo?", answer, "Family visit context"),
        TestCase("clanstvo", "excess_info", "Živim u blizini i često prolazim, pa me zanima mogu li se nekako učlaniti?", answer, "Local visitor context"),
        
        # Deprived Info
        TestCase("clanstvo", "deprived_info", "Članstvo?", answer, "Just membership"),
        TestCase("clanstvo", "deprived_info", "Član?", answer, "Just member"),
        TestCase("clanstvo", "deprived_info", "Učlaniti?", answer, "Just join"),
    
        # Implication
        TestCase("clanstvo", "implication", "Često dolazim u muzej", answer, "Regular visitor implication"),
        TestCase("clanstvo", "implication", "Trebam li plaćati svaki put kad dođem?", answer, "Payment frequency implication"),
    ]
    
    @staticmethod
    def _get_kontakt_tests() -> List[TestCase]:
        # TODO: Implement
        answer = "Kontakt: +385 1 555 123, hello@rivertownmuseum.hr."
    
        return [
        # TRIVIAL
        TestCase("kontakt", "trivial", "Kako vas mogu kontaktirati?", answer, "Basic contact question"),
        TestCase("kontakt", "trivial", "Broj telefona?", answer, "Direct phone number question"),

        # Synonymity Easy
        TestCase("kontakt", "synonymity_easy", "Kontaktni podaci?", answer, "Contact details"),
        TestCase("kontakt", "synonymity_easy", "Kako da vas pozovem?", answer, "How to call you"),
        TestCase("kontakt", "synonymity_easy", "Telefon?", answer, "Phone"),
        TestCase("kontakt", "synonymity_easy", "Kako da vam se javim?", answer, "How to reach you"),
        TestCase("kontakt", "synonymity_easy", "Kontakt informacije?", answer, "Contact information"),

        # Synonymity Hard
        TestCase("kontakt", "synonymity_hard", "Mogu li vas nazvati?", answer, "Can I call you"),
        TestCase("kontakt", "synonymity_hard", "Kako da se dogovorimo?", answer, "How to arrange"),
        TestCase("kontakt", "synonymity_hard", "Imate li društvene mreže?", answer, "Social media inquiry"),
        TestCase("kontakt", "synonymity_hard", "Kako da rezerviram?", answer, "How to make reservation"),
        TestCase("kontakt", "synonymity_hard", "Možemo li se čuti?", answer, "Can we talk"),
        TestCase("kontakt", "synonymity_hard", "Kako da stupim u kontakt?", answer, "How to get in contact"),
        TestCase("kontakt", "synonymity_hard", "Gdje vas mogu pronaći?", answer, "Where to find you"),
        
        # Case Sensitivity
        TestCase("kontakt", "case_sensitivity", "BROJ TELEFONA?", answer, "All caps"),
        TestCase("kontakt", "case_sensitivity", "kako vas mogu KONTAKTIRATI?", answer, "Mixed case"),
     
        # Letter Synonymity (typos)
        TestCase("kontakt", "letter_synonymity", "Kontakt podaci?", answer, "Missing letter"),
        TestCase("kontakt", "letter_synonymity", "Broj telefon?", answer, "Missing letter"),
        TestCase("kontakt", "letter_synonymity", "Telefon broj?", answer, "Word order change"),
        TestCase("kontakt", "letter_synonymity", "Kako da vam se javim?", answer, "Different form"),

        # Excess Info
        TestCase("kontakt", "excess_info", "Pozdrav, trebao bih vaše kontaktne podatke jer bih htio dogovoriti grupni posjet?", answer, "Long question with context"),
        TestCase("kontakt", "excess_info", "Molim vas, možete li mi dati broj telefona jer imam neka pitanja o izložbi?", answer, "Phone request with context"),
        TestCase("kontakt", "excess_info", "Imam problema sa online rezervacijom, pa bih vas htio nazvati - imate li telefon?", answer, "Technical issue context"),
        TestCase("kontakt", "excess_info", "Htio bih se raspitati o radu muzeja, kako vas mogu kontaktirati?", answer, "General inquiry context"),
        
        # Deprived Info
        TestCase("kontakt", "deprived_info", "Kontakt?", answer, "Just contact"),
        TestCase("kontakt", "deprived_info", "Telefon?", answer, "Just phone"),
        TestCase("kontakt", "deprived_info", "Broj?", answer, "Just number"),
    
        # Implication
        TestCase("kontakt", "implication", "Trebam rezervirati za grupu", answer, "Need to reserve for group"),
        TestCase("kontakt", "implication", "Imam pitanje o izložbi", answer, "Have exhibition question"),
        TestCase("kontakt", "implication", "Želim ostaviti povratnu informaciju", answer, "Want to leave feedback"),
    ]