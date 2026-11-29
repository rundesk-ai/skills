// Letters that Unicode decomposition leaves alone, spelled out in ASCII.
const TABLE = { "ß": "ss", "æ": "ae", "Æ": "AE", "ø": "o", "Ø": "O", "ł": "l", "Ł": "L", "đ": "d", "Đ": "D" };

export function transliterate(text) {
  return text.replace(/[ßæÆøØłŁđĐ]/g, (c) => TABLE[c]);
}
