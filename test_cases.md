# Testovací případy – Task Manager

## Hlavní menu

### TC01 – Volba 1 v hlavním menu

**Popis**  
Ověřit, že volba `1` v hlavním menu otevře zadávání nového úkolu.

**Vstupní podmínky**  
Program je spuštěný a zobrazuje hlavní menu.

**Kroky testu**

1. Ověř, že hlavní menu zobrazuje možnost `1. Přidat nový úkol`.
2. Na výzvu `Vyberte možnost (1-4):` zadej `1` a stiskni Enter.

**Očekávaný výsledek**  
Program zobrazí výzvu `Zadejte název úkolu:` a čeká na zadání názvu.

**Skutečný výsledek**  
Po zadání volby `1` program zobrazil výzvu `Zadejte název úkolu:`
a čekal na zadání názvu.

**Stav**  
Pass

**Poznámky**  
Tento pozitivní test ověřuje, že volba `1` je správně propojená
s funkcí `pridat_ukol()`.


### TC02 – Volba 2 v hlavním menu

**Popis**  
Ověřit, že volba `2` zobrazí uložené úkoly.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu. V seznamu je jeden úkol
s názvem `Uklidit chodbu` a popisem `vysát, utřít prach, poklidit věci`.

**Kroky testu**

1. Ověř, že hlavní menu zobrazuje možnost `2. Zobrazit všechny úkoly`.
2. Na výzvu `Vyberte možnost (1-4):` zadej `2` a stiskni Enter.

**Očekávaný výsledek**  
Program zobrazí seznam s uloženým úkolem pod číslem `1`, včetně jeho názvu a popisu. 
Poté znovu zobrazí hlavní menu a čeká na další volbu.

**Skutečný výsledek**  
Program pod nadpisem `Seznam úkolů:` vypsal
`1. Uklidit chodbu - vysát, utřít prach, poklidit věci`.
Poté znovu zobrazil hlavní menu a čekal na další volbu.

**Stav**  
Pass

**Poznámky**  
Tento pozitivní test ověřuje, že volba `2` je správně propojená
s funkcí `zobrazit_ukoly()`.


### TC03 – Volba 3 v hlavním menu

**Popis**  
Ověřit, že volba `3` otevře výběr úkolu k odstranění.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu. V seznamu je jeden úkol
s názvem `Uklidit chodbu` a popisem `vysát, utřít prach, poklidit věci`.

**Kroky testu**

1. Ověř, že hlavní menu zobrazuje možnost `3. Odstranit úkol`.
2. Na výzvu `Vyberte možnost (1-4):` zadej `3` a stiskni Enter.
3. Zkontroluj výpis a ponech program čekat na zadání čísla úkolu.

**Očekávaný výsledek**  
Program zobrazí uložený úkol pod číslem `1` a výzvu
`Zadejte číslo úkolu, který chcete odstranit:`. Poté čeká na zadání čísla.

**Skutečný výsledek**  
Program vypsal `1. Uklidit chodbu - vysát, utřít prach, poklidit věci`
a zobrazil výzvu `Zadejte číslo úkolu, který chcete odstranit:`.

**Stav**  
Pass

**Poznámky**  
Tento pozitivní test ověřuje, že volba `3` spustí funkci `odstranit_ukol()`.
Samotné odstranění úkolu ověřuje samostatný test.


### TC04 – Volba 4 v hlavním menu

**Popis**  
Ověřit, že volba `4` ukončí program.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu.

**Kroky testu**

1. Ověř, že hlavní menu zobrazuje možnost `4. Konec programu`.
2. Na výzvu `Vyberte možnost (1-4):` zadej `4` a stiskni Enter.

**Očekávaný výsledek**  
Program zobrazí hlášku `Konec programu.` a ukončí se. Hlavní menu se už znovu nezobrazí.

**Skutečný výsledek**  
Program vypsal `Konec programu.` Hlavní menu se už nezobrazilo.

**Stav**  
Pass

**Poznámky**  
Volba `4` je nejvyšší platná volba v hlavním menu.


### TC05 – Neplatná volba 5 v hlavním menu

**Popis**  
Ověřit, že program upozorní na neplatnou volbu a umožní nový pokus.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu.

**Kroky testu**

1. Na výzvu `Vyberte možnost (1-4):` zadej `5` a stiskni Enter.
2. Zkontroluj hlášku a ověř, že program znovu čeká na volbu v hlavním menu.

**Očekávaný výsledek**  
Program zobrazí upozornění na neplatnou volbu, znovu vypíše hlavní menu
a čeká na další vstup.

