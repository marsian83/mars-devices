<div align="center">

<h1>mars-devices</h1>

**Which Bluetooth accessory just connected, and what it looks like.**

<img src="art/sony-wh-1000xm6/still.webp" width="120" alt="Sony WH-1000XM6">
<img src="art/samsung-galaxy-buds4-pro/still.webp" width="120" alt="Samsung Galaxy Buds4 Pro">
<img src="art/marshall-emberton-iii/still.webp" width="120" alt="Marshall Emberton III">
<img src="art/samsung-galaxy-watch-ultra2/still.webp" width="120" alt="Samsung Galaxy Watch Ultra2">
<img src="art/sony-dualsense-wireless-controller-ps5/still.webp" width="120" alt="Sony DualSense controller">
<img src="art/google-pixel-buds-pro-2/still.webp" width="120" alt="Google Pixel Buds Pro 2"><br>
<img src="art/xiaomi-smart-band-10/still.webp" width="120" alt="Xiaomi Smart Band 10">
<img src="art/logitech-mx-master-4/still.webp" width="120" alt="Logitech MX Master 4">
<img src="art/nothing-ear/still.webp" width="120" alt="Nothing Ear">
<img src="art/samsung-galaxy-smarttag2/still.webp" width="120" alt="Samsung Galaxy SmartTag2">
<img src="art/shokz-openrun-pro-2/still.webp" width="120" alt="Shokz OpenRun Pro 2">
<img src="art/jbl-flip-7/still.webp" width="120" alt="JBL Flip 7">

