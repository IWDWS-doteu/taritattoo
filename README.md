# taritattoo7 – portfoliosivu

Koko sivusto on yksi tiedosto: `index.html`. Kaikki 57 kuvaa, tyylit ja toiminnot ovat sen sisällä, joten muita tiedostoja ei tarvita.

## Sisältö

- `index.html`: valmis sivusto (noin 7,6 Mt)
- `tools/add_photos.py`: skripti, jolla voi lisätä uusia kuvia galleriaan
- `README.md`: tämä ohje

## Sivun avaaminen omalla koneella

Kaksoisnapsauta `index.html`, niin sivu aukeaa selaimessa.

## Julkaiseminen netissä

Mikä tahansa staattisen sivun palvelu käy. Lataa palveluun vain `index.html`:

- **Netlify:** app.netlify.com → Add new site → Deploy manually → vedä kansio selaimeen.
- **GitHub Pages:** luo repositorio, lisää `index.html` ja ota Pages käyttöön asetuksista.
- **Hostinger tai muu webhotelli:** lataa `index.html` kansioon `public_html`.

Oman verkkotunnuksen (esim. taritattoo7.fi) voi liittää kaikkiin näihin palveluihin.

## Instagram-linkin vaihtaminen (tärkeää)

"contact here"- ja "contact"-linkit vievät osoitteeseen https://www.instagram.com/taritattoo7/. Avaa `index.html` tekstieditorissa (esim. VS Code tai TextEdit pelkkänä tekstinä), etsi rivi

```
const INSTAGRAM_URL="https://instagram.com/your-handle";
```

ja vaihda tilalle oikea osoite, esim. `https://instagram.com/taritattoo7`.

## Kuvien lisääminen

Tarvitset Pythonin ja Pillow-kirjaston (`pip install pillow`). Aja kansiossa `tools`:

```
python3 add_photos.py ../index.html Tattoos "rose, calf" kuva.jpg
python3 add_photos.py ../index.html Drawings "eagle" piirros.jpg
```

Kategoria on joko `Tattoos` tai `Drawings`. Kuva pienennetään automaattisesti (enintään 1100 px), ja se tulee gallerian loppuun ja etusivun vaihtuviin taustakuviin. HEIC-kuvat pitää ensin muuntaa JPG:ksi.

Kuvan poistaminen tai järjestyksen muuttaminen onnistuu myös pyytämällä Claudea tässä projektissa.

## Toiminnot lyhyesti

- **Etusivu:** koko näytön taustakuva, joka vaihtuu sumentuen noin 10 sekunnin välein. Rullaus alaspäin avaa gallerian.
- **Galleria:** liukuu alhaalta sumean taustan päälle. Vasemman yläkulman hampurilaisvalikosta valitaan All, Tattoos tai Drawings. Ylöspäin rullaus gallerian yläreunassa palaa etusivulle.
- **Kuvanäkymä:** kuvaa napauttamalla aukeaa Instagram-tyylinen syöte, jossa voi tykätä tuplanapautuksella.

## Reel-sivu

Aiempi video-sivu on osoitteessa `/reel/`.