**Skutečný výsledek**  
Program vypsal `Neplatná volba. Zadejte číslo od 1 do 4.`
Poté znovu zobrazil hlavní menu a výzvu k zadání volby.

**Stav**  
Pass

**Poznámky**  
Jde o negativní test. Hodnota `5` je těsně nad horní hranicí platných voleb.


## Přidání úkolu

### TC06 – Přidání prvního úkolu

**Popis**  
Ověřit, že program uloží první úkol se správným názvem a popisem.

**Vstupní podmínky**  
Program je nově spuštěný, zobrazuje hlavní menu a seznam úkolů je prázdný.

**Kroky testu**

1. V hlavním menu zadej `1` a stiskni Enter.
2. Jako název zadej `Úklid kuchyně` a stiskni Enter.
3. Jako popis zadej `vysát, utřít prach, umýt nádobí` a stiskni Enter.
4. Po návratu do hlavního menu zadej `2` a stiskni Enter.

**Očekávaný výsledek**  
Program potvrdí přidání úkolu a vrátí se do hlavního menu.
Po volbě `2` zobrazí právě jeden úkol pod číslem `1` se zadaným názvem a popisem.

**Skutečný výsledek**  
Program vypsal `Úkol 'Úklid kuchyně' byl přidán.` a zobrazil hlavní menu.
Po volbě `2` vypsal Seznam úkolů: `1. Úklid kuchyně - vysát, utřít prach, umýt nádobí`.

**Stav**  
Pass

**Poznámky**  
Jde o pozitivní i hraniční případ. Seznam přechází z nuly na jeden úkol.


### TC07 – Přidání dalšího úkolu

**Popis**  
Ověřit, že se nový úkol přidá za existující úkol a oba zůstanou v seznamu.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu. V seznamu je právě jeden úkol
`Úklid kuchyně` s popisem `vysát, utřít prach, umýt nádobí`.

**Kroky testu**

1. V hlavním menu zadej `1` a stiskni Enter.
2. Jako název zadej `Úklid chodby` a stiskni Enter.
3. Jako popis zadej `vysát, utřít prach, poklidit věci` a stiskni Enter.
4. Po návratu do hlavního menu zadej `2` a stiskni Enter.

**Očekávaný výsledek**  
Program potvrdí přidání úkolu `Úklid chodby` a vrátí se do hlavního menu.
Po volbě `2` zobrazí přesně dva úkoly v tomto pořadí:

1. `Úklid kuchyně - vysát, utřít prach, umýt nádobí`
2. `Úklid chodby - vysát, utřít prach, poklidit věci`

**Skutečný výsledek**  
Program vypsal `Úkol 'Úklid chodby' byl přidán.` a vrátil se do hlavního menu.
Po volbě `2` se zobrazily právě dva úkoly v tomto pořadí:

1. `Úklid kuchyně - vysát, utřít prach, umýt nádobí`
2. `Úklid chodby - vysát, utřít prach, poklidit věci`

**Stav**  
Pass

**Poznámky**  
Tento pozitivní test ověřuje, že přidání dalšího úkolu nepřepíše původní položku.


### TC08 – Přidání úkolu s prázdným názvem

**Popis**  
Ověřit, že program odmítne úkol, pokud je vyplněný pouze popis.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu.

**Kroky testu**

1. V hlavním menu zadej `1` a stiskni Enter.
2. U výzvy k zadání názvu stiskni Enter bez zadání textu.
3. Jako popis zadej `vysát, vytřít` a stiskni Enter.

**Očekávaný výsledek**  
Program upozorní na chybějící údaj a vyžádá si znovu název i popis.
Potvrzení o přidání úkolu se nezobrazí.

**Skutečný výsledek**  
Program vypsal `Název ani popis nesmí být prázdný. Zadejte oba údaje znovu.`
Poté znovu zobrazil výzvu `Zadejte název úkolu:` bez potvrzení o přidání.

**Stav**  
Pass

**Poznámky**  
V tomto negativním testu je prázdný pouze název. Popis je vyplněný.


### TC09 – Přidání úkolu s prázdným popisem

**Popis**  
Ověřit, že program odmítne úkol, pokud je vyplněný pouze název.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu.

**Kroky testu**

1. V hlavním menu zadej `1` a stiskni Enter.
2. Jako název zadej `úklid koupelny` a stiskni Enter.
3. U výzvy k zadání popisu stiskni Enter bez zadání textu.

**Očekávaný výsledek**  
Program upozorní na chybějící údaj a vyžádá si znovu název i popis.
Potvrzení o přidání úkolu se nezobrazí.

