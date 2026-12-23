<div align="center">

<h1>mars-devices</h1>

**Which Bluetooth accessory just connected, and how it tells you who it is.**

![Devices](https://img.shields.io/badge/devices-1795-c2562a)
![Licence: CC0](https://img.shields.io/badge/licence-CC0-blue)

</div>

A list of the earbuds, headphones, speakers, watches, bands, trackers, controllers,
keyboards and mice people actually own, with the IDs each one sends over Bluetooth. Mars uses
it to show the right picture and settings when a device connects. It's public domain, so use it
in your own app.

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
| `fastpair_ids` | Google Fast Pair model IDs in hex, every colour, separated by `;` |
| `other_ids` | Other ways it announces itself, as `scheme:value` |
| `id_source` | Where the IDs came from |
| `notes` | Anything else worth knowing |
| `origin` | Which file in `sources/` the row came from |

The `other_ids` schemes:

| Scheme | Meaning |
|---|---|
| `apple:0x2014` | Apple and Beats proximity pairing model number |
| `samsung:0x0167` | Galaxy Buds model and colour ID, 16 bits, big-endian as the buds send it in service data `a7a473e9-19c6-491b-aea6-7ea92b8f043a` and in Samsung manufacturer data (company 0x0075) |
| `pid:054c:0ce6` | USB or Bluetooth vendor and product ID |
| `uuid:0xFEED` | A service UUID it advertises, shared by a whole brand |
| `name:...` | A Bluetooth name pattern |

## The index

[`index.json`](index.json) is the same list, small enough to ship (about 140 KB, 40 KB
gzipped), for looking a device up from what it announces:

```js
const i = index.keys.fastpair["DA2DB1"]   // fastpair, apple, samsung, pid, uuid, name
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

176 products have their own pictures, every tier 1 product among them. Each was modelled and
rendered for this repo, never copied from a maker's photo or app, on a transparent ground,
384 x 384.

| File | What it is |
|---|---|
| `art/<id>/intro.avif` | A 2 to 3 second animation, 30 frames a second, meant to play once |
| `art/<id>/still.webp` | Its last frame, to show before, after or instead |
| `art/generic/<kind>.webp` | A plain, brandless picture for a device with no picture of its own |

Stop the animation on its last frame yourself: some players loop it whatever the file says.
There is one colour per product for now, usually the most common one.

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
