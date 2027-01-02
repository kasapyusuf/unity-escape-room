# Odadan kaçış · Escape room

**Oyun ve Uygulama Akademisi Game Jam · Unity 2021.3.45f2 · C#**

Yaklaşık üç dakikan var. Açılış mektubunu oku, odayı birinci şahıs bakış açısıyla araştır ve kasanın şifresi için üç İngilizce mantık sorusunun izini sür. Süre dolarsa başlangıç menüsüne dönersin.

## Unity ile açma

1. Depoyu indir. Unity Hub’da `Assets`, `Packages` ve `ProjectSettings` klasörlerini içeren kök dizini ekle.
2. Projeyi [kayıtlı Unity sürümü](ProjectSettings/ProjectVersion.txt) ile aç ve paketlerin yüklenmesini bekle.
3. [Start.unity](Assets/Scenes/Start.unity) sahnesini aç. Editörde **Play**, ardından oyun menüsünde **Start** düğmesine bas.

Bu arşiv projesi [CVE-2025-59489 için düzeltme içeren 2021.3.45f2 sürümünü](https://unity.com/releases/editor/whats-new/2021.3.45f2) hedefler. Sürüm dosyasını değiştirmek önceden derlenmiş oyunları güncellemez. Yeni dağıtımlar için [Unity güvenlik duyurularını](https://unity.com/security) kontrol et, desteklenen ve güncel bir sürümde yeniden derle ve oynanışı test et.

## Kontroller · Controls

| Tuş · Key | Türkçe | English |
| --- | --- | --- |
| W A S D / ↑ ← ↓ → | Hareket et | Move |
| Fare · Mouse | Etrafa bak | Look around |
| Sol Shift · Left Shift | Koş | Sprint |
| Boşluk · Space | Mektubu kapat / zıpla | Dismiss the letter / jump |
| Enter / Numpad Enter | Kasaya girdiğin şifreyi dene | Submit the safe code |
| Esc | İpucu veya kasa panelini kapat | Close a clue or safe panel |

Nesnelere yaklaşarak üç soruyu bul. İlk cevabı saat cinsinden düşün. Cevapları soru numarasına göre yan yana yazınca üç basamaklı şifreyi elde edersin.

Kasaya yaklaşınca giriş alanı açılır. Hareket ve kamera kontrolü durur, geri sayım devam eder. Şifreyi yazıp **Enter** tuşuna bas. Yanlış cevapta tekrar deneyebilir veya **Esc** ile odada dolaşmaya dönebilirsin.

## English

A first-person escape room built for the Oyun ve Uygulama Akademisi Game Jam. You have about three minutes to explore the room, find three logic puzzles and work out the safe combination. Walk up to objects to reveal clues. Running out of time returns you to the menu.

Add the repository root to Unity Hub, open it with **Unity 2021.3.45f2**, and wait for the initial import. Open [Start.unity](Assets/Scenes/Start.unity), press **Play**, then choose **Start**.

This archived project targets [the 2021.3 patch for CVE-2025-59489](https://unity.com/releases/editor/whats-new/2021.3.45f2). Changing the version file does not update existing binaries. Before distributing a build, review the [Unity advisories](https://unity.com/security), rebuild with a supported, up-to-date editor and test the game.

Answer the first question in hours. Put the three answers together in question order. Walk up to the safe, type the three digits and press **Enter**. The timer keeps running while movement and mouse look are suspended. A wrong code lets you retry. Press **Esc** to return to the room.

## Kaynaklar · Project guide

- [Sahne sırası · Scene order](ProjectSettings/EditorBuildSettings.asset) — Start → Room → GameOver
- [Süre · Countdown](Assets/Scripts/CountDown.cs)
- [Etkileşimler · Interactions](Assets/Scripts/MoveSoundManager.cs)
- [Şifre kontrolü · Safe code check](Assets/Scripts/Kasa.cs)
- [Ekip · Credits](Assets/Scenes/Start.unity) — **About Us**
- [Varlık kaynakları · Asset references](Assets%27%20Links.docx)


## Kontrol · Verification

Depo kökünde Python 3 ile `python3 tests/check_room.py` komutunu çalıştır. Bu kontrol sahne bağlantılarını ve kaynak kodundaki geçiş koşullarını inceler. Oynanışı doğrulamak için Unity’de aşağıdaki adımları uygula.

Run `python3 tests/check_room.py` from the repository root with Python 3. It checks scene references and source-level transition guards. Verify the following in Unity Play Mode.

| Deneme · Test | Beklenen davranış · Expected result |
| --- | --- |
| Kasaya yaslan ve bekle · Hold movement against the safe for 3 seconds | Giriş alanı açık kalır · The field stays open and the timer keeps counting down. |
| Yanlış şifre · Incorrect code + Enter | Alan temizlenir · The field clears and accepts a retry without a mouse click. |
| Esc | Panel kapanır · Mouse look and movement resume. Release the movement key before approaching again. |
| Doğru şifre · Correct code | Bitiş sahnesi açılır · Both Enter keys should reach GameOver, tested on separate runs. |
| Süre dolumu · Timeout with the safe open | Menü bir kez yüklenir · Start loads once with the cursor available. |