**Skutečný výsledek**  
Program vypsal `Název ani popis nesmí být prázdný. Zadejte oba údaje znovu.`
Poté znovu zobrazil výzvu `Zadejte název úkolu:` bez potvrzení o přidání.

**Stav**  
Pass

**Poznámky**  
V tomto negativním testu je prázdný pouze popis. Název je vyplněný.


## Zobrazení úkolů

### TC10 – Zobrazení prázdného seznamu

**Popis**  
Ověřit, že program zvládne zobrazit seznam, ve kterém zatím nejsou žádné úkoly.

**Vstupní podmínky**  
Program je nově spuštěný, zobrazuje hlavní menu a seznam úkolů je prázdný.

**Kroky testu**

1. V hlavním menu zadej `2` a stiskni Enter.
2. Zkontroluj výpis seznamu a návrat do hlavního menu.

**Očekávaný výsledek**  
Program vypíše `Seznam úkolů je prázdný.` a nezobrazí žádný
očíslovaný úkol. Poté znovu zobrazí hlavní menu a čeká na další volbu.

**Skutečný výsledek**  
Po volbě `2` program vypsal `Seznam úkolů je prázdný.`
Poté znovu zobrazil hlavní menu a čekal na další volbu.

**Stav**  
Pass

**Poznámky**  
Jde o hraniční případ, kdy seznam obsahuje nula položek.


### TC11 – Zobrazení jednoho úkolu

**Popis**  
Ověřit, že se jediný uložený úkol zobrazí pod číslem `1` s názvem i popisem.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu. V seznamu je právě jeden úkol
s názvem `Úklid kuchyně` a popisem `vysát, utřít prach, umýt nádobí`.

**Kroky testu**

1. V hlavním menu zadej `2` a stiskni Enter.
2. Zkontroluj počet položek, číslo úkolu, název a popis.
3. Ověř, že se znovu zobrazilo hlavní menu.

**Očekávaný výsledek**  
Program zobrazí nadpis `Seznam úkolů:` a jedinou položku
`1. Úklid kuchyně - vysát, utřít prach, umýt nádobí`.
Poté znovu zobrazí hlavní menu.

**Skutečný výsledek**  
Program pod nadpisem `Seznam úkolů:` zobrazil
`1. Úklid kuchyně - vysát, utřít prach, umýt nádobí`.
Poté znovu zobrazil hlavní menu.

**Stav**  
Pass

**Poznámky**  
Tento pozitivní test ověřuje výpis jedné položky včetně číslování od `1`.


### TC12 – Zobrazení více úkolů

**Popis**  
Ověřit, že program zobrazí všechny uložené úkoly ve správném pořadí,
každý s vlastním číslem, názvem a popisem.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu. V seznamu jsou v tomto pořadí dva úkoly:

1. `Úklid kuchyně` – `vysát, utřít prach, umýt nádobí`
2. `Úklid chodby` – `vysát, utřít prach, poklidit věci`

**Kroky testu**

1. V hlavním menu zadej `2` a stiskni Enter.
2. Zkontroluj počet položek, jejich pořadí, čísla, názvy a popisy.
3. Ověř, že se znovu zobrazilo hlavní menu.

**Očekávaný výsledek**  
Program pod nadpisem `Seznam úkolů:` zobrazí právě tyto dva řádky:

1. `Úklid kuchyně - vysát, utřít prach, umýt nádobí`
2. `Úklid chodby - vysát, utřít prach, poklidit věci`

Poté znovu zobrazí hlavní menu.

**Skutečný výsledek**  
Po volbě `2` program pod nadpisem `Seznam úkolů:` zobrazil dva úkoly
v pořadí, v jakém byly přidány:

1. `Úklid kuchyně - vysát, utřít prach, umýt nádobí`
2. `Úklid chodby - vysát, utřít prach, poklidit věci`

Poté znovu zobrazil hlavní menu.

**Stav**  
Pass

**Poznámky**  
Test ověřuje pořadí a číslování více položek v seznamu.


## Odstranění úkolu

### TC13 – Odstranění jednoho ze dvou úkolů

**Popis**  
Ověřit, že program odstraní vybraný úkol a ponechá druhý v seznamu.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu. V seznamu jsou v tomto pořadí dva úkoly:

1. `Úklid kuchyně - vysát, utřít prach, umýt nádobí`
2. `Úklid chodby - vysát, utřít prach, poklidit věci`

**Kroky testu**

1. V hlavním menu zadej `3` a stiskni Enter.
2. Zkontroluj, že se zobrazily oba úkoly.
3. Na výzvu k zadání čísla úkolu zadej `1` a stiskni Enter.
4. Po návratu do hlavního menu zadej `2` a stiskni Enter.

