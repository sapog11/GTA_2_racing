# Fíčury (signature) aut – každé auto má svou „fišku“ v tuningu

Princip: každé auto má **jednu výrazně svoji tuningovou fišku** (kromě sdílených: křídlo, lipy, prahy, pancíř). Je to vždy vidět ze 3/4 pohledu a chová se trochu hráčsky (zvuk/efekt). **Žádná loga ani reálné značky, žádné narážky na drogy.**

| auto | fiška | vzhled (rozměry orientační) | materiál | efekt / chování |
|---|---|---|---|---|
| golfik | **Klíšská linka** | červený pruh 18 mm přes mřížku a boky prahů, dva kulaté zadní prstence | lak `paint_metal`, pruh `led` slabý | při driftu červený záblesk pruhu |
| bavorak | **Anděl** | dva světelné prstence Ø130 mm kolem světlometů, kouř z pneu | prstence `led` | kouř z pneu při bočním smyku zvýrazněn |
| imprezka | **Zlatá rallye** | zlaté disky, rampa světel na střeše (4× Ø110) , bláto-flaps | disky `alloy_rim` zlaté; rampa `plastic_black` + `led` | světelná rampa zapnuta v noci |
| felda | **Turbo z bazaru** | nesladěné dveře (jiný odstín), vyčnívající hadice intercooleru Ø60 mm, rezavé lemy | `rust` + `paint_gloss` | pískot turba, občasné chrčení |
| supka | **Dvojí křídlo** | velké nastavitelné křídlo se 2 vzpěrami, vyklápěcí světla | křídlo `carbon` | křídlo se při rychlosti > 300 km/h sklopí |
| civka (Drago) | **Černý drak** | tenký červený proužek (pinstripe) po bocích + 2 kulatá světla vzadu | `led` jemný červený | při nitru fialový plamen z výfuku |
| dzip | **Expediční** | šnorchl, střešní nosič, naviják na čele, rezerva vzadu | `steel_dark`, `mud` | naviják tahá ze smyku (kosmetika) |
| krosik | **Rodinný** | střešní box 1200×420×300 mm, nosič kol, LED lišta | box `plastic_black`, lišta `led` | při brzdění lišta blikne |
| koncept | **Aktivní aero** | pohyblivé lamely u spodku a zad, svítící spodek tyrkysový | `carbon`, `led` #2a9d8f | lamely se otevřou při zrychlení |
| kupe | **Retro vyklápěcí světla** | popup světlomety, lehký dukáč | lak + chrom | světla vyklopí s mikrozvukem |
| muscle | **Kompresor** | kompresor z kapoty, matné pruhy přes střechu a kapotu | `steel_brushed`, `paint_matte` | zvuk kompresoru, tryskání |
| blower | **Dragster** | matná černá, boční výfuky Ø100 mm, malé přední kolečko | `paint_matte`, `chrome` | plamen z výfuků při řazení |
| mini | **Parkoviště** | malý nosič, kostkovaný pruh přes střechu | lak + `led` | zvuk malého klaksonu |
| sedan | **Starostova limuzína** | kůže uvnitř, vlaječka na kapotě (bez znaku města!) | `leather`, `chrome` | tichý chod |
| kombi | **Chata a hokej** | střešní nosič, kufr s lyžemi, nálepky | `steel_brushed` | — |
| vitka | **Řemeslník** | žebřík na střeše, kafe v držáku, přepravka | `steel_brushed` | bliká výstražné oranžové světlo |
| traffic_taxi | **Taxi** | střešní svítilna „TAXI“ (text není značka), kostky | `lamp_lens` | rozsvítí se při volné jízdě |

## Společné doplňky (vlastní materiály, viz `MATERIALS.md`)
křídlo, ducktail, prahy, lip, flaps, rally světla, spoiler, mřížky (`design/upgrades/*.png`, `kits.json`), **pancíř** (`ARMOR.md`).

## Měření
Rozměry doplňků jsou v `design/upgrades/kits.json` v jednotkách `u = L/46` (ověřit na skutečném autě). U nových fišek (rampa, box, pinstripe) měřit po zakreslení na čistém výkresu (`design/blueprints/<id>_clean.png`) a zapsat do `design/cars/<id>.md`.
