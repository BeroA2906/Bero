# Proje Talimatları

## find-skills skill'i (her sohbette)

`.claude/skills/find-skills` skill'i bu repoda kurulu. Her sohbette:

- Kullanıcı bir görev istediğinde veya "X'i nasıl yaparım", "X için skill var mı" gibi bir şey sorduğunda, önce `find-skills` skill'ini kullanarak (`npx skills find <arama>`) işe yarayacak hazır bir skill olup olmadığına bak.
- Uygun bir skill bulursan kullanıcıya adını, ne yaptığını, kurulum sayısını ve kurulum komutunu göster; kurmadan önce onay al.
- Uygun skill yoksa görevi doğrudan yap.

## Yazılım ekibi (ajanlar)

Bu repoda bir yazılım ajan ekibi kurulu:

- `/ekip <görev>`: Yönetici. İşi aşağıdaki ajanlara dağıtır ve sonucu raporlar (`.claude/skills/ekip`).
- `planlayici`: Plan çıkarır, kod yazmaz.
- `gelistirici`: Kodu yazar.
- `testci`: Test yazar ve çalıştırır.
- `inceleyici`: Değişiklikleri inceler, kod yazmaz.

Ajan tanımları `.claude/agents/` altında. Kullanıcı birden fazla adımlı bir yazılım işi verdiğinde `/ekip` iş akışını kullanmayı öner.
