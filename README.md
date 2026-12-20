<div align="center">

<h1>mars-devices</h1>

**Which Bluetooth accessory just connected, and how it tells you who it is.**

![Devices](https://img.shields.io/badge/devices-1803-c2562a)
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
| `brand`, `product` | The name people know it by |
| `category` | earbuds, headphones, neckband, open-ear, speaker, watch, band, tracker, controller, keyboard, mouse or other |
| `year` | Release year |
| `tier` | 1 for flagships and best sellers, 2 for popular, 3 for niche, blank for not rated yet |
| `fastpair_ids` | Google Fast Pair model IDs in hex, every colour, separated by `;` |
| `other_ids` | Other ways it announces itself, as `scheme:value` |
| `id_source` | Where the IDs came from |
| `notes` | Anything else worth knowing |
| `origin` | Which file in `sources/` the row came from |

The `other_ids` schemes:

| Scheme | Meaning |
|---|---|
| `apple:0x2014` | Apple and Beats proximity pairing model number |
| `samsung:0x850116` | Samsung manufacturer data model code (company 0x0075) |
| `pid:054c:0ce6` | USB or Bluetooth vendor and product ID |
| `name:...` | A Bluetooth name pattern |

## Where it comes from

`sources/fast-pair-models.csv` is a dump of Google's Fast Pair model list with phones, cars
and test entries taken out. `sources/research/` holds one file per brand group, put together
from best seller lists, market share reports, review sites and open source projects that read
these adverts. `sources/tier-changes.csv` records each tier change and the evidence for it. Tiers
follow what people own, so an older model that is still everywhere stays in tier 1.

Rebuild the list after changing a source:

```sh
python3 tools/build.py
```

## Help fill it in

Many popular devices still have no ID here, among them most Galaxy Buds, Sennheiser, Shokz
and Huawei. If you have one, a pull request with the ID and how you read it is very welcome.
Release years were mostly filled in from memory and are worth checking too.

## Licence

[CC0](LICENSE). The data is public domain.
