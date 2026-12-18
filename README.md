# 珍奶圓體 Boba Tea

[![Check](https://github.com/johannjahng/chinese-font-boba-tea/actions/workflows/check.yml/badge.svg)](https://github.com/johannjahng/chinese-font-boba-tea/actions/workflows/check.yml)

珍奶圓體以 [jf open 粉圓](https://github.com/justfont/open-huninn-font)為基礎，用
[資源圓體](https://github.com/CyanoHao/Resource-Han-Rounded)補上粉圓缺少的字：簡體字、罕用的
繁體字和韓文。粉圓是珍珠，資源圓體是奶茶。一套字型就能顯示傳統中文、簡體中文、日文、韓文和英文。

珍奶圆体以 jf open 粉圆为基础，用资源圆体补上粉圆缺少的字：简体字、罕用的繁体字和韩文。

Boba Tea is jf open huninn (the tapioca pearls) with the characters it lacks,
Simplified Chinese, rare Traditional Chinese and Korean, filled in from Resource
Han Rounded (the milk tea).

![珍奶圓體的字樣：傳統中文、简体中文、日本語、한국어和 English 各一行](docs/specimen.png)

## 下載 Download

到[最新版本](https://github.com/johannjahng/chinese-font-boba-tea/releases/latest)下載
`BobaTea-Regular.ttf`，Windows、macOS 和 Linux 都能安裝。

## 來源 Sources

| 部分 Part         | 字型 Font                                                                                                                       | 版本 Version | 授權 License                       |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------ | ---------------------------------- |
| 珍珠 The pearls   | [jf open 粉圓](https://github.com/justfont/open-huninn-font)，justfont，源自 MOTOYA 的小杉圓體 (Kosugi Maru) 和 Varela Round   | 2.1          | OFL 1.1；小杉圓體的部分 Apache 2.0 |
| 奶茶 The milk tea | [資源圓體](https://github.com/CyanoHao/Resource-Han-Rounded) Medium 的台灣、中國大陸和韓國版，Cyano Hao，源自 Adobe 的思源黑體 | 0.990        | OFL 1.1                            |

每個字取自哪裡、怎麼對齊，見 [Sources](docs/sources.md)。

## 授權 License

[SIL Open Font License 1.1](OFL.txt)，列有每位著作權人；粉圓的漢字改自小杉圓體，另附
[Apache License 2.0](Kosugi-Maru-Apache-2.0.txt)。The font, and the scripts that build
it, are under the SIL Open Font License 1.1.

## Documents

| Document                                         | What it covers                                                                     |
| ------------------------------------------------ | ---------------------------------------------------------------------------------- |
| [Sources](docs/sources.md)                       | What the font takes from each source font, and how they are put together.          |
| [Design Rules](docs/design-rules.md)             | The agreed design rules.                                                           |
| [Development](docs/development.md)               | The development environment, how to build and test, and the conventions to follow. |
| [Python Development](docs/development-python.md) | The rules that Python projects add to the development conventions.                 |
| [`AGENTS.md`](AGENTS.md)                         | Instructions for coding agents.                                                    |
