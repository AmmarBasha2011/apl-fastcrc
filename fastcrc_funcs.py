"""مولّد تلقائياً — مكتبة fastcrc لـ APL.

مكتبة fastcrc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastcrc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTCRC_FUNCS = {
    "فاستكرك_كرك_16_ارك": "fastcrc.crc16.arc",
    "فاستكرك_كرك_16_اوتوسار": "fastcrc.crc16.autosar",
    "فاستكرك_كرك_16_بروفيبوس": "fastcrc.crc16.profibus",
    "فاستكرك_كرك_16_ت_10_ديف": "fastcrc.crc16.t10_dif",
    "فاستكرك_كرك_16_تمس_37157": "fastcrc.crc16.tms37157",
    "فاستكرك_كرك_16_تيليديسك": "fastcrc.crc16.teledisk",
    "فاستكرك_كرك_16_جسم": "fastcrc.crc16.gsm",
    "فاستكرك_كرك_16_جينيبوس": "fastcrc.crc16.genibus",
    "فاستكرك_كرك_16_دس_110": "fastcrc.crc16.dds_110",
    "فاستكرك_كرك_16_دنب": "fastcrc.crc16.dnp",
    "فاستكرك_كرك_16_ديكت_ر": "fastcrc.crc16.dect_r",
    "فاستكرك_كرك_16_ديكت_كس": "fastcrc.crc16.dect_x",
    "فاستكرك_كرك_16_ريلو": "fastcrc.crc16.riello",
    "فاستكرك_كرك_16_سبي_فوجيتسو": "fastcrc.crc16.spi_fujitsu",
    "فاستكرك_كرك_16_كدما_2000": "fastcrc.crc16.cdma2000",
    "فاستكرك_كرك_16_كسموديم": "fastcrc.crc16.xmodem",
    "فاستكرك_كرك_16_كمس": "fastcrc.crc16.cms",
    "فاستكرك_كرك_16_كيرميت": "fastcrc.crc16.kermit",
    "فاستكرك_كرك_16_لج_1200": "fastcrc.crc16.lj1200",
    "فاستكرك_كرك_16_ماكسيم_دو": "fastcrc.crc16.maxim_dow",
    "فاستكرك_كرك_16_مكرف_4_كسكس": "fastcrc.crc16.mcrf4xx",
    "فاستكرك_كرك_16_مودبوس": "fastcrc.crc16.modbus",
    "فاستكرك_كرك_16_نرسك_5": "fastcrc.crc16.nrsc_5",
    "فاستكرك_كرك_16_وبينسافيتي_ا": "fastcrc.crc16.opensafety_a",
    "فاستكرك_كرك_16_وبينسافيتي_ب": "fastcrc.crc16.opensafety_b",
    "فاستكرك_كرك_16_وسب": "fastcrc.crc16.usb",
    "فاستكرك_كرك_16_ومتس": "fastcrc.crc16.umts",
    "فاستكرك_كرك_16_يبم_3740": "fastcrc.crc16.ibm_3740",
    "فاستكرك_كرك_16_يبم_ريفين": "fastcrc.crc16.ibm_refin",
    "فاستكرك_كرك_16_يبم_سدلك": "fastcrc.crc16.ibm_sdlc",
    "فاستكرك_كرك_16_يسو_يك_14443_3_ا": "fastcrc.crc16.iso_iec_14443_3_a",
    "فاستكرك_كرك_16_ين_13757": "fastcrc.crc16.en_13757",
    "فاستكرك_كرك_32_أساس_91_د": "fastcrc.crc32.base91_d",
    "فاستكرك_كرك_32_اوتوسار": "fastcrc.crc32.autosar",
    "فاستكرك_كرك_32_بزيب_2": "fastcrc.crc32.bzip2",
    "فاستكرك_كرك_32_جامكرك": "fastcrc.crc32.jamcrc",
    "فاستكرك_كرك_32_ك_معكوس_ريسيبروكال_ريفين": "fastcrc.crc32.k_reversed_reciprocal_refin",
    "فاستكرك_كرك_32_كد_روم_يدك": "fastcrc.crc32.cd_rom_edc",
    "فاستكرك_كرك_32_كسفير": "fastcrc.crc32.xfer",
    "فاستكرك_كرك_32_كسوم": "fastcrc.crc32.cksum",
    "فاستكرك_كرك_32_مبيج_2": "fastcrc.crc32.mpeg_2",
    "فاستكرك_كرك_32_يسكسي": "fastcrc.crc32.iscsi",
    "فاستكرك_كرك_32_يسو_هدلك": "fastcrc.crc32.iso_hdlc",
    "فاستكرك_كرك_32_يكسم": "fastcrc.crc32.aixm",
    "فاستكرك_كرك_64_تمس_570_يسو": "fastcrc.crc64.tms570_iso",
    "فاستكرك_كرك_64_جو_يسو": "fastcrc.crc64.go_iso",
    "فاستكرك_كرك_64_كسز": "fastcrc.crc64.xz",
    "فاستكرك_كرك_64_وي": "fastcrc.crc64.we",
    "فاستكرك_كرك_64_يكما_182": "fastcrc.crc64.ecma_182",
    "فاستكرك_كرك_8_اوتوسار": "fastcrc.crc8.autosar",
    "فاستكرك_كرك_8_بلويتوث": "fastcrc.crc8.bluetooth",
    "فاستكرك_كرك_8_تيتش_3250": "fastcrc.crc8.tech_3250",
    "فاستكرك_كرك_8_جسم_ا": "fastcrc.crc8.gsm_a",
    "فاستكرك_كرك_8_جسم_ب": "fastcrc.crc8.gsm_b",
    "فاستكرك_كرك_8_دارك": "fastcrc.crc8.darc",
    "فاستكرك_كرك_8_دفب_س_2": "fastcrc.crc8.dvb_s2",
    "فاستكرك_كرك_8_روهك": "fastcrc.crc8.rohc",
    "فاستكرك_كرك_8_ساي_ج_1850": "fastcrc.crc8.sae_j1850",
    "فاستكرك_كرك_8_سمبوس": "fastcrc.crc8.smbus",
    "فاستكرك_كرك_8_كدما_2000": "fastcrc.crc8.cdma2000",
    "فاستكرك_كرك_8_لت": "fastcrc.crc8.lte",
    "فاستكرك_كرك_8_ماكسيم_دو": "fastcrc.crc8.maxim_dow",
    "فاستكرك_كرك_8_ميفار_ماد": "fastcrc.crc8.mifare_mad",
    "فاستكرك_كرك_8_نرسك_5": "fastcrc.crc8.nrsc_5",
    "فاستكرك_كرك_8_وبينسافيتي": "fastcrc.crc8.opensafety",
    "فاستكرك_كرك_8_وكدما": "fastcrc.crc8.wcdma",
    "فاستكرك_كرك_8_ي_432_1": "fastcrc.crc8.i_432_1",
    "فاستكرك_كرك_8_ي_كود": "fastcrc.crc8.i_code",
}

FASTCRC_CONSTS = {
}

IMPORT_MODULES = ['fastcrc', 'fastcrc.crc16', 'fastcrc.crc32', 'fastcrc.crc64', 'fastcrc.crc8']
IMPORT_CHECK = r"(?<![\w.])(?:fastcrc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTCRC_HELP = [
    "# fastcrc - مكتبة fastcrc للغة APL",
]

_FASTCRC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastcrc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTCRC_CONSTS:
        return FASTCRC_CONSTS[word]
    if word in FASTCRC_FUNCS:
        return FASTCRC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTCRC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTCRC_TOKEN.sub(_fastcrc_replace, text)
