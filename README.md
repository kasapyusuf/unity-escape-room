# Odadan kaçış · Escape room

**Oyun ve Uygulama Akademisi Game Jam · Unity 2021.3.15f1 · C#**

Yaklaşık üç dakikan var. Açılış mektubunu oku, odayı birinci şahıs bakış açısıyla araştır ve kasanın şifresi için üç İngilizce mantık sorusunun izini sür. Süre dolarsa başlangıç menüsüne dönersin.

## Unity ile açma

1. Depoyu indir. Unity Hub’da `Assets`, `Packages` ve `ProjectSettings` klasörlerini içeren kök dizini ekle.
2. Projeyi [kayıtlı Unity sürümü](ProjectSettings/ProjectVersion.txt) ile aç ve paketlerin yüklenmesini bekle.
3. [Start.unity](Assets/Scenes/Start.unity) sahnesini aç. Editörde **Play**, ardından oyun menüsünde **Start** düğmesine bas.

## Kontroller · Controls

| Tuş · Key | Türkçe | English |
| --- | --- | --- |
| W A S D / ↑ ← ↓ → | Hareket et | Move |
| Fare · Mouse | Etrafa bak | Look around |
| Sol Shift · Left Shift | Koş | Sprint |
| Boşluk · Space | Mektubu kapat / zıpla | Dismiss the letter / jump |
| Esc | İpucu veya kasa panelini kapat | Close a clue or safe panel |

İpuçlarını görmek için nesnelere doğru yürü. Bu prototipte kasaya temas ettiğinde şifre girilmeden de iki saniye sonra bitiş sahnesi açılabiliyor.

## English

A first-person escape room built for the Oyun ve Uygulama Akademisi Game Jam. You have about three minutes to explore the room, find three logic puzzles and work out the safe combination. Walk up to objects to reveal clues. Running out of time returns you to the menu.

Add the repository root to Unity Hub, open it with **Unity 2021.3.15f1**, and wait for the initial import. Open [Start.unity](Assets/Scenes/Start.unity), press **Play**, then choose **Start**. In this prototype, touching the safe can trigger the ending after two seconds even without a code.

## Kaynaklar · Project guide

- [Sahne sırası · Scene order](ProjectSettings/EditorBuildSettings.asset) — Start → Room → GameOver
- [Süre · Countdown](Assets/Scripts/CountDown.cs)
- [Etkileşimler · Interactions](Assets/Scripts/MoveSoundManager.cs)
- [Şifre kontrolü · Safe code check](Assets/Scripts/Kasa.cs)
- [Ekip · Credits](Assets/Scenes/Start.unity) — **About Us**
- [Varlık kaynakları · Asset references](Assets%27%20Links.docx)
