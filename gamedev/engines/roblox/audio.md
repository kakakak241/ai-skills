# Звук и музыка

Sound/SoundGroup для простого playback и микширования; модульные AudioPlayer, AudioEmitter, AudioListener, AudioDeviceOutput и Wire — для сложного аудиографа. Проверить требования Audio API и доступность конкретных функций.

- Слои Music, UI, SFX, Ambience; независимые volume sliders и master mute. 2D UI/музыка отдельно от 3D emitters. Настроить rolloff/attenuation, дистанцию и громкость, проверить headphones/mobile speakers.
- Для карточной игры события pick/buy/deny/attack/impact/death/victory; для физической — материал, скорость удара, cooldown и ограничение одновременно звучащих голосов. Не запускать один звук на каждое касание сотен частиц.
- Короткие вариации и ограниченный random pitch/gain для повторяющихся действий. Лупы без щелчков, crossfade музыки между фазами, не перезапускать трек при обновлении HUD.
- Сначала лицензия и исходники, затем загрузка audio asset, owner/group permissions и модерация. Не использовать чужую музыку без разрешения. Проверить аудио в реальной игре от лица обычного игрока.
- Клиент воспроизводит косметику по подтвержденным событиям; звук не определяет результат игровой логики.

Источники: [Sound](https://create.roblox.com/docs/sound), [Audio objects](https://create.roblox.com/docs/audio/objects), [Importer](https://create.roblox.com/docs/studio/importer), [общий аудиопроцесс](../../../audio/game-audio-workflow.md).
