import streamlit as st

# --- Alapbeállítás ---
st.set_page_config(page_title="Szerelmi Viszony Dekóder", page_icon="💞")

# --- Kérdések ---
questions = [
    # 1. Fizikai közelség
    "Sokat vannak együtt egy térben?",
    "Gyakran ülnek egymás mellé?",
    "Gyakran keresik egymás társaságát?",
    "Akkor is együtt maradnak, ha mások elmennek?",
    "Gyakran sétálnak együtt?",
    # 2. Tekintet és figyelem
    "Gyakran néznek egymásra?",
    "Hosszabban tartják a szemkontaktust, mint másokkal?",
    "Néha csak egymásra néznek és nevetnek?",
    "Figyelik egymás mozdulatait?",
    "Látszik, hogy észreveszik egymás apró gesztusait?",
    # 3. Kommunikáció
    "Gyakran beszélgetnek kettesben?",
    "Van saját nyelvük vagy belső poénjuk?",
    "Írnak egymásnak külön üzeneteket?",
    "Gyakran válaszolnak egymásnak elsőként?",
    "Látszik, hogy értik egymást fél szavakból?",
    # 4. Közös nevetés
    "Gyakran nevetnek együtt?",
    "Olyan dolgokon nevetnek, amit más nem ért?",
    "Egymás viccein jobban nevetnek, mint másokén?",
    "Látszik, hogy örömöt okoznak egymásnak?",
    "Néha csak egymásra néznek és elnevetik magukat?",
    # 5. Vonzalom jelei
    "Gyakran érnek egymáshoz?",
    "Látszik, hogy keresik egymás közelségét?",
    "Zavarba jönnek egymás közelében?",
    "Gyakran mosolyognak egymásra ok nélkül?",
    "Látszik, hogy örülnek egymás jelenlétének?",
    # 6. Szinkronicitás
    "Egyszerre mozdulnak vagy reagálnak?",
    "Ugyanazt választják klubos feladatnál?",
    "Egyszerre érkeznek vagy távoznak?",
    "Látszik, hogy összehangoltak?",
    "Néha ugyanazt mondják egyszerre?",
    # 7. Érzelmi dinamika
    "Láttad már őket vitázni, de utána újra közel kerülni?",
    "Látszik, hogy törődnek egymással?",
    "Egyikük megvigasztalta a másikat?",
    "Látszik, hogy megbíznak egymásban?",
    "Egyikük kiállt a másikért?",
    # 8. Közös klubos aktivitás
    "Készítettek már közös badge-et?",
    "Rajzoltak már együtt?",
    "Írtak közösen kódot vagy legendát?",
    "Volt már közös klubos küldetésük?",
    "Látszik, hogy együtt alkotnak?",
    # 9. Misztikus jelek
    "Egyszerre néznek fel, mintha éreznék egymást?",
    "Látszik, hogy van köztük valami „több”?",
    "Mások is észreveszik a kapcsolatukat?",
    "Néha úgy viselkednek, mintha csak ők lennének a világon?",
    "Látszik, hogy van köztük egy titkos szál?",
    # 10. Kapcsolati mélység
    "Látszik, hogy fontosak egymásnak?",
    "Egyikük megváltozott a másik hatására?",
    "Látszik, hogy inspirálják egymást?",
    "Egyikük gyakran segít a másiknak?",
    "Látszik, hogy egymás nélkül nem teljesek?",
    # 11. Gondolkodási szinkron
    "Gyakran ugyanazt választják feladatnál?",
    "Látszik, hogy hasonlóan gondolkodnak?",
    "Egyszerre reagálnak egy kérdésre?",
    "Ugyanazt tartják viccesnek?",
    "Gyakran ugyanazt mondják egyszerre?",
    # 12. Közös kreativitás
    "Rajzoltak már együtt?",
    "Közösen alkottak valamit klubos témában?",
    "Egymás ötleteit továbbfejlesztik?",
    "Látszik, hogy inspirálják egymást?",
    "Közösen találtak ki új badge-et vagy lényt?",
    # 13. Viselkedési tükrözés
    "Ugyanúgy ülnek vagy mozognak?",
    "Egymás gesztusait utánozzák?",
    "Látszik, hogy összehangolt a testbeszédük?",
    "Egyszerre hajolnak előre vagy hátra?",
    "Ugyanúgy reagálnak egy klubos helyzetre?",
    # 14. Közös irány
    "Ugyanazt a klubos küldetést választják?",
    "Együtt terveznek jövőbeli dolgokat?",
    "Látszik, hogy közös céljuk van?",
    "Együtt döntenek fontos kérdésekben?",
    "Egymás véleményét figyelembe veszik?",
    # 15. Mindennapi apróságok
    "Együtt esznek vagy isznak?",
    "Egymásnak hoznak dolgokat?",
    "Együtt pakolnak vagy rendeznek?",
    "Segítenek egymásnak apró dolgokban?",
    "Látszik, hogy figyelnek egymás kényelmére?",
    # 16. Nyugalom és biztonság
    "Nyugodtabbnak tűnnek egymás közelében?",
    "Látszik, hogy biztonságban érzik magukat egymás mellett?",
    "Egyikük megnyugtatja a másikat?",
    "Egymás jelenléte csökkenti a feszültséget?",
    "Látszik, hogy egymás mellett lazábbak?",
    # 17. Érzelmi reakciók
    "Egyikük szomorú, a másik reagál rá?",
    "Látszik, hogy együtt örülnek valaminek?",
    "Egyikük sikere örömet okoz a másiknak?",
    "Egyikük fájdalma hatással van a másikra?",
    "Látszik, hogy érzelmileg összekapcsolódnak?",
    # 18. Külső visszajelzések
    "Mások is észreveszik a kapcsolatukat?",
    "Klubtagok utalnak rájuk mint párosra?",
    "Volt már, hogy valaki megkérdezte, együtt vannak-e?",
    "Látszik, hogy mások is érzik a köztük lévő szálat?",
    "Volt már, hogy valaki badge-et javasolt nekik?",
    # 19. Elköteleződés jelei
    "Egyikük kiállt a másik mellett egy vitában?",
    "Látszik, hogy számítanak egymásra?",
    "Egyikük lemondott valamiről a másikért?",
    "Látszik, hogy fontos döntéseknél egymásra gondolnak?",
    "Egyikük megvédte a másikat?"
]

# --- Állapotkezelés ---
if "step" not in st.session_state:
    st.session_state.step = "start"
    st.session_state.answers = []

# --- Kezdőképernyő ---
if st.session_state.step == "start":
    st.title("💞 Szerelmi Viszony Dekóder")
    name1 = st.text_input("Személy 1 neve")
    gender1 = st.selectbox("Személy 1 neme", ["lány", "fiú", "egyéb"])
    name2 = st.text_input("Személy 2 neve")
    gender2 =