**Očekávaný výsledek**  
Program zobrazí oba úkoly a vypíše `Zadejte číslo úkolu, který chcete odstranit:`.  Po výběru čísla `1` potvrdí odstranění úkolu
`Úklid kuchyně` a vrátí se do menu. Po volbě `2` zobrazí
jen úkol `Úklid chodby` s původním popisem, nově pod číslem `1`.

**Skutečný výsledek**  
Program zobrazil oba úkoly, a zeptal se na číslo úkolu, který chceme smazat. Po zadání `1` vypsal `Úkol 'Úklid kuchyně' byl odstraněn.`
a vrátil se do menu. Po volbě `2` zobrazil pouze
`1. Úklid chodby - vysát, utřít prach, poklidit věci`.

**Stav**  
Pass

**Poznámky**  
Pozitivní test ověřuje také přečíslování zbývajícího úkolu.


### TC14 – Odstranění posledního úkolu

**Popis**  
Ověřit, že po odstranění jediného zbývajícího úkolu je seznam prázdný.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu. V seznamu je právě jeden úkol
`úklid chodby` s popisem `vysát, uklidit, utřít prach`.

**Kroky testu**

1. V hlavním menu zadej `3` a stiskni Enter.
2. Ověř, že se zobrazí jediný uložený úkol pod číslem `1`.
3. Na výzvu k zadání čísla úkolu zadej `1` a stiskni Enter.
4. Po návratu do hlavního menu zadej `2` a stiskni Enter.
5. Zkontroluj hlášku o prázdném seznamu a návrat do hlavního menu.

**Očekávaný výsledek**  
Program vypíše `Úkol 'úklid chodby' byl odstraněn.`
a vrátí se do hlavního menu.
Po volbě `2` vypíše `Seznam úkolů je prázdný.`, nezobrazí žádný
očíslovaný úkol a znovu zobrazí hlavní menu.

**Skutečný výsledek**  
Program zobrazil jediný uložený úkol pod číslem `1`.
Po zadání čísla `1` vypsal `Úkol 'úklid chodby' byl odstraněn.`
a vrátil se do hlavního menu.
Po volbě `2` vypsal `Seznam úkolů je prázdný.`
a znovu zobrazil hlavní menu, kde čekal na další volbu.

**Stav**  
Pass

**Poznámky**  
Jde o hraniční případ. Seznam přechází z jedné položky na nulu.


### TC15 – Odstranění úkolu s neexistujícím číslem

**Popis**  
Ověřit, že program upozorní na neexistující číslo a nesmaže žádný úkol.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu. V seznamu je právě jeden úkol
`Úklid chodby` s popisem `vysát, utřít prach, poklidit věci`.

**Kroky testu**

1. V hlavním menu zadej `3` a stiskni Enter.
2. Na výzvu k zadání čísla úkolu zadej `9` a stiskni Enter.
3. Po návratu do hlavního menu zadej `2` a stiskni Enter.
4. Zkontroluj, že původní úkol zůstal v seznamu.

**Očekávaný výsledek**  
Program vypíše `Úkol s tímto číslem neexistuje.` a vrátí se do menu.
Po volbě `2` se stále zobrazí původní úkol pod číslem `1` se stejným
názvem a popisem.

**Skutečný výsledek**  
Program vypsal `Úkol s tímto číslem neexistuje.` a vrátil se do menu.
Po zadání volby `2` program zobrazil seznam úkolu, ve kterém je `1. Úklid chodby - vysát, utřít prach, poklidit věci`

**Stav**  
Pass

**Poznámky**  
Jde o negativní test. Číslo `9` neodpovídá žádnému uloženému úkolu.


### TC16 – Pokus o odstranění úkolu z prázdného seznamu

**Popis**  
Ověřit, že program zvládne volbu odstranění, i když seznam neobsahuje žádný úkol.

**Vstupní podmínky**  
Program běží a zobrazuje hlavní menu. Seznam úkolů je prázdný.

**Kroky testu**

1. V hlavním menu zadej `3` a stiskni Enter.
2. Zkontroluj zobrazenou hlášku a návrat do hlavního menu.

**Očekávaný výsledek**  
Program vypíše `Seznam úkolů je prázdný.` a rovnou zobrazí hlavní menu.
Výzva k zadání čísla úkolu se nezobrazí.

**Skutečný výsledek**  
Po volbě `3` program vypsal `Seznam úkolů je prázdný.` a znovu zobrazil
hlavní menu. Výzva k zadání čísla úkolu se nezobrazila.

**Stav**  
Pass

**Poznámky**  
Jde o hraniční případ s nulovým počtem úkolů.