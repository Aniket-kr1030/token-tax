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
# Article 2 of the UDHR, same parallel-text approach. Texts from the
# CommonGlot UDHR+ collection (github.com/CommonGlot/udhr, CC0), which
# republishes the Unicode UDHR collection checked against OHCHR PDFs.
# Odia is absent there beyond Article 1, and romanised Hindi has no
# official text, so both are missing here and labelled as such in output.
# The Malayalam Article 2 is marked unaligned in that collection: it is
# a shorter rendering, so treat its Article 2 ratio with care.
SAMPLES_ARTICLE2 = [
    {
        "code": "en",
        "language": "English",
        "script": "Latin",
        "text": 'Everyone is entitled to all the rights and freedoms set forth in this Declaration, without distinction of any kind, such as race, colour, sex, language, religion, political or other opinion, national or social origin, property, birth or other status. Furthermore, no distinction shall be made on the basis of the political, jurisdictional or international status of the country or territory to which a person belongs, whether it be independent, trust, non‐self‐governing or under any other limitation of sovereignty.',
    },
    {
        "code": "hi",
        "language": "Hindi",
        "script": "Devanagari",
        "text": 'सभी को इस घोषणा में सन्निहित सभी अधिकारों और आज़ादियों को प्राप्त करने का हक़ है और इस मामले में जाति, वर्ण, लिंग, भाषा, धर्म, राजनीति या अन्य विचार-प्रणाली, किसी देश या समाज विशेष में जन्म, सम्पत्ति या किसी प्रकार की अन्य मर्यादा आदि के कारण भेदभाव का विचार न किया जाएगा । इसके अतिरिक्त, चाहे कोई देश या प्रदेश स्वतन्त्र हो, संरक्षित हो, या स्त्रशासन रहित हो या परिमित प्रभुसत्ता वाला हो, उस देश या प्रदेश की राजनैतिक, क्षेत्रीय या अन्तर्राष्ट्रीय स्थिति के आधार पर वहां के निवासियों के प्रति कोई फ़रक़ न रखा जाएगा ।',
    },
    {
        "code": "ta",
        "language": "Tamil",
        "script": "Tamil",
        "text": 'இனம், நிறம், பால், மொழி, மதம், அரசியல் அல்லது வேறு கருத்துடைமை, தேசிய அல்லது சமூகத் தோற்றம், சொத்து, பிறப்பு அல்லது பிற அந்தஸ்து என்பன போன்ற எத்தகைய வேறுபாடுமின்றி, இப்பிரகடனத்தில் தரப்பட்டுள்ள எல்லா உரிமைகளுக்கும் சுதந்திரங்களுக்கும் எல்லோரும் உரித்துடையவராவர். மேலும், எவரும் அவரவருக்கு உரித்துள்ள நாட்டின் அல்லது ஆள்புலத்தின் அரசியல், நியாயாதிக்க அல்லது சர்வதேச அங்கிகார நிலைப்பாட்டின் அடிப்படையில் — அது தனியாட்சி நாடாக, நம்பிக்கைப் பொறுப்பு நாடாக, தன்னாட்சியற்ற நாடாக அல்லது இறைமை வேறேதேனும் வகையில் கட்டுப்படுத்தப்பட்ட நாடாக இருப்பினும் — வேறுபாடெதுவும் காட்டப்படுதலாகாது.',
    },
    {
        "code": "te",
        "language": "Telugu",
        "script": "Telugu",
        "text": 'జాతి, వర్ణము, లింగభేదము, భాష, మతము, రాజకీయాభిప్రాయభేదము, రాష్ట్రీయము లేక సామాజికమునగు జననము, ఆస్తి, కులీనత, ప్రతిష్ఠ,---ఇత్యాది యెట్టి విభేదము గాని పాటింపబడక,- ఈ ప్రకటనలో పొందుపఱుపబడియున్న స్వత్వస్వాతంత్ర్యముల కన్నిటికిని ప్రతి యొకరికి నధికారము కలదు. స్వతంత్రముగను, న్యాసముగను, ఆస్వాయత్తశాసకక్షేత్రముగను, లేక, అవధితాధిరాజ్యమునకు లోబడినదిగను నుండు నెట్టిదేశమునకు గాని, రాజ్యక్షేత్రమునకు గాని ఒక వ్యక్తి చెందియున్న కారణమునుబట్టి ఆ దేశముయొక్క లేక, ఆ క్షేత్రముయొక్క రాజకీయాధికారిక అంతర్ రాష్ట్రీయ ప్రతిష్ఠలకు సంబంధించిన యెట్టి విభేదముగాని పాటింపబడదు.',
    },
    {
        "code": "bn",
        "language": "Bengali",
        "script": "Bengali",
        "text": 'এ ঘোষণায় উল্লেখিত স্বাধীনতা এবং অধিকারসমূহে গোত্র, ধর্ম, বর্ণ, শিক্ষা, ভাষা, রাজনৈতিক বা অন্যবিধ মতামত, জাতীয় বা সামাজিক উত্\u200dপত্তি, জন্ম, সম্পত্তি বা অন্য কোন মর্যাদা নির্বিশেষে প্রত্যেকের\u200cই সমান অধিকার থাকবে। কোন দেশ বা ভূখণ্ডের রাজনৈতিক, সীমানাগত বা আন্তর্জাতিক মর্যাদার ভিত্তিতে তার কোন অধিবাসীর প্রতি কোনরূপ বৈষম্য করা হবেনা; সে দেশ বা ভূখণ্ড স্বাধীন\u200cই হোক, হোক অছিভূক্ত, অস্বায়ত্বশাসিত কিংবা সার্বভৌমত্বের অন্য কোন সীমাবদ্ধতায় বিরাজমান।',
    },
    {
        "code": "kn",
        "language": "Kannada",
        "script": "Kannada",
        "text": 'ಜಾತಿ, ವರ್ಣ, ಸ್ತ್ರೀಪುರುಷ ಭೇದ, ಭಾಷೆ, ಧರ್ಮ, ರಾಜಕೀಯಾಭಿಪ್ರಾಯ ಅಥವಾ ಅನ್ಯಾಭಿಪ್ರಾಯ, ರಾಷ್ಟ್ರೀಯ ಮೂಲ ಅಥವಾ ಸಾಮಾಜಿಕ ಮೂಲ, ಆಸ್ತಿ, ಹುಟ್ಟು ಅಥವಾ ಇತರ ಪದವಿಯಂಥವುಗಳ ಯಾವ ರೀತಿಯ ಭೇದಭಾವವಿಲ್ಲದೆ, ಈ ಪ್ರಕಟನೆಯಲ್ಲಿ ನಿರೂಪಿಸಿರುವ ಎಲ್ಲಾ ಹಕ್ಕುಗಳಿಗೂ ಸ್ವಾತಂತ್ರ್ಯಗಳಿಗೂ ಪ್ರತಿಯೊಬ್ಬನಿಗೂ ಹಕ್ಕುಂಟು. ಇದಲ್ಲದೆ ಒಬ್ಬ ವ್ಯಕ್ತಿಗೆ ಸಂಬಂಧಿಸಿದ ರಾಷ್ಟ್ರದ ಅಥವಾ ದೇಶದ ರಾಜಕೀಯ ಇಲ್ಲವೇ ನ್ಯಾಯಾಧಿಪತ್ಯದ ಅಥವಾ ಅಂತರರಾಷ್ಟ್ರೀಯ ಸ್ಥಿತಿಯ ಆಧಾರದ ಮೇಲೆ ಯಾವ ತಾರತಮ್ಯವನ್ನೂ ಮಾಡಲಾಗುವುದಿಲ್ಲ. ಈ ರಾಷ್ಟ್ರವು ಸ್ವತಂತ್ರವಾಗಿರಲಿ, ಅಧೀನವಾದುದಾಗಿರಲಿ, ಪರತಂತ್ರವಾಗಿರಲಿ, ಅಥವಾ ಪ್ರಭುತ್ವದ ಬೇರಾವ ಕಟ್ಟಿನಲ್ಲಾಗಿರಲಿ.',
    },
    {
        "code": "ml",
        "language": "Malayalam",
        "script": "Malayalam",
        "text": 'ജാതി, മതം, നിറം, ഭാഷ, സ്ത്രീപുരുഷഭേദം, രാഷ്ട്രീയാഭിപ്രായം സ്വത്ത്\u200c, കുലം എന്നിവയെ കണക്കാക്കാതെ ഈ പ്രഖ്യാപനത്തില്\u200d പറയുന്ന അവകാശങ്ങള്\u200dക്കും സ്വാതന്ത്ര്യത്തിനും സര്\u200dവ്വജനങ്ങളും അര്\u200dഹരാണ്\u200c. രാഷ്ട്രീയ സ്ഥിതിയെ അടിസ്ഥാനമാക്കി (സ്വതന്ത്രമോ, പരിമിത ഭരണാധികാരത്തോടു കൂടിയതോ ഏതായാലും വേണ്ടതില്ല) ഈ പ്രഖ്യാപനത്തിലെ അവകാശങ്ങളെ സംബന്ധിച്ചേടത്തോളം യാതൊരു വ്യത്യാസവും യാതൊരാളോടും കാണിക്കാന്\u200d പാടുള്ളതല്ല.',
    },
    {
        "code": "mr",
        "language": "Marathi",
        "script": "Devanagari",
        "text": 'या जाहीरनाम्यात नमूद केलेले सर्व अधिकार व सर्व प्रकारचे स्वातंत्र्य प्रत्येकास आहे व त्या बाबतीत वंश, वर्ण, स्त्रीपुरुषभेद, भाषा, धर्म, राजकीय किंवा इतर मतप्रणाली राष्ट्रीय किंवा सामाजिक मूलस्थान संपत्ति, जन्म किंवा इतर दर्जा यासारखा कोणताहि भेदभाव केला जाता कामा नये. आणखी असे की, एखादी व्यक्ती ज्या देशांची किंवा प्रदेशाची रहिवासी असेल त्या देशाच्या किंवा प्रदेशाच्या, मग तो देश किंवा प्रदेश स्वतंत्र असो, विश्वस्त व्यवस्थेखालील असो, स्वायत्त शासन नसलेला असो किंवा कोणत्याहि प्रकारच्या सार्वभौमत्वाखालील असो, राजकीय, क्षेत्राधिकारात्मक किंवा आंतरराष्ट्रीय दर्जाच्या कारणास्तव कोणताहि भेदभाव करता कामा नये.',
    },
    {
        "code": "pa",
        "language": "Punjabi",
        "script": "Gurmukhi",
        "text": 'ਹਰੇਕ ਵਿਅਕਤੀ ਨੂੰ ਭਾਵੇਂ ਉਸ ਦੀ ਕੋਈ ਨਸਲ, ਰੰਗ, ਲਿੰਗ, ਭਾਸ਼ਾ, ਧਰਮ, ਰਾਜਨੀਤਕ ਵਿਚਾਰਧਾਰਾ ਜਾਂ ਕੋਈ ਹੋਰ ਵਿਚਾਰਧਾਰਾ ਹੋਏ, ਭਾਵੇਂ ਉਸ ਦੀ ਕੋਈ ਵੀ ਜਾਇਦਾਦ ਹੋਵੇ ਅਤੇ ਭਾਵੇਂ ਉਸ ਦਾ ਕਿਤੇ ਵੀ ਜਨਮ ਹੋਇਆ ਹੋਵੇ ਤੇ ਉਸਦਾ ਕੋਈ ਵੀ ਰੁਤਬਾ ਹੋਵੇ, ਉਹ ਐਲਾਨਨਾਮੇ ਵਿਚ ਮਿਲੇ ਅਧਿਕਾਰਾਂ ਤੇ ਆਜ਼ਾਦੀਆਂ ਨੂੰ ਪ੍ਰਾਪਤ ਕਰਨ ਦਾ ਹੱਕ ਰਖਦਾ ਹੈ । ਇਸ ਤੋਂ ਵੀ ਅੱਗੇ ਇਸ ਗੱਲ ਦਾ ਕੋਈ ਭੇਦ ਭਾਵ ਨਹੀਂ ਰਖਿਆ ਜਾਏਗਾ ਕਿ ਉਹ ਵਿਅਕਤੀ ਕਿਹੜੇ ਮੁਲਕ ਦਾ ਹੈ ਅਤੇ ਉਸ ਮੁਲਕ ਦਾ ਅੰਤਰਰਾਸ਼ਟਰੀ ਰੁਤਬਾ ਕਿਹੋ ਜਿਹਾ ਹੈ । ਇਸ ਗੱਲ ਦਾ ਵੀ ਖਿਆਲ ਨਹੀਂ ਰਖਿਆ ਜਾਏਗਾ ਕਿ ਉਹ ਵਿਅਕਤੀ ਕਿਸੇ ਆਜ਼ਾਦ ਮੁਲਕ ਦਾ ਹੈ, ਜਾਂ ਉਹ ਮੁਲਕ ਕਿਸੇ ਟਰੱਸਟ ਅਧੀਨ ਹੈ ਜਾਂ ਉਸ ਦਾ ਆਪਣਾ ਸਵੈਸ਼ਾਸਨ ਨਹੀਂ ਅਤੇ ਜਾਂ ਉਹ ਕਿਸੇ ਅਜਿਹੇ ਇਲਾਕੇ ਵਿਚ ਰਹਿੰਦਾ ਹੈ ਜਿਸ ਦੀ ਪ੍ਰਭੂਸੱਤਾ ਸੀਮਤ ਹੈ ।',
    },
    {
        "code": "gu",
        "language": "Gujarati",
        "script": "Gujarati",
        "text": 'દરેક વ્યક્તિને જાતિ, રંગ, લિંગ, ભાષા, ધર્મે, રાજકીય અથવા બીજા અભિપ્રાય, રાષ્ટ્રીય અથવા સામાજિક ઉદ્ભવસ્થાન, મિલકત, જન્મ અથવા મોભા જેવા કોઇપણ જાતના ભેદભાવ વગર આ ધોષણામાં રજૂ કરવામાં આવેલા સધળા અધિકારો અને સ્વતંત્રતા ભોગવવાનો હક્ક છે. વધુમાં કોઇપણ વ્યક્તિ તે સ્વતંત્ર, ટ્રસ્ટ હેઠળના સ્વશાસન હેઠળ ન હોય તેવા અથવા સાર્વભામત્વની બીજી કોઇપણ મર્યાદા હેઠળ આવેલા દેશ અથવા પ્રદેશની હોય તો પણ રાજકીય, હફમવવિષયક અથવા આંતરરાષ્ટ્રીય મોભાના ધોરણે તેની સાથે કોઇપણ ભેદભાવ રાખવામાં આવશે નહિ.',
    },
    {
        "code": "ur",
        "language": "Urdu",
        "script": "Nastaliq",
        "text": 'ہر شخص ان تمام آزادیوں اور حقوق کا مستحق ہے جو اس اعلان میں بیان کئے گئے ہیں، اور اس حق پر نسل، رنگ، جنس، زبان، مذہب اور سیاسی تفریق کا یا کسی قسم کے عقیدے، قوم، معاشرے، دولت یا خاندانی حیثیت وغیرہ کا کوئی اثر نہ پڑے گا۔ اس کے علاوہ جس علاقے یا ملک سے جو شخص تعلق رکھتا ہے اس کی سیاسی کیفیت دائرہ اختیار یا بین الاقوامی حیثیت کی بنا پر اس سے کوئی امتیازی سلوک نہیں کیا جائے گا۔ چاہے وہ ملک یا علاقہ آزاد ہو یا تولیتی ہو یا غیر مختار ہو یا سیاسی اقتدار کے لحاظ سے کسی دوسری بندش کا پابند ہو۔',
    },
    {
        "code": "as",
        "language": "Assamese",
        "script": "Assamese",
        "text": '(১) জাতি, বৰ্ণ, লিঙ্গ, ভাষা, ধৰ্ম, ৰাজনৈতিক বা আন কোনো মত, ৰাষ্ট্ৰগত অথবা সমাজগত বৈষম্য সা-সম্পত্তি, জন্ম নাইবা আন সামাজিক স্থান,— এই বিলাকৰ কোনো পাৰ্থক্য নোহোৱাকৈ, প্ৰতি ব্যক্তিৰে, এই ঘোষণাত থকা অধিকাৰ স্বতন্ত্ৰতাৰ ওপৰত দাবী থাকিব। (২) অধিকন্তু, যি দেশ নাইবা ৰাজ্যত কোনো ব্যক্তিৰ জন্ম, সেই দেশ বা ৰাজ্যৰ ৰাজনৈতিক, আন্তঃৰাষ্ট্ৰিক নাইবা ক্ষেত্ৰাধিকাৰ সম্বন্ধীয় কোনো বৈষম্যৰ ওপৰত কোনো পাৰ্থক্য কৰা নহব, সেই দেশ স্বাধীনে হওক বা ন্যাসজাতীয় হওক বা অনাত্মশাসিত বা তাৰ সম্পূৰ্ণ প্ৰভুত্ব আন কোনো ভাবে সীমাবদ্ধই হওক।',
    },
]

ARTICLE2_SOURCE = (
    "Article 2 of the Universal Declaration of Human Rights, standard "
    "UDHR translations via the CommonGlot UDHR+ collection "
    "(github.com/CommonGlot/udhr), from the Unicode UDHR collection. "
    "Odia and romanised Hindi are not included: no parallel Article 2 "
    "text was available for them in that source. Malayalam is marked "
    "unaligned there and is a shorter rendering."
)

# Named sample sets for the benchmark command.
SAMPLE_SETS = {
    "article1": SAMPLES,
    "article2": SAMPLES_ARTICLE2,
}