![Devices](https://img.shields.io/badge/devices-1795-c2562a)
![Pictures](https://img.shields.io/badge/pictures-555-c2562a)
![Colours](https://img.shields.io/badge/colours-333-c2562a)
![Licence: CC0](https://img.shields.io/badge/licence-CC0-blue)

[What you get](#what-you-get) · [Match a device](#match-a-device) · [Colours](#colours) · [The list](#the-list) · [The index](#the-index) · [Help fill it in](#help-fill-it-in)

</div>

A list of the earbuds, headphones, speakers, watches, bands, trackers, controllers,
keyboards and mice people actually own, with the IDs they send over Bluetooth and pictures
of the popular ones. [Mars uses it](https://github.com/marsian83/mars) to show the right picture and settings when a device
connects. It's public domain, so use it in your own app.

## What you get

**A name for what a device sends.** Look up the ID and get the product:

| The device sends | Look up in `index.json` | You get | Picture |
|---|---|---|---|
| Fast Pair service data `DA 2D B1` | `fastpair["DA2DB1"]` | Google Pixel Buds Pro 2 | <img src="art/google-pixel-buds-pro-2/still.webp" width="72" alt="Google Pixel Buds Pro 2"> |
| Samsung service data `01 67 …` | `samsung["0x0167"]` | Samsung Galaxy Buds4 Pro | <img src="art/samsung-galaxy-buds4-pro/still.webp" width="72" alt="Samsung Galaxy Buds4 Pro"> |
| Apple manufacturer data `07 19 01 27 20 …` | `apple["0x2027"]` | Apple AirPods Pro 3 | <img src="art/apple-airpods-pro-3/still.webp" width="72" alt="Apple AirPods Pro 3"> |
| Device ID `usb:v054Cp0CE6d0100` | `pid["054c:0ce6"]` | Sony DualSense | <img src="art/sony-dualsense-wireless-controller-ps5/still.webp" width="72" alt="Sony DualSense"> |

**A record for each product**, here one row of `devices.csv` with some columns left out:

```json
{
  "id": "samsung-galaxy-buds4-pro",
  "brand": "Samsung",
  "product": "Galaxy Buds4 Pro",
  "category": "earbuds",
  "year": "2026",
  "tier": "1",
  "other_ids": "samsung:0x0167;samsung:0x0168;samsung:0x0169",
  "notes": "0x0167 Black; 0x0168 White; 0x0169 Apricot"
}
```

**A picture and a short intro animation** for 555 products, on a transparent ground:

<table>
<tr>
<td align="center"><img src="art/apple-airpods-pro-3/intro.avif" width="180" alt="AirPods Pro 3 intro animation"></td>
<td align="center"><img src="art/google-pixel-buds-pro-2/intro.avif" width="180" alt="Pixel Buds Pro 2 intro animation"></td>
<td align="center"><img src="art/sony-wh-1000xm6/intro.avif" width="180" alt="WH-1000XM6 intro animation"></td>
<td align="center"><img src="art/sony-dualsense-wireless-controller-ps5/intro.avif" width="180" alt="DualSense intro animation"></td>
</tr>
<tr>
<td align="center"><code>apple-airpods-pro-3</code></td>
<td align="center"><code>google-pixel-buds-pro-2</code></td>
<td align="center"><code>sony-wh-1000xm6</code></td>
<td align="center"><code>sony-dualsense-wireless-controller-ps5</code></td>
</tr>
</table>

**The right colour, when the device says which one it is.** 333 colours of 124 products so
far, each with its own picture and animation:

<table>
<tr>
<td align="center"><img src="art/samsung-galaxy-buds2/olive/still.webp" width="130" alt="Galaxy Buds2, olive"></td>
<td align="center"><img src="art/samsung-galaxy-buds2-pro/purple/still.webp" width="130" alt="Galaxy Buds2 Pro, purple"></td>
<td align="center"><img src="art/sony-wh-1000xm6/blue/still.webp" width="130" alt="WH-1000XM6, midnight blue"></td>
<td align="center"><img src="art/bose-ultra-open-earbuds/chilled-lilac/still.webp" width="130" alt="Ultra Open, lilac"></td>
</tr>
<tr>
<td align="center">Galaxy Buds2, olive</td>
<td align="center">Galaxy Buds2 Pro, purple</td>
<td align="center">WH-1000XM6, midnight blue</td>
<td align="center">Ultra Open, lilac</td>
</tr>
<tr>
<td align="center"><img src="art/google-pixel-buds-pro/coral/still.webp" width="130" alt="Pixel Buds Pro, coral"></td>
<td align="center"><img src="art/nothing-cmf-buds-pro-2/orange/still.webp" width="130" alt="CMF Buds Pro 2, orange"></td>
<td align="center"><img src="art/jbl-flip-7/red/still.webp" width="130" alt="JBL Flip 7, red"></td>
<td align="center"><img src="art/marshall-major-v/brown/still.webp" width="130" alt="Major V, brown"></td>
</tr>
<tr>
<td align="center">Pixel Buds Pro, coral</td>
<td align="center">CMF Buds Pro 2, orange</td>
<td align="center">JBL Flip 7, red</td>
<td align="center">Major V, brown</td>
</tr>
</table>

**A plain picture for everything else**, one for each of 27 kinds of device:

<p>
<img src="art/generic/earbuds.webp" width="100" alt="Generic earbuds">
<img src="art/generic/headphones.webp" width="100" alt="Generic headphones">
<img src="art/generic/speaker.webp" width="100" alt="Generic speaker">
<img src="art/generic/watch.webp" width="100" alt="Generic watch">
<img src="art/generic/controller.webp" width="100" alt="Generic controller">
<img src="art/generic/keyboard.webp" width="100" alt="Generic keyboard">
<img src="art/generic/tracker.webp" width="100" alt="Generic tracker">
</p>

## Match a device

Everything you need is `index.json` and the `art` folder. Copy them into your project, or
fetch them:

```
https://raw.githubusercontent.com/marsian83/mars-devices/main/index.json
https://raw.githubusercontent.com/marsian83/mars-devices/main/art/<id>/still.webp
```

Put a commit hash in place of `main` and your app only changes when you say so.

### Where each ID is

Try these from top to bottom and stop at the first one the index knows.

| Kind | Where to read it | Index key |
|---|---|---|
| Fast Pair | Service data `0xFE2C`, when it is exactly 3 bytes | `fastpair`, 6 upper-case hex digits |
| Galaxy Buds | Service data `a7a473e9-19c6-491b-aea6-7ea92b8f043a`, bytes 0 and 1, big-endian | `samsung`, such as `0x0167` |
| AirPods and Beats | Manufacturer data of company `0x004C` that starts `07 19 00` or `07 19 01`, bytes 3 and 4, little-endian | `apple`, such as `0x2027` |
| Controllers, keyboards, mice | Vendor and product ID, `Modalias` in BlueZ | `pid` when it starts with `usb:`, `btpid` when it starts with `bluetooth:`, such as `054c:0ce6` |
| Anything with a name | The Bluetooth name | `name`, then the product names |

### In Python

This needs nothing but the standard library. It returns a list, because a name like
"AirPods Pro" belongs to several generations.

```python
import json
import re

index = json.load(open("index.json"))
FAST_PAIR = "0000fe2c-0000-1000-8000-00805f9b34fb"
GALAXY_BUDS = "a7a473e9-19c6-491b-aea6-7ea92b8f043a"
APPLE = 0x004C


def plain(name):
    return re.sub(r"[^a-z0-9]", "", name.lower())


def products(found):
    return [dict(zip(index["fields"], index["products"][i]))
            for i in (found if isinstance(found, list) else [found])]


def by_name(name):
    names = {}
    for i, product in enumerate(index["products"]):
        names.setdefault(plain(product[2]), []).append(i)
    names |= {plain(k): v for k, v in index["keys"]["name"].items()}
    inside = [n for n in names if len(n) >= 6 and n in plain(name)]
    return products(names[max(inside, key=len)]) if inside else []


COLOURS = {key: colour for _, colour, keys in index["colours"] for key in keys}


def match(service_data={}, manufacturer_data={}, modalias="", name=""):
    ids, colour = [], None
    fast_pair = service_data.get(FAST_PAIR, b"")
    if len(fast_pair) == 3:
        ids.append(("fastpair", fast_pair.hex().upper()))
    buds = service_data.get(GALAXY_BUDS, b"")
    if len(buds) >= 2:
        ids.append(("samsung", f"0x{int.from_bytes(buds[:2], 'big'):04X}"))
    apple = manufacturer_data.get(APPLE, b"")
    if len(apple) >= 5 and apple[:3] in (b"\x07\x19\x00", b"\x07\x19\x01"):
        ids.append(("apple", f"0x{int.from_bytes(apple[3:5], 'little'):04X}"))
        if apple[2] == 1 and len(apple) > 9:
            colour = COLOURS.get(f"apple:{ids[-1][1]}/0x{apple[9]:02X}")
    if m := re.match(r"(usb|bluetooth):v(\w{4})p(\w{4})", modalias):
        ids.append(("pid" if m[1] == "usb" else "btpid", f"{m[2]}:{m[3]}".lower()))
    for scheme, value in ids:
        if value in index["keys"][scheme]:
            colour = colour or COLOURS.get(f"{scheme}:{value}")
            return [p | {"colour": colour} for p in products(index["keys"][scheme][value])]
    return by_name(name)


def picture(product):
    if product.get("colour"):
        return f"art/{product['id']}/{product['colour']}/still.webp"
    if product["picture"]:
        return f"art/{product['id']}/still.webp"
    return f"art/generic/{index['categories'][product['category']]}.webp"
```

```python
>>> [buds] = match(service_data={FAST_PAIR: bytes.fromhex("DA2DB1")})
>>> index["brands"][buds["brand"]], buds["name"]
('Google', 'Pixel Buds Pro 2')
>>> picture(buds)
'art/google-pixel-buds-pro-2/still.webp'
>>> [red] = match(service_data={GALAXY_BUDS: bytes.fromhex("0107")})
>>> picture(red)
'art/samsung-galaxy-buds-plus/red/still.webp'
>>> [p["name"] for p in match(name="Alice's AirPods Pro")]
['AirPods Pro (1st gen)', 'AirPods Pro 2 (Lightning)', 'AirPods Pro 2 (USB-C)']
```

### With a live scan

[Bleak](https://github.com/hbldh/bleak) works on Linux, Windows, macOS and Android, and its
scan results fit `match` as they are. Add this below the code above:

```python
import asyncio
from bleak import BleakScanner


async def main():
    found = await BleakScanner.discover(timeout=10, return_adv=True)
    for device, advert in found.values():
        for product in match(advert.service_data, advert.manufacturer_data,
                             name=advert.local_name or ""):
            print(device.address, product["name"], picture(product))


asyncio.run(main())
```

### Good to know

- **Fast Pair IDs are only sent in pairing mode.** Remember the product when someone pairs a
  device, because it won't tell you again once it is connected.
- **A name is a guess.** People rename their devices, so trust an ID over a name.
- **About a third of the list has no ID yet.** Those products can only be found by name.
- **The AirPods and Galaxy Buds layouts aren't documented by their makers.** They come from
  open source apps that read them, and could change with new models.

## Colours

Some makers give each colour its own model number, so the number a device sends also says which
colour it is. A colour with art of its own has the same two files as the product, one folder down:

```
art/samsung-galaxy-buds-plus/still.webp        the usual picture
art/samsung-galaxy-buds-plus/red/still.webp    the red ones
art/samsung-galaxy-buds-plus/red/intro.avif
```

`index.colours` says which numbers mean which colour, written `scheme:value` as in `other_ids`:

```js
const [product, colour, keys] = index.colours[n]           // [120, "red", ["samsung:0x0107"]]
keys.includes("samsung:0x0107")                            // these are the red ones
`art/${index.products[product][0]}/${colour}/still.webp`
```

Apple and Beats send one model number for every colour, and the colour as a byte of its own. Their
numbers are written with both, `apple:0x2025/0x02`: model `0x2025` (Beats Solo 4), colour `0x02`
(slate blue). The same byte means a different colour on another model. It is byte 9 of the
`07 19 01` message; where the pairing mode message (`07 19 00`) carries it isn't known yet.

- **No match means the usual picture.** A number that isn't in `index.colours` is still in
  `index.keys`, so you know the product and show its picture from `art/<id>/`.
- **Never guess a colour from a name.** Names don't carry it.
- **Remember it with the product.** Galaxy Buds always send their number, but a Fast Pair ID is only
  sent in pairing mode.
- **Only colours with art are listed.** [`sources/colours.csv`](sources/colours.csv) holds them, with
  where each number came from.

## The list

[`devices.csv`](devices.csv) has one row per product, not per colour.

| Column | What it holds |
|---|---|
| `id` | A stable name for the product, such as `sony-wh-1000xm5`. It never changes once given, even if the product name is corrected |
| `brand`, `product` | The name people know it by |
| `category` | earbuds, headphones, neckband, open-ear, speaker, watch, band, tracker, controller, keyboard, mouse or other |
| `year` | Release year |
| `tier` | 1 for flagships and best sellers, 2 for popular, 3 for niche, blank for not rated yet |
| `extension` | The Mars extension that holds its settings (noise control, EQ and so on), if one is planned |
| `fastpair_ids` | Google Fast Pair model IDs in hex, every colour, separated by `;`, some written with `0x` in front and some without |
| `other_ids` | Other ways it announces itself, as `scheme:value` |
| `id_source` | Where the IDs came from |
| `notes` | Anything else worth knowing |
| `origin` | Which file in `sources/` the row came from |

The `other_ids` schemes:

| Scheme | Meaning |
|---|---|
| `apple:0x2014` | Apple and Beats proximity pairing model number |
| `samsung:0x0167` | Galaxy Buds model and colour ID, 16 bits, big-endian as the buds send it in service data `a7a473e9-19c6-491b-aea6-7ea92b8f043a` and in Samsung manufacturer data (company 0x0075) |
| `pid:054c:0ce6` | USB vendor and product ID (BlueZ's `Modalias` `usb:v054Cp0CE6`) |
| `btpid:009e:4066` | Bluetooth company and product ID (`Modalias` `bluetooth:v009Ep4066`) |
| `uuid:0xFEED` | A service UUID it advertises, shared by a whole brand |
| `name:...` | A Bluetooth name pattern |

## The index

[`index.json`](index.json) is the same list, small enough to ship (about 150 KB, 46 KB
gzipped), for looking a device up from what it announces:

```js
const i = index.keys.fastpair["DA2DB1"]   // fastpair, apple, samsung, pid, btpid, uuid, name
const [id, brand, name, category, tier, extension, picture] = index.products[i]
index.brands[brand]                        // "Google"
index.categories[category]                 // "earbuds"
extension && index.extensions[extension - 1]
```

A key maps to one product, or to a list when the value is shared, as a Bluetooth name like
"AirPods Pro" is by several generations. Tier 0 means not rated yet. `picture` is 1 when
[`art/<id>/still.webp`](art) exists, 2 when `intro.avif` is beside it, and 0 with neither.

`index.services` finds an extension for a paired device the list has no ID for, from the
control service its brand's protocol sits behind, which Bluetooth lists once it is paired:

```js
const [uuid, brand, extension, categories] = index.services[n]
device.uuids.some(u => u.toLowerCase().startsWith(uuid))   // uuid is lower-case
index.extensions[extension]                                // "sony-headphones"
categories.map(c => index.categories[c])                   // ["earbuds", "headphones"]
```

`uuid` is a whole UUID or, for a brand that ends it in the model, its start; no two lines share
one. `categories` are the kinds of device the extension covers, so an app can pick the one the
device's own class fits, or show no shape when several do. A product's own `extension` comes
first, and only a product of the service's brand takes the service's extension.

## Pictures

555 products have their own pictures, every tier 1 and tier 2 product among them. Each was modelled and
rendered for this repo, never copied from a maker's photo or app, on a transparent ground,
384 x 384.

| File | What it is |
|---|---|
| `art/<id>/intro.avif` | A 2 to 3 second animation, 30 frames a second, meant to play once |
| `art/<id>/still.webp` | Its last frame, to show before, after or instead |
| `art/generic/<kind>.webp` | A plain, brandless picture for a device with no picture of its own |

Stop the animation on its last frame yourself: some players loop it whatever the file says.
The files directly in `art/<id>/` show the product's most common colour. The others are under
[Colours](#colours).

## Where it comes from

`sources/fast-pair-models.csv` is a dump of Google's Fast Pair model list with phones, cars
and test entries taken out. `sources/research/` holds one file per brand group, put together
from best seller lists, market share reports, review sites and open source projects that read
these adverts. `sources/extensions.csv` says which brands and categories each extension
covers, with the open source project that documents the protocol, and whether Mars has built it yet (`yes`, `no`, or the product ids it supports so far): `index.json` names an extension only on products it supports, so an app never offers one that doesn't exist. Its `services` column holds the brand's control service UUIDs, or the start of one, separated by `;`; `index.services` lists them for every extension that is built, for the whole brand or for some products, so a model the list has no ID for is still reached. `listed_only` set to `yes` keeps an extension's services out: it is offered on the products in `built` and no others (Galaxy Buds). A brand with its own row lists its own products in `built`. `sources/ids.csv` keeps the `id` of a product whose name was corrected. `sources/tier-changes.csv` records each tier change and the evidence for it. Tiers
follow what people own, so an older model that is still everywhere stays in tier 1.

Rebuild the list and the index after changing a source:

```sh
python3 tools/build.py
```

## Help fill it in

Many popular devices still have no ID here, among them Sennheiser, Shokz and Huawei. If you
have one, a pull request with the ID and how you read it is very welcome.
Release years were mostly filled in from memory and are worth checking too.

## Licence

[CC0](LICENSE). The data is public domain. So are the pictures, as far as our own
work in them goes. Product names, logos and designs belong to their makers and are here only to
tell devices apart. This project isn't affiliated with or endorsed by any of them.
