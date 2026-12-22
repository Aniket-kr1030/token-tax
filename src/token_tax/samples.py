"""Built-in parallel sample: Article 1 of the Universal Declaration of
Human Rights (UDHR), the same meaning in every language.

Source: the UDHR translations as collected by the Unicode UDHR project and
Omniglot's Article 1 pages (omniglot.com/udhr). Wording follows those
standard translations. Small orthographic variants exist between sources
for Kannada and Malayalam; the forms here match the widely circulated
Unicode UDHR texts. Punjabi (Gurmukhi), Gujarati, Urdu and Assamese
follow the Omniglot Article 1 sample texts; Gujarati spelling is
normalised where the source image drops a conjunct stroke, and the
Assamese text follows Omniglot as printed. Romanised Hindi is a plain transliteration of the
Hindi text made for this project, since there is no official UDHR
romanisation.
"""

SAMPLES = [
    {
        "code": "en",
        "language": "English",
        "script": "Latin",
        "text": (
            "All human beings are born free and equal in dignity and rights. "
            "They are endowed with reason and conscience and should act "
            "towards one another in a spirit of brotherhood."
        ),
    },
    {
        "code": "hi",
        "language": "Hindi",
        "script": "Devanagari",
        "text": (
            "सभी मनुष्यों को गौरव और अधिकारों के मामले में जन्मजात स्वतन्त्रता "
            "और समानता प्राप्त है। उन्हें बुद्धि और अन्तरात्मा की देन प्राप्त है "
            "और परस्पर उन्हें भाईचारे के भाव से बर्ताव करना चाहिए।"
        ),
    },
    {
        "code": "hi-Latn",
        "language": "Hindi (romanised)",
        "script": "Latin",
        "text": (
            "Sabhi manushyon ko gaurav aur adhikaron ke mamle mein janmajaat "
            "swatantrata aur samanta prapt hai. Unhein buddhi aur antaratma "
            "ki den prapt hai aur paraspar unhein bhaichare ke bhav se "
            "bartav karna chahiye."
        ),
    },
    {
        "code": "ta",
        "language": "Tamil",
        "script": "Tamil",
        "text": (
            "மனிதப் பிறிவியினர் சகலரும் சுதந்திரமாகவே பிறக்கின்றனர்; "
            "அவர்கள் மதிப்பிலும், உரிமைகளிலும் சமமானவர்கள், அவர்கள் "
            "நியாயத்தையும் மனச்சாட்சியையும் இயற்பண்பாகப் பெற்றவர்கள். "
            "அவர்கள் ஒருவருடனொருவர் சகோதர உணர்வுப் பாங்கில் "
            "நடந்துகொள்ளல் வேண்டும்."
        ),
    },
    {
        "code": "te",
        "language": "Telugu",
        "script": "Telugu",
        "text": (
            "ప్రతిపత్తిస్వత్వముల విషయమున మానవులెల్లరును జన్మతః "
            "స్వతంత్రులును సమానులును నగుదురు. వారు "
            "వివేదనాంతఃకరణ సంపన్నులగుటచే పరస్పరము భ్రాతృభావముతో "
            "వర్తింపవలయును."
        ),
    },
    {
        "code": "bn",
        "language": "Bengali",
        "script": "Bengali",
        "text": (
            "সমস্ত মানুষ স্বাধীনভাবে সমান মর্যাদা এবং অধিকার নিয়ে "
            "জন্মগ্রহণ করে। তাঁদের বিবেক এবং বুদ্ধি আছে; সুতরাং সকলেরই "
            "একে অপরের প্রতি ভ্রাতৃত্বসুলভ মনোভাব নিয়ে আচরণ করা উচিত।"
        ),
    },
    {
        "code": "or",
        "language": "Odia",
        "script": "Odia",
        "text": (
            "ସମସ୍ତ ମନୁଷ୍ୟ ଜନ୍ମକାଳରୁ ସ୍ୱାଧୀନ ଏବଂ ମର୍ଯ୍ୟାଦା ଓ ଅଧିକାରରେ "
            "ସମାନ । ସେମାନଙ୍କଠାରେ ବୁଦ୍ଧି ଆଉ ବିବେକ ନିହିତ ଅଛି ଏବଂ "
            "ସେମାନଙ୍କୁ ପରସ୍ପର ପ୍ରତି ଭ୍ରାତୃତ୍ୱ ମନୋଭାବରେ ବ୍ୟବହାର "
            "କରିବା ଉଚିତ୍ ।"
        ),
    },
    {
        "code": "kn",
        "language": "Kannada",
        "script": "Kannada",
        "text": (
            "ಎಲ್ಲಾ ಮಾನವರೂ ಸ್ವತಂತ್ರರಾಗಿಯೇ ಜನಿಸಿದ್ದಾರೆ. ಹಾಗೂ ಘನತೆ ಮತ್ತು "
            "ಹಕ್ಕುಗಳಲ್ಲಿ ಸಮಾನರಾಗಿದ್ದಾರೆ. ವಿವೇಕ ಮತ್ತು ಅಂತಃಕರಣಗಳನ್ನು "
            "ಪಡೆದವರಾದ್ದರಿಂದ ಅವರು ಪರಸ್ಪರ ಸಹೋದರ ಭಾವದಿಂದ ವರ್ತಿಸಬೇಕು."
        ),
    },
    {
        "code": "ml",
        "language": "Malayalam",
        "script": "Malayalam",
        "text": (
            "മനുഷ്യരെല്ലാവരും തുല്യാവകാശങ്ങളോടും അന്തസ്സോടും "
            "സ്വാതന്ത്ര്യത്തോടുംകൂടി ജനിച്ചിട്ടുള്ളവരാണ്‌. അന്യോന്യം "
            "ഭ്രാതൃഭാവത്തോടെ പെരുമാറുവാനാണ്‌ മനുഷ്യന് വിവേകബുദ്ധിയും "
            "മനസ്സാക്ഷിയും സിദ്ധമായിരിക്കുന്നത്‌."
        ),
    },
    {
        "code": "mr",
        "language": "Marathi",
        "script": "Devanagari",
        "text": (
            "सर्व मनुष्यजात जन्मतःच स्वतंत्र आहे व सर्वजणांना समान प्रतिष्ठा "
            "व समान अधिकार आहेत. त्यांना विचारशक्ती व सदसद्विवेकबुद्धी "
            "लाभलेली आहे व त्यांनी एकमेकांशी बंधुत्वाच्या भावनेने आचरण "
            "करावे."
        ),
    },
    {
        "code": "pa",
        "language": "Punjabi",
        "script": "Gurmukhi",
        "text": (
            "ਸਾਰਾ ਮਨੁੱਖੀ ਪਰਿਵਾਰ ਆਪਣੀ ਮਹਿਮਾ, ਸ਼ਾਨ ਅਤੇ ਹੱਕਾਂ ਦੇ ਪੱਖੋਂ ਜਨਮ ਤੋਂ ਹੀ "
            "ਆਜ਼ਾਦ ਹੈ ਅਤੇ ਸੁਤੇ ਸਿੱਧ ਸਾਰੇ ਲੋਕ ਬਰਾਬਰ ਹਨ । ਉਨ੍ਹਾਂ ਸਭਨਾ ਨੂੰ ਤਰਕ "
            "ਅਤੇ ਜ਼ਮੀਰ ਦੀ ਸੌਗਾਤ ਮਿਲੀ ਹੋਈ ਹੈ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਭਰਾਤਰੀਭਾਵ ਦੀ "
            "ਭਾਵਨਾ ਰਖਦਿਆਂ ਆਪਸ ਵਿਚ ਵਿਚਰਣਾ ਚਾਹੀਦਾ ਹੈ ।"
        ),
    },
    {
        "code": "gu",
        "language": "Gujarati",
        "script": "Gujarati",
        "text": (
            "પ્રતિષ્ઠા અને અધિકારોની દૃષ્ટિએ સર્વ માનવો જન્મથી સ્વતંત્ર અને "
            "સમાન હોય છે. તેમનામાં વિચારશક્તિ અને અંતઃકરણ હોય છે અને તેમણે "
            "પરસ્પર બંધુત્વની ભાવનાથી વર્તવું જોઇએ."
        ),
    },
    {
        "code": "ur",
        "language": "Urdu",
        "script": "Nastaliq",
        "text": (
            "تمام انسان آزاد اور حقوق و عزت کے اعتبار سے برابر پیدا ہوۓ ہیں۔ "
            "انہیں ضمیر اور عقل ودیعت ہوئی ہے۔ اسلیۓ انہیں ایک دوسرے کے ساتھ "
            "بھائی چارے کا سلوک کرنا چاہیۓ۔"
        ),
    },
    {
        "code": "as",
        "language": "Assamese",
        "script": "Assamese",
        "text": (
            "জন্মগতভাৱে সকলো মানুহ মৰ্য্যদা আৰু অধিকাৰত সমান আৰু স্বতন্ত্ৰ। "
            "তেওঁলোকৰ বিবেক আছে, বুদ্ধি আছে। তেওঁলোকে প্ৰত্যেকে প্ৰেত্যেকক "
            "ভ্ৰাতৃভাৱে ব্যৱহাৰ কৰা উচিত।"
        ),
    },
]

SAMPLE_SOURCE = (
    "Article 1 of the Universal Declaration of Human Rights, standard "
    "UDHR translations (Unicode UDHR project / Omniglot collection). "
    "Romanised Hindi is a plain transliteration made for this project."
)