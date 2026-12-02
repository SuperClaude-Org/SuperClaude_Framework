<div align="center">

# 🚀 SuperClaude Framework

[![Run in Smithery](https://smithery.ai/badge/skills/SuperClaude-Org)](https://smithery.ai/skills?ns=SuperClaude-Org&utm_source=github&utm_medium=badge)


### **Claude Code'u yapılandırılmış bir geliştirme platformuna dönüştürün**

<p align="center">
  <a href="https://github.com/hesreallyhim/awesome-claude-code/">
  <img src="https://awesome.re/mentioned-badge-flat.svg" alt="Awesome Claude Code listesinde">
  </a>
<a href="https://github.com/SuperClaude-Org/SuperGemini_Framework" target="_blank">
  <img src="https://img.shields.io/badge/Try-SuperGemini_Framework-blue" alt="SuperGemini Framework'ü deneyin"/>
</a>
<a href="https://github.com/SuperClaude-Org/SuperQwen_Framework" target="_blank">
  <img src="https://img.shields.io/badge/Try-SuperQwen_Framework-orange" alt="SuperQwen Framework'ü deneyin"/>
</a>
  <img src="https://img.shields.io/badge/version-4.3.1-blue" alt="Sürüm">
  <a href="https://github.com/SuperClaude-Org/SuperClaude_Framework/actions/workflows/test.yml">
    <img src="https://github.com/SuperClaude-Org/SuperClaude_Framework/actions/workflows/test.yml/badge.svg" alt="Testler">
  </a>
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="Lisans">
  <img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PR'larınızı bekliyoruz">
</p>

<p align="center">
  <a href="https://superclaude.netlify.app/">
    <img src="https://img.shields.io/badge/🌐_Web_Sitesi-blue" alt="Web sitesi">
  </a>
  <a href="https://pypi.org/project/superclaude/">
    <img src="https://img.shields.io/pypi/v/SuperClaude.svg?" alt="PyPI">
  </a>
  <a href="https://pepy.tech/projects/superclaude">
    <img src="https://static.pepy.tech/personalized-badge/superclaude?period=total&units=INTERNATIONAL_SYSTEM&left_color=BLACK&right_color=GREEN&left_text=downloads" alt="PyPI istatistikleri">
  </a>
  <a href="https://www.npmjs.com/package/@bifrost_inc/superclaude">
    <img src="https://img.shields.io/npm/v/@bifrost_inc/superclaude.svg" alt="npm">
  </a>
</p>

<p align="center">
  <a href="README.md">
    <img src="https://img.shields.io/badge/🇺🇸_English-blue" alt="English">
  </a>
  <a href="README-zh.md">
    <img src="https://img.shields.io/badge/🇨🇳_中文-red" alt="中文">
  </a>
  <a href="README-ja.md">
    <img src="https://img.shields.io/badge/🇯🇵_日本語-green" alt="日本語">
  </a>
  <a href="README-tr.md">
    <img src="https://img.shields.io/badge/🇹🇷_Türkçe-red" alt="Türkçe">
  </a>
</p>

<p align="center">
  <a href="#-hızlı-kurulum">Hızlı Başlangıç</a> •
  <a href="#-projeyi-destekleyin">Destek</a> •
  <a href="#-v41-ile-gelen-yenilikler">Özellikler</a> •
  <a href="#-belgeler">Belgeler</a> •
  <a href="#-katkıda-bulunma">Katkıda Bulunma</a>
</p>

</div>

---

<div align="center">

## 📊 **Framework İstatistikleri**

| **Komutlar** | **Ajanlar** | **Modlar** | **MCP Sunucuları** |
|:------------:|:----------:|:---------:|:---------------:|
| **30** | **20** | **7** | **8** |
| Slash komutları | Uzman yapay zekâ | Davranış | Entegrasyonlar |

Beyin fırtınasından dağıtıma kadar geliştirme yaşam döngüsünün tamamını kapsayan 30 slash komutu.

</div>

---

<div align="center">

## 🎯 **Genel Bakış**

SuperClaude, davranış talimatları ekleyerek ve bileşenleri birlikte yöneterek Claude Code'u yapılandırılmış bir geliştirme platformuna dönüştüren bir **meta-programlama yapılandırma framework'üdür**. Güçlü araçlar ve akıllı ajanlarla sistemli iş akışı otomasyonu sağlar.


## Sorumluluk Reddi

Bu projenin Anthropic ile bir bağlantısı yoktur ve proje Anthropic tarafından desteklenmemektedir.
Claude Code, [Anthropic](https://www.anthropic.com/) tarafından geliştirilen ve bakımı yapılan bir üründür.

## 📖 **Geliştiriciler ve Katkıda Bulunanlar İçin**

**SuperClaude Framework ile çalışırken gereken temel belgeler:**

| Belge | Amaç | Ne Zaman Okunmalı |
|----------|---------|--------------|
| **[PLANNING.md](PLANNING.md)** | Mimari, tasarım ilkeleri, kesin kurallar | Oturum başında, geliştirmeye başlamadan önce |
| **[TASK.md](TASK.md)** | Güncel görevler, öncelikler, bekleyen işler | Her gün, çalışmaya başlamadan önce |
| **[KNOWLEDGE.md](KNOWLEDGE.md)** | Birikmiş bilgiler, en iyi uygulamalar, sorun giderme | Sorunla karşılaşınca, kalıpları öğrenirken |
| **[CONTRIBUTING.md](CONTRIBUTING.md)** | Katkı kuralları, iş akışı | PR göndermeden önce |
| **[Komut Referansı](docs/user-guide/commands.md)** | 30 `/sc:*` komutunun tamamı için söz dizimi, örnekler, iş akışları ve karar rehberleri | SuperClaude'u öğrenirken, doğru komutu seçerken |

> **💡 İpucu**: Claude Code, proje standartlarına uygun, tutarlı ve yüksek kaliteli bir geliştirme için bu dosyaları oturum başında okur.
>
> **📚 SuperClaude'da yeni misiniz?** [Komut Referansı](docs/user-guide/commands.md) ile başlayın. Hangi komutu ne zaman kullanacağınızı anlamanıza yardımcı olan görsel karar ağaçları, ayrıntılı komut karşılaştırmaları ve iş akışı örnekleri içerir.

## ⚡ **Hızlı Kurulum**

> **ÖNEMLİ**: Eski belgelerde anlatılan TypeScript plugin sistemi
> henüz kullanıma sunulmadı (v5.0 için planlanıyor). Güncel kurulum için
> lütfen v4.x'e ait aşağıdaki adımları izleyin.

### **Güncel Kararlı Sürüm (v4.3.1)**

SuperClaude şu anda slash komutlarını kullanır.

**Seçenek 1: pipx (Önerilen)**
```bash
# PyPI'dan kurun
pipx install superclaude

# Komutları kurun (30 slash komutunun tamamını kurar)
superclaude install

# MCP sunucularını kurun (isteğe bağlı, ek yetenekler için)
superclaude mcp --list         # Kullanılabilir MCP sunucularını listeler
superclaude mcp                # Etkileşimli kurulum
superclaude mcp --servers tavily --servers context7  # Belirli sunucuları kurar

# Kurulumu doğrulayın
superclaude install --list
superclaude doctor
```

Kurulumdan sonra, aşağıdakiler dahil 30 komutu kullanmak için Claude Code'u yeniden başlatın:
- `/sc:research` - Derin web araştırması (Tavily MCP ile güçlendirilmiş)
- `/sc:brainstorm` - Yapılandırılmış beyin fırtınası
- `/sc:implement` - Kod geliştirme
- `/sc:test` - Test iş akışları
- `/sc:pm` - Proje yönetimi
- `/sc` - Kullanılabilir 30 komutun tamamını gösterir

**Seçenek 2: Git üzerinden doğrudan kurulum**
```bash
# Depoyu klonlayın
git clone https://github.com/SuperClaude-Org/SuperClaude_Framework.git
cd SuperClaude_Framework

# Kurulum betiğini çalıştırın
./install.sh
```

### **v5.0 ile Gelecekler (Geliştiriliyor)**

Yeni bir TypeScript plugin sistemi üzerinde çalışıyoruz (ayrıntılar için [#419](https://github.com/SuperClaude-Org/SuperClaude_Framework/issues/419) numaralı issue'ya bakın). Yayımlandığında kurulum şu kadar kolay olacak:

```bash
# Bu özellik henüz kullanılamıyor
/plugin marketplace add SuperClaude-Org/superclaude-plugin-marketplace
/plugin install superclaude
```

**Durum**: Geliştiriliyor. Yayın tarihi belirlenmedi.

### **Daha Yüksek Performans (İsteğe Bağlı MCP'ler)**

**2-3 kat daha hızlı** çalışma ve **%30-50 daha az token** için isteğe bağlı olarak MCP sunucularını kurun:

```bash
# Daha yüksek performans için isteğe bağlı MCP sunucuları (airis-mcp-gateway üzerinden):
# - Serena: Kodu anlama (2-3 kat daha hızlı)
# - Sequential: Token tasarruflu akıl yürütme (%30-50 daha az token)
# - Tavily: Deep Research için web araması
# - Context7: Resmî belgelerde arama
# - Mindbase: Tüm konuşmalarda anlamsal arama (isteğe bağlı geliştirme)

# Not: Hatalardan öğrenme, yerleşik ReflexionMemory ile sağlanır (kurulum gerekmez)
# Mindbase anlamsal aramayı geliştirir ("recommended" profilini gerektirir)
# MCP sunucularını kurmak için: https://github.com/agiletec-inc/airis-mcp-gateway
# Ayrıntılar için docs/mcp/mcp-integration-policy.md dosyasına bakın
```

**Performans Karşılaştırması:**
- **MCP'ler olmadan**: Tüm işlevler çalışır, standart performans ✅
- **MCP'lerle**: 2-3 kat daha hızlı, %30-50 daha az token ⚡

</div>

---

<div align="center">

## 💖 **Projeyi Destekleyin**

> Açık konuşalım: SuperClaude'un bakımı zaman ve kaynak istiyor.
> 
> *Yalnızca test için kullanılan Claude Max aboneliği ayda 100 dolar; belgelere, hata düzeltmelerine ve özellik geliştirmeye harcanan saatler buna dahil değil.*
> *SuperClaude günlük işlerinizde size fayda sağlıyorsa projeyi desteklemeyi düşünebilirsiniz.*
> *Birkaç dolar bile temel giderleri karşılamaya yardımcı olur ve geliştirmenin sürmesini sağlar.*
> 
> İster kod, ister geri bildirim, ister maddi destek olsun, her katkı değerlidir. Bu topluluğun parçası olduğunuz için teşekkürler! 🙏

<table>
<tr>
<td align="center" width="33%">
  
### ☕ **Ko-fi**
[![Ko-fi](https://img.shields.io/badge/Support_on-Ko--fi-ff5e5b?logo=ko-fi)](https://ko-fi.com/superclaude)

*Tek seferlik katkı*

</td>
<td align="center" width="33%">

### 🎯 **Patreon**
[![Patreon](https://img.shields.io/badge/Become_a-Patron-f96854?logo=patreon)](https://patreon.com/superclaude)

*Aylık destek*

</td>
<td align="center" width="33%">

### 💜 **GitHub**
[![GitHub Sponsors](https://img.shields.io/badge/GitHub-Sponsor-30363D?logo=github-sponsors)](https://github.com/sponsors/SuperClaude-Org)

*Esnek destek seviyeleri*

</td>
</tr>
</table>

### **Desteğiniz Neleri Sağlar:**

| Kalem | Maliyet/Etki |
|------|-------------|
| 🔬 **Claude Max Testleri** | Doğrulama ve test için ayda 100 dolar |
| ⚡ **Özellik Geliştirme** | Yeni yetenekler ve iyileştirmeler |
| 📚 **Belgeler** | Kapsamlı rehberler ve örnekler |
| 🤝 **Topluluk Desteği** | Issue'lara hızlı yanıt ve yardım |
| 🔧 **MCP Entegrasyonu** | Yeni sunucu bağlantılarının test edilmesi |
| 🌐 **Altyapı** | Barındırma ve dağıtım giderleri |

> **Not:** Kendinizi zorunlu hissetmeyin; framework her durumda açık kaynak kalacak. İnsanların onu kullandığını ve beğendiğini bilmek bile motive edici. Kod ya da belge katkısı yapmak veya projeyi başkalarına duyurmak da yardımcı olur! 🙏

</div>

---

<div align="center">

## 🎉 **v4.1 ile Gelen Yenilikler**

> *4.1 sürümü slash komutu mimarisini kararlı hâle getirmeye, ajanların yeteneklerini artırmaya ve belgeleri iyileştirmeye odaklanır.*

<table>
<tr>
<td width="50%">

### 🤖 **Daha Akıllı Ajan Sistemi**
Alan uzmanlığına sahip **20 uzman ajan**:
- PM Agent, sistemli belgelemeyle sürekli öğrenmeyi sağlar
- Deep Research ajanı otonom web araştırması yapar
- Güvenlik mühendisi gerçek güvenlik açıklarını yakalar
- Frontend mimarı arayüz kalıplarını bilir
- Bağlama göre otomatik koordinasyon
- İhtiyaç anında alana özel uzmanlık

</td>
<td width="50%">

### ⚡ **İyileştirilmiş Performans**
**Daha küçük framework, daha büyük projeler:**
- Framework'ün kapladığı alan azaltıldı
- Kodunuza daha fazla bağlam kalır
- Daha uzun konuşmalar yapılabilir
- Karmaşık işlemler yürütülebilir

</td>
</tr>
<tr>
<td width="50%">

### 🔧 **MCP Sunucusu Entegrasyonu**
Kolay CLI kurulumuyla **8 güçlü sunucu**:

```bash
# Kullanılabilir MCP sunucularını listeleyin
superclaude mcp --list

# Belirli sunucuları kurun
superclaude mcp --servers tavily context7

# Etkileşimli kurulum
superclaude mcp
```

**Kullanılabilir sunucular:**
- **Tavily** → Birincil web araması (Deep Research)
- **Context7** → Resmî belgelerde arama
- **Sequential-Thinking** → Çok adımlı akıl yürütme
- **Serena** → Oturum kalıcılığı ve bellek
- **Playwright** → Tarayıcılar arası otomasyon
- **Magic** → Arayüz bileşeni üretimi
- **Morphllm-Fast-Apply** → Bağlama duyarlı kod değişiklikleri
- **Chrome DevTools** → Performans analizi
- **deja-vu** → Diskteki geçmiş ajan oturumlarında arama

</td>
<td width="50%">

### 🎯 **Davranış Modları**
Farklı bağlamlar için **7 uyarlanabilir mod**:
- **Brainstorming** → Doğru soruları sorar
- **Business Panel** → Çok uzmanlı stratejik analiz
- **Deep Research** → Otonom web araştırması
- **Orchestration** → Araçların verimli koordinasyonu
- **Token-Efficiency** → %30-50 bağlam tasarrufu
- **Task Management** → Sistemli düzenleme
- **Introspection** → Üstbilişsel analiz

</td>
</tr>
<tr>
<td width="50%">

### 📚 **Yenilenen Belgeler**
Geliştiriciler için **baştan yazıldı**:
- Gerçek örnekler ve kullanım senaryoları
- Sık yapılan hatalar belgelendi
- Pratik iş akışları eklendi
- Daha iyi gezinme yapısı

</td>
<td width="50%">

### 🧪 **Artırılmış Kararlılık**
**Güvenilirliğe odaklanıldı:**
- Temel komutlarda hata düzeltmeleri
- Daha geniş test kapsamı
- Daha sağlam hata yönetimi
- CI/CD hattında iyileştirmeler

</td>
</tr>
</table>

</div>

---

<div align="center">

## 🔬 **Deep Research (Derin Araştırma) Yetenekleri**

### **DR Agent Mimarisiyle Uyumlu Otonom Web Araştırması**

SuperClaude v4.2; otonom, uyarlanabilir ve akıllı web araştırması sağlayan kapsamlı Deep Research yeteneklerini sunar.

<table>
<tr>
<td width="50%">

### 🎯 **Uyarlanabilir Planlama**
**Üç akıllı strateji:**
- **Planning-Only**: Net sorgularda doğrudan yürütme
- **Intent-Planning**: Belirsiz isteklerde netleştirme
- **Unified**: Planı birlikte geliştirme (varsayılan)

</td>
<td width="50%">

### 🔄 **Çok Adımlı Akıl Yürütme**
**En fazla 5 yinelemeli arama:**
- Varlık genişletme (Makale → Yazarlar → Eserler)
- Kavram derinleştirme (Konu → Ayrıntılar → Örnekler)
- Zaman içinde ilerleme (Güncel → Geçmiş)
- Nedensellik zincirleri (Sonuç → Neden → Önleme)

</td>
</tr>
<tr>
<td width="50%">

### 📊 **Kalite Puanlaması**
**Güven düzeyine dayalı doğrulama:**
- Kaynak güvenilirliği değerlendirmesi (0.0-1.0)
- Kapsam bütünlüğü takibi
- Sentez tutarlılığı değerlendirmesi
- Alt sınır: 0.6, Hedef: 0.8

</td>
<td width="50%">

### 🧠 **Vaka Temelli Öğrenme**
**Oturumlar arası zekâ:**
- Kalıpları tanıma ve yeniden kullanma
- Zamanla strateji iyileştirme
- Başarılı sorgu ifadelerini kaydetme
- Performans gelişimini takip etme

</td>
</tr>
</table>

### **Araştırma Komutunun Kullanımı**

```bash
# Otomatik derinlikle temel araştırma
/research "2024'teki en yeni yapay zekâ gelişmeleri"

# Derinliği belirlenmiş araştırma (TypeScript'teki seçeneklerle)
/research "kuantum hesaplamadaki atılımlar"  # depth: exhaustive

# Belirli bir strateji seçme
/research "pazar analizi"  # strategy: planning-only

# Alan adına göre filtrelenmiş araştırma (Tavily MCP entegrasyonu)
/research "React kalıpları"  # domains: reactjs.org,github.com
```

### **Araştırma Derinliği Seviyeleri**

| Derinlik | Kaynak | Adım | Süre | Ne İçin Uygun |
|:-----:|:-------:|:----:|:----:|----------|
| **Quick** | 5-10 | 1 | ~2 dk | Hızlı bilgiler, basit sorgular |
| **Standard** | 10-20 | 3 | ~5 dk | Genel araştırma (varsayılan) |
| **Deep** | 20-40 | 4 | ~8 dk | Kapsamlı analiz |
| **Exhaustive** | 40+ | 5 | ~10 dk | Akademik düzeyde araştırma |

### **Bütünleşik Araç Orkestrasyonu**

Deep Research sistemi birden fazla aracı akıllıca koordine eder:
- **Tavily MCP**: Birincil web araması ve keşif
- **Playwright MCP**: Karmaşık içerik çıkarma
- **Sequential MCP**: Çok adımlı akıl yürütme ve sentez
- **Serena MCP**: Bellek ve öğrenilenlerin kalıcılığı
- **Context7 MCP**: Teknik belgelerde arama

</div>

---

<div align="center">

## 📚 **Belgeler**

### **Eksiksiz SuperClaude Rehberi**

<table>
<tr>
<th align="center">🚀 Başlarken</th>
<th align="center">📖 Kullanıcı Rehberleri</th>
<th align="center">🛠️ Geliştirici Kaynakları</th>
<th align="center">📋 Referans</th>
</tr>
<tr>
<td valign="top">

- 📝 [**Hızlı Başlangıç Rehberi**](docs/getting-started/quick-start.md)  
  *Hemen kullanmaya başlayın*

- 💾 [**Kurulum Rehberi**](docs/getting-started/installation.md)  
  *Ayrıntılı kurulum talimatları*

</td>
<td valign="top">

- 🎯 [**Slash Komutları**](docs/reference/commands-list.md)  
  *Kategorilere göre 30 komutun tamamı*

- 🤖 [**Ajan Rehberi**](docs/user-guide/agents.md)  
  *20 uzman ajan*

- 🎨 [**Davranış Modları**](docs/user-guide/modes.md)  
  *7 uyarlanabilir mod*

- 🚩 [**Bayrak (Flag) Rehberi**](docs/user-guide/flags.md)  
  *Davranışları kontrol edin*

- 🔧 [**MCP Sunucuları**](docs/user-guide/mcp-servers.md)  
  *8 sunucu entegrasyonu*

- 💼 [**Oturum Yönetimi**](docs/user-guide/session-management.md)  
  *Durumu kaydedin ve geri yükleyin*

</td>
<td valign="top">

- 🏗️ [**Teknik Mimari**](docs/developer-guide/technical-architecture.md)  
  *Sistem tasarımının ayrıntıları*

- 💻 [**Kod Katkısı**](docs/developer-guide/contributing-code.md)  
  *Geliştirme iş akışı*

- 🧪 [**Test ve Hata Ayıklama**](docs/developer-guide/testing-debugging.md)  
  *Kalite güvencesi*

</td>
<td valign="top">

- 📓 [**Örnek Tarifler**](docs/reference/examples-cookbook.md)  
  *Gerçek hayattan tarifler*

- 🔍 [**Sorun Giderme**](docs/reference/troubleshooting.md)  
  *Sık karşılaşılan sorunlar ve çözümleri*

</td>
</tr>
</table>

</div>

---

<div align="center">

## 🤝 **Katkıda Bulunma**

### **SuperClaude Topluluğuna Katılın**

Her türlü katkıya açığız! Şu alanlarda yardımcı olabilirsiniz:

| Öncelik | Alan | Açıklama |
|:--------:|------|-------------|
| 📝 **Yüksek** | Belgeler | Rehberleri iyileştirme, örnek ekleme, yazım hatalarını düzeltme |
| 🔧 **Yüksek** | MCP Entegrasyonu | Sunucu yapılandırmaları ekleme, entegrasyonları test etme |
| 🎯 **Orta** | İş Akışları | Komut kalıpları ve tarifleri oluşturma |
| 🧪 **Orta** | Test | Test ekleme, özellikleri doğrulama |
| 🌐 **Düşük** | i18n | Belgeleri başka dillere çevirme |

<p align="center">
  <a href="CONTRIBUTING.md">
    <img src="https://img.shields.io/badge/📖_Katkı_Rehberini-Okuyun-blue" alt="Katkı Rehberi">
  </a>
  <a href="https://github.com/SuperClaude-Org/SuperClaude_Framework/graphs/contributors">
    <img src="https://img.shields.io/badge/👥_Katkıda_Bulunanları-Görün-green" alt="Katkıda Bulunanlar">
  </a>
</p>

</div>

---

<div align="center">

## ⚖️ **Lisans**

Bu proje **MIT Lisansı** ile lisanslanmıştır. Ayrıntılar için [LICENSE](LICENSE) dosyasına bakın.

<p align="center">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg?" alt="MIT Lisansı">
</p>

</div>

---

<div align="center">

## ⭐ **Yıldız Geçmişi**

<a href="https://star-history.dera.page/#SuperClaude-Org/SuperClaude_Framework&Timeline">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://star-history.dera.page/svg?repos=SuperClaude-Org/SuperClaude_Framework&type=Timeline&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://star-history.dera.page/svg?repos=SuperClaude-Org/SuperClaude_Framework&type=Timeline" />
   <img alt="Yıldız Geçmişi Grafiği" src="https://star-history.dera.page/svg?repos=SuperClaude-Org/SuperClaude_Framework&type=Timeline" />
 </picture>
</a>


</div>

---

<div align="center">

### **🚀 SuperClaude topluluğu tarafından tutkuyla geliştirildi**

<p align="center">
  <sub>Sınırları zorlayan geliştiriciler için ❤️ ile yapıldı</sub>
</p>

<p align="center">
  <a href="#-superclaude-framework">Başa Dön ↑</a>
</p>

</div>

---

## 📋 **30 Komutun Tamamı**

<details>
<summary><b>Tüm komut listesini görmek için tıklayın</b></summary>

### 🧠 Planlama ve Tasarım (4)
- `/brainstorm` - Yapılandırılmış beyin fırtınası
- `/design` - Sistem mimarisi
- `/estimate` - Süre/efor tahmini
- `/spec-panel` - Spesifikasyon (gereksinim) analizi

### 💻 Geliştirme (5)
- `/implement` - Kod geliştirme
- `/build` - Derleme iş akışları
- `/improve` - Kod iyileştirmeleri
- `/cleanup` - Yeniden düzenleme (refactoring)
- `/explain` - Kod açıklama

### 🧪 Test ve Kalite (4)
- `/test` - Test oluşturma
- `/analyze` - Kod analizi
- `/troubleshoot` - Hata ayıklama
- `/reflect` - Geriye dönük değerlendirme

### 📚 Belgeler (2)
- `/document` - Belge oluşturma
- `/help` - Komut yardımı

### 🔧 Sürüm Kontrolü (1)
- `/git` - Git işlemleri

### 📊 Proje Yönetimi (3)
- `/pm` - Proje yönetimi
- `/task` - Görev takibi
- `/workflow` - İş akışı otomasyonu

### 🔍 Araştırma ve Analiz (2)
- `/research` - Derin web araştırması
- `/business-panel` - İş analizi

### 🎯 Yardımcı Araçlar (9)
- `/agent` - Yapay zekâ ajanları
- `/index-repo` - Depo indeksleme
- `/index` - İndeksleme için kısa ad
- `/recommend` - Komut önerileri
- `/select-tool` - Araç seçimi
- `/spawn` - Paralel görevler
- `/load` - Oturum yükleme
- `/save` - Oturum kaydetme
- `/sc` - Tüm komutları gösterir

[**📖 Ayrıntılı Komut Referansını Görüntüleyin →**](docs/reference/commands-list.md)

</details>
