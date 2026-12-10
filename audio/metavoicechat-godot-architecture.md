# MetaVoiceChat 4.3 → Godot 4: техническая декомпозиция и спецификация порта

**Дата:** 10.12.2026. **Цель:** независимый от Unity голосовой модуль для Steam-only 3D PvE, 1–6 игроков, listen server. **Статус:** статический анализ исходников и проектная спецификация, не готовый плагин и не результат аудиобенчмарка. Код Unity не скопирован.

## 0. Решение и границы

- Godot 4 stable, GDScript для gameplay/UI, C++ GDExtension для аудио-DSP и, при необходимости, собственного AudioStreamPlayback; Rust NetEQ в виде собственной безопасной обёртки либо внутри native модуля. Альтернатива для быстрого эксперимента — Godot .NET + Concentus. Не менять движок всего проекта ради voice chat.
- Netfox может заниматься игровой репликацией, но голос не должен зависеть от rollback, игровых тиков или prediction. Steam MultiplayerPeer/Steam Networking Sockets через GodotSteam — транспорт, не кодек и не голосовой сервер. ENet — локальные тесты.
- Воспроизвести функции, профили задержки и качество MetaVoiceChat, а не совместимость с Unity-протоколом или бинарную идентичность звука. Порт 1:1 по поведению проверяется сравнительным тестом. Steam Voice — альтернативный capture/codec, не использовать одновременно с выбранным Opus pipeline.
- Игра не должна требовать отдельного hosted voice service. Хост маршрутизирует голос; SDR при подтверждённой доступности передаёт трафик, но не микширует речь.

### Статусы утверждений

**REF** — обнаружено в закреплённом исходнике; **DESIGN** — предлагаемый порт/улучшение; **TEST** — требует практической проверки. Основной репозиторий: [MetaVoiceChat @ 4aa1feb](https://github.com/Metater/MetaVoiceChat/tree/4aa1feb2db10eb7f8028261674f54c0268056c7d). Native wrapper: [meta-voice-chat-neteq @ cf2b7e8](https://github.com/Metater/meta-voice-chat-neteq/tree/cf2b7e80b12c41374a1eee2bea2059d65a9258a9). CHANGELOG называет версию 4.3 от 28.08.2026. Это снимок main, не проверка соответствия бинарнику релиза.

## 1. Лицензии и зависимости

| Компонент | REF | Действие при порте |
|---|---|---|
| MetaVoiceChat | MIT, copyright Connor Myers 2026 | При копировании/модификации существенных частей сохранить copyright и полный license notice |
| Concentus | В дереве 2.2.2, DLL и отдельный LICENSE | Сверить условия именно этой поставки; в native варианте предпочтителен libopus, если тесты пройдут |
| NetEQ wrapper | Отдельный Rust cdylib, Cargo.lock закрепляет neteq 0.7.1 | В просмотренном дереве отдельный LICENSE не обнаружен. Не считать wrapper автоматически MIT: написать свою ABI-обёртку или получить разрешение |
| neteq 0.7.1 | NetEQ-inspired Rust crate, ранняя версия | Проверить лицензию crate и transitive dependencies перед распространением, закрепить Cargo.lock |
| RNNoise | Опциональный Unity filter использует RNNoise4Unity | Брать upstream RNNoise/совместимый binding, проверять лицензию кода и моделей |
| Steam SDK / GodotSteam / netfox | Независимые продукты | Проверить актуальные условия и платформы отдельно |

Составить THIRD_PARTY_NOTICES.md, SBOM и список источников нативных DLL/SO. Не переносить FishNet: его лицензия отличается, интеграция Godot не требует его исходного кода. Не переносить Unity assemblies, `.meta`, prefab и Unity AudioSource.

## 2. Карта подсистем исходного проекта

| Файл / группа | REF: ответственность | DESIGN: эквивалент Godot |
|---|---|---|
| MetaVc.cs | Координация локального input/encoder, remote decoder, mute/deafen, echo, jitter, speaking | VoiceSession + VoicePeerStream |
| VcConfig.cs | Формат аудио, Opus, вычисляемые frame settings | VoiceConfig Resource + session format |
| Input/Mic/VcMic.cs | Циклический микрофонный клип, абсолютный read cursor | MicCapture + CaptureFifo |
| Input/Mic/VcMicAudioInput.cs | Запуск, выбор микрофона, повторное подключение | VoiceDeviceManager |
| Input/VcAudioInput.cs, VcInputFilter.cs | События фреймов, цепочка фильтров | InputFilterPipeline |
| rnnoise/RnnoiseVcInputFilter.cs | Denoise блоками 480 samples | NoiseSuppressor native |
| Opus/VcEncoder.cs, VcDecoder.cs | Stateful codec, reusable buffers | VoiceEncoder / VoiceDecoder |
| NetProviders/INetProvider.cs | Минимальная абстракция relay и локального deafen | IVoiceTransport + отдельный VoicePreferences |
| NetProviders/FishNet/* | Ненадёжная доставка, relay, frame metadata | GodotVoiceTransport, SteamVoiceTransport |
| NetProviders/Mirror, NGO, Netick, PurrNet, Riptide | Альтернативные адаптеры | Не нужны для MVP; контракт позволяет новые реализации |
| Output/VcAudioOutput.cs, VcOutputFilter.cs | Приём PCM и цепочки эффектов | OutputFilterPipeline |
| Output/VcJitter.cs | RMS jitter, старый расчёт target latency | Legacy reference/diagnostics |
| Output/AudioSource/* | Старый циклический playback + коррекция pitch | Только эталон для A/B, не основной порт |
| Output/OnAudioFilterReadVcOutput/* | Новый output: очередь PCM, NetEQ, resampler, FIFO, audio callback | NativeVoicePlayout + VoiceStreamPlayback |
| NetEQ/NetEqInterop.cs | Native C ABI | Godot native bridge |
| Output/Multicast/* | PCM в несколько outputs | Fan-out для раций/эффектов, только при необходимости |
| Utils/* | Pooling, codec timing, resampling, native arrays, devices | Memory pools, metrics, resampler, device events |
| Tests/Editor/* | Тесты ABI и playout | Native unit tests + Godot integration/audio regression |

## 3. Потоки данных

```mermaid
flowchart LR
  Mic[Microphone] --> Capture[Capture FIFO / sample clock]
  Capture --> Mix[Mono + 48 kHz resample]
  Mix --> Filter[Input filters / optional RNNoise]
  Filter --> Gate[PTT / mute / gate]
  Gate --> Enc[Stateful Opus encoder]
  Enc --> Tx[Voice packet / sequence / timestamp]
  Tx --> Host[Listen host: validation and relay]
  Host --> Rx[Remote stream demux]
  Rx --> Dec[Stateful Opus decoder]
  Dec --> Q[Bounded PCM ingress queue]
  Q --> J[NetEQ adaptive playout]
  J --> FIFO[Resampler / PCM FIFO]
  FIFO --> Player[AudioStreamPlayer3D]
  Player --> Listener[Godot audio mix + output device]
```

REF: новый путь **декодирует Opus до NetEQ**. NetEQ wrapper получает float PCM, не Opus. Это важно: нельзя механически заменить его Opus-aware jitter buffer и утверждать 1:1. DESIGN: сначала воспроизвести PCM-путь, затем проверить альтернативу с упорядочиванием encoded packets до stateful decode и PLC/FEC на пропусках. Для новой реализации этот порядок часто более безопасен; сравнить качество при reorder/loss, не выдавать его за поведение оригинала.

## 4. Аудиоформат и параметры 4.3

| Параметр | REF | Рекомендация для первого порта |
|---|---|---|
| Частота сети | 48 000 Hz | 48 kHz |
| Каналы | mono | mono |
| PCM | float; codec LSB depth hint 16 | float внутри; не передавать PCM по сети |
| Пакет | 10 / 20 / 40 ms; default 20 | 20 ms, 960 samples |
| Frames/s | 100 / 50 / 25 | 50 |
| Opus application | VOIP | VOIP |
| Bandwidth / mode | FULLBAND / AUTO | Те же |
| Signal hint | voice | voice |
| Complexity | 6 из 10 | 6, затем профилировать |
| Bitrate | явно не задан в VcEncoder | Для повторения оставить codec default; отдельно профиль 24–32 kbps VBR как эксперимент |
| DTX / in-band FEC | не включены явно; FEC закомментирован | Не заявлять их включёнными; optional test позже |
| Максимум encoded packet | min(transport payload budget, 1275) | Ограничить и заголовок, и весь wire packet по MTU |
| Legacy clip loop | 1 sec | Не требуется Godot capture API |

Формулы: samples = sample_rate × frame_ms / 1000; packet_rate = 1000 / frame_ms. При 20 ms = 960 mono samples, raw PCM16 = 1920 B/packet = 768 kbps. PCM float32 = 1536 kbps. Opus 24 kbps в среднем ~60 B/packet (не гарантия размера). Кодек не переинициализировать каждый фрейм.

## 5. Захват микрофона

REF: VcMic использует Unity Microphone.Start с циклическим 1-секундным клипом; счётчик wrap превращает локальную позицию записи в абсолютную; чтение только полных кадров, frame index монотонно растёт. Корутинный poll зависит от кадров Unity. VcMicAudioInput выбирает сохранённое устройство, fallback на первое доступное, повторяет попытку при отключении и возвращении выбранного микрофона.

DESIGN в Godot:

- Включить `audio/driver/enable_input` только согласно UX, разрешениям и настройкам. Создать AudioStreamPlayer с AudioStreamMicrophone на отдельной шине MicCapture. AudioEffectCapture копирует PCM в ring buffer. Исключить микрофон из слышимого Master (mute/send routing проверить на реальном билде, чтобы capture продолжал работать). Не создавать capture для remote players.
- AudioServer предоставляет список и выбор input device. Сохранить preferred name/id, active device отдельно, обработать отсутствие, unplug/replug, смену default и отказ разрешения. Проверять частоту входного микса и формат фактических данных. AudioEffectCapture возвращает stereo Vector2 frames, даже если физический микрофон mono: downmix корректно, проверить gain и anti-phase. Не предполагать 48 kHz на устройстве.
- Непрерывный resampler (с сохранением filter memory) переводит input в 48 kHz. Накапливать до 960 mono samples; читать батчами; frame index/timestamp привязать к счётчику захваченных samples, не FPS/physics tick.
- Считать overflow/discarded frames; при длительном stall выкинуть устаревшую очередь, передать discontinuity/new stream epoch, не выслать секунду старой речи одним burst. Обработка muted кадров не должна останавливать clock. При невозможности capture не блокировать игровую сессию.
- Для первого smoke test использовать AudioEffectCapture.get_frames_available/get_buffer. При доказанном bottleneck вынести DSP в native, а при необходимости изменить сам capture backend (не обращаться к Godot scene tree из audio thread).

## 6. Input pipeline, фильтры, mute, speaking

REF: VcInputFilter — последовательная цепочка; null samples означает не передавать голос. RNNoise4Unity optional и обрабатывает 480 samples (10 ms при 48 kHz); для 20-ms кадра два блока. MetaVc передаёт пустой payload при silence/mute/deafen; echo может локально воспроизводить даже при сетевом mute. isSpeaking в оригинале связан с наличием фрейма, а не обязательно с акустической речью. 200 Hz sine override амплитудой 0.2 служит диагностикой. Это не продвинутая VAD по умолчанию.

DESIGN: ограниченная ациклическая pipeline: DC/highpass optional → noise suppression → gain/limiter → optional VAD → PTT/mute privacy gate → encoder. RNNoise не является AEC. Не включать агрессивный AGC и VAD одновременно без QA. Нормализовать float [-1,1]; у upstream RNNoise проверить требуемый scale PCM16-like, не передавать неподходящую амплитуду. Отдельно хранить состояние фильтров, сбрасывать на смене формата. UI: микрофон, PTT/open mic, input volume, output volume, per-user mute, deafen, speaking indicator, локальный тест (по согласию, выключен по умолчанию). Mute gate обязан прекратить передачу реальной речи даже при echo; deafen semantics явно задать (в REF также прекращает отправку). Отсутствие sound data и отсутствие network packet — разные события.

## 7. Кодек и порядок обработки

REF: Concentus factory создаёт по encoder на local stream и decoder на каждый remote stream; reusable encoded/decoded buffers, проверка ровно одного frame размера, codec time diagnostics. IL2CPP отключает попытку native backend. В receive path декодирование происходит до помещения PCM в новый output. В оригинале включение FEC не обнаружено; не заявлять использование Opus PLC на каждом lost packet.

DESIGN native: libopus OpusEncoder/OpusDecoder; 48 kHz mono; explicit packet max, проверка return code и samples. Для baseline выбрать ту же codec config; при необходимости A/B Concentus vs libopus. Не рассчитывать на одинаковый битовый поток между реализациями. Decoder state строго на говорящего, не общий. Данные из сетевого пакета принадлежат очереди до обработки, нельзя держать указатель на переиспользованный encoder buffer. Поздний/дублированный пакет отбрасывать до stateful decode при улучшенном пути. PLC через codec на отсутствующем ожидаемом кадре — отдельный режим, FEC требует следующий кадр и добавляет задержку. Не смешивать двойное concealment (Opus PLC и NetEQ) без тестов. Смена codec format разрешается только через согласованный новый epoch.

## 8. Транспорт и frame metadata

REF: FishNet provider выбирает max payload из минимального MTU с учётом overhead. Frame содержит индекс (int32), monotonic timestamp (double seconds), additional latency (квантуется в байт, диапазон 0–200 ms) и длину (uint16) + data. Точное число wire bytes зависит от сериализации FishNet. ServerRpc unreliable, затем ObserversRpc unreliable с исключением владельца. Хост обрабатывает локальную речь особым путём; дополнительная задержка учитывает кадры отправителя и relay. Пространственный звук по умолчанию не означает серверную фильтрацию слушателей по расстоянию; в коде такая фильтрация указана как возможное улучшение. Steam transport не часть MetaVoiceChat itself.

DESIGN protocol v1 (новый, не FishNet-compatible): fixed little-endian header 24 B: version u8, flags u8, payload_len u16, epoch u32, stream_id u32, seq u32, sample_timestamp u32, reserved u32. Стартовый набор flags: silence, discontinuity; неизвестные bits отклоняются. Формат 48 kHz/mono/20 ms задаётся session negotiation, не в каждом пакете. stream_id устанавливает хост по проверенному sender identity, клиент не может выдавать себя за другого. sample_timestamp увеличивается на 960; seq на 1 даже при explicit silence. Сравнение wrap-safe modular arithmetic в ограниченном receive window; epoch позволяет reset. Отдельное reliable control: hello/version, capability, stream open/close, policy updates, epoch; media unreliable unordered, чтобы jitter buffer мог обработать reorder; не ждать повторной доставки устаревшей речи.

Ограничения: максимальная длина ≤ подтверждённый MTU минус overhead, точное соответствие header length и payload; max packet rate и bytes/sec per authenticated peer с ограниченным burst; bounded queues; invalid codec payload не крашит хост; malformed lengths проверять до allocation. Steam identity/lobby ≠ доверие всем голосовым сообщениям. Для proximity opt-in сервер определяет радиус по авторитетным позициям с hysteresis; distant receiver не получает аудио, если нужна приватность. В baseline допустим relay всем пяти, attenuate locally; честно описать ограничения приватности. Не передавать разговоры в чужую приватную группу. Нет записи голоса по умолчанию.

### Godot integration

- Autoload VoiceSession привязан к игровой сессии, не к одному player scene. Вариант A: RPC на фиксированном NodePath, incoming any_peer только на хосте, проверка get_remote_sender_id, outbound от authority; client принимает только от хоста. Вариант B: отдельный Steam Networking Sockets voice route, если MultiplayerPeer не обеспечивает нужный unreliable режим/изоляцию. Не создавать второй peer без причины; отдельный маршрут может усложнить auth, reconnect и диагностику.
- Voice channel изолировать от gameplay reliable queue, **проверить поддержку каналов выбранного Steam peer**: некоторые реализации их не поддерживают. Не предполагать, что ENet transfer channel автоматически работает так же в Steam. Если только channel 0 — тестировать contention и packet deadlines; при необходимости отдельный voice socket/lane с той же Steam identity.
- Не делать voice частью netfox snapshots; не синхронизировать PCM через MultiplayerSynchronizer. Host receives from clients, relays other peers, renders locally once. Local host sender bypasses client uplink and relays once; не воспроизводить свой звук без echo. Stream IDs и Node spawn не обязаны приходить в одном порядке; bounded pending или drop until ready, никаких null deref.

## 9. Legacy jitter: почему не надо копировать старый output

REF: VcJitter хранит окно arrival-time deviations 240 ms и до 100 clock-offset samples. Для отправительского времени S и локального R, offset=R−S, mean offset M; jitter = sqrt(mean((R−S−M)^2)). Старый target latency = frame_duration × outputMinBufferSize (default 2) + receiver frame time + additional latency + RMS jitter. VcAudioSourceOutput управляет скоростью/pitch playback относительно ошибки задержки в кольцевом клипе. Это объясняет проблемы pitch при spikes, отмеченные changelog.

REF: новый OnAudioFilterReadVcOutput получает target latency через общий интерфейс, но его ReceiveFrame использует index, samples, fixed format и собственный NetEQ config; legacy targetLatency не является управляющим сигналом этого output. Поэтому не добавлять старый RMS latency к новому NetEQ автоматически — это может задвоить buffering. RMS оставить диагностикой, не мерой односторонней сетевой задержки (часы не синхронизированы).

## 10. NetEQ 4.3: подтверждённая реализация

REF: отдельный Rust cdylib предоставляет create/free, insert PCM, get audio, current buffer size; Cargo.lock = neteq 0.7.1. Вход — float32 mono PCM, который wrapper превращает в bytes и AudioPacket с RTP-подобным заголовком. На каждый remote voice — отдельный instance, постоянные SSRC/payload type внутри instance. Это не RTP-соединение через интернет. Sequence = frame index mod 65536; timestamp = frame index × samples_per_frame mod 2^32. 10-ms output pull. Empty network payload превращается в zero PCM frame и сохраняет временную шкалу. Отсутствующий пакет не равен zero PCM; jitter buffer принимает решение о восполнении.

По документации **именно crate 0.7.1**: packet reorder/dedup/age trimming, adaptive delay с ограничениями, quantile estimator + smoothing, режимы normal/accelerate/preemptive expand/expand. Не утверждать, что это бит-в-бит Google WebRTC NetEQ: 0.7.1 описан как вдохновлённая NetEQ реализация. Новые major версии могут менять API и алгоритмы. Не выбирать latest без A/B и повторной проверки лицензии.

| Profile (20 ms frame) | Min delay | Max delay |
|---|---:|---:|
| LowLatency | 20 ms | 80 ms |
| Balanced | 20 ms | 100 ms |
| Stable | 20 ms | 140 ms |
| Custom defaults | 20 ms | 150 ms |

Для 10 ms max = 60/80/100 ms, для 40 ms max = 120/140/200 ms (Low/Balanced/Stable). Min = длительность packet. MaxPacketsInBuffer 50, AdditionalDelay 0 ms, resampler target 10 ms, resampler quality 4. В исходнике class default = Balanced, но поставляемый Default Config asset задаёт LowLatency; именно asset брать как эталон. Это размеры конфигурации, не гарантированная mouth-to-ear latency. 50 пакетов capacity не означает намеренную задержку в 1 секунду.

### Порт native ABI (DESIGN)

Собственная тонкая обёртка над публичным crate API: create(config) → handle, push_pcm(handle, sequence, sample_timestamp, samples, duration) → status, pull_10ms(handle, preallocated_out) → samples/status, stats(handle), reset(handle), destroy(handle). Публичный Godot wrapper принимает только валидные sizes/formats; native граница проверяет null, capacity, max lengths, overflow и конфигурацию повторно. Ошибки не переходят через ABI как panic/exception. Один владелец NetEQ handle, не параллельные insert/get/free. Не копировать отдельный wrapper без подтверждённой лицензии. Проверить Cargo.lock и платформенные зависимости; минимизировать features после сравнения. Не добавлять второй codec instance, если обрабатывается только decoded PCM. При переходе на encoded NetEQ явно изменить pipeline/fixture.

## 11. Новый output: очереди, realtime и lifecycle

REF: pendingFrames/availableFrames — concurrent queues и пул 32 frames; максимальный age 60 ms; до 32 drained packets и 32 NetEQ reads за callback. Вход проверяет 48 kHz mono и поддерживаемый размер кадра. Копирует PCM в собственный buffer, сохраняет monotonic arrival time, конфигурацию, sequence/timestamp; при исчерпании пула отбрасывает incoming. Audio callback забирает pending, выкидывает stale, создаёт/перенастраивает instance, заполняет FIFO через 10-ms pulls, resampling и channel conversion; недостающее заполняет нулями. Unity AudioSource использует специальный spatialization mask; не переносить этот Unity-specific механизм в Godot. Disable/destroy координируется с активными callback, освобождение откладывается до безопасного момента. В коде есть динамические allocation и native payload conversion, поэтому не называть оригинал строго allocation-free. Платформенная проверка нового output пропускает только Windows x64; native CI собирает другие targets, но это не доказательство интеграции.

DESIGN: три домена исполнения:

1. Main/network: Godot RPC, scene nodes, settings, device management, validation, UI.
2. Voice worker: capture resampling, filters, encode, ordered decode (если улучшенный режим), NetEQ insert/pull по аудиочасам; bounded queue. Не делать Godot node operations из worker.
3. Audio callback: pull PCM из SPSC ring, silence при underrun; минимум работы, никаких blocking I/O, сетевых RPC, больших allocation, log spam, ожидания mutex или освобождения codec во время чтения. Не считать абстрактный worker строго realtime; измерять deadline misses.

Для baseline можно оставить NetEQ insert/pull в едином audio processing owner, как оригинал, но лучше вне жёсткого mix callback, если crate выделяет память. Не создавать два параллельных независимых clock, постоянно производящих данные без обратной связи. В worker refill по низкому/high watermark output ring и фактическому consumed sample count; pull блоками 480 samples, bounded work. Drift компенсировать аккуратно; не менять pitch всей речи при каждом скачке ping. Пул frames, заранее выделенные packet slots, PCM rings, ownership явно определён. Queue full → drop stale или incoming по документированной политике; при recovery сбросить backlog, не догонять просроченную речь.

Lifecycle stream: Absent → Opening → Priming → Playing → Draining/Muted → Closed. stream_epoch и generation на reconnect. При остановке: запрет новых пакетов, остановка producer, отсоединение output, дождаться безопасной границы использования (не блокировать audio thread), release native handles exactly once. Повторный stop безопасен. При смене output sample rate/format перестроить resampler и FIFO, не использовать старый buffer; плавный fade и reset при необходимости. Устройство отсутствует → silence, gameplay продолжает работать.

## 12. Два варианта вывода в Godot

**A — быстрый прототип.** AudioStreamGenerator (48 kHz/custom mix rate согласно версии Godot) → AudioStreamGeneratorPlayback → AudioStreamPlayer3D. Main thread передаёт batched stereo frames (mono дублируется в L/R для интерфейса; проверить spatial pan) через push_buffer, опрашивает get_frames_available / get_skips. Buffer_length — capacity, а не target fill. Не заполнять 0.5 sec по умолчанию: это добавляет задержку. Начать с 60–120 ms capacity и 20–40 ms target occupancy, проверить при 30/60/144 FPS. При engine resampling не выполнять повторную conversion без причины. Если слышны хрипы при frame stalls, переходить к B, а не просто наращивать очередь на секунды.

**B — production.** C++ GDExtension с AudioStream/AudioStreamPlayback extension API (доступность virtual mix API проверить по выбранной версии godot-cpp и export). Native PCM ring отдаёт требуемое число AudioFrame через audio mix; zero fill при underrun, no scene calls. Один AudioStreamPlayer3D на remote speaker. DSP worker готовит PCM заранее, audio thread только читает. При отсутствии подходящей extension API сохранить A и обосновать альтернативу (engine module — крайняя мера, увеличивает сопровождение). Не форкать движок до профиля. Реальный аудиобэкенд может сам ресэмплировать stream; тест 44.1/48/96 kHz и switch обязателен.

## 13. Пространственный звук, эффекты, рации

REF: default output использует Unity AudioSource в позиции рта; spatial blend 1/0, цепочки PCM filters и multicast output. Не обнаружено обязательного универсального AEC, HRTF, occlusion или secure private rooms. DESIGN:

- Remote `VoiceEmitter` в позиции головы/рта персонажа, AudioStreamPlayer3D, локальный AudioListener3D/камера. Радиус и attenuation — настраиваемые (например, 20 m как гипотеза, не default MetaVoiceChat). Отключить Doppler для речи по умолчанию. Громкость каждого игрока и master Voice bus отдельно.
- Occlusion через ограниченные physics raycasts на main thread 5–10 Hz + плавное attenuation/low-pass, не делать raycast на каждом sample. Area3D reverb, индивидуальные эффекты per stream, не глобально применять эффект одного снеговика ко всем.
- Для снеговиков: normal/head/puddle/bucket → voice source следует за подтверждённым состоянием тела или переносимым предметом. Low-pass/volume/reverb для ведра, pitch эффект только художественный, не средство jitter compensation. Полностью растаявший игрок остаётся собеседником. Не требовать серверного расчёта DSP.
- Рация: отдельная policy слушателей на хосте, channel authorization, optional 2D output + bandpass, не просто global audible bus. Не воспроизводить одного говорящего дважды, если одновременно proximity и radio (явный routing/priority). Эффект не даёт приватности сам по себе.

## 14. Бюджеты задержки и сети

При 20 ms frame packetization до 20 ms; processing/capture scheduling, путь client→host→receiver, receiver queue, NetEQ delay, output FIFO, audio device buffer добавляются. Не складывать два раза один и тот же buffered interval. Измерять mouth-to-ear по injected chirp и cross-correlation с recorded loopback, а не ping. Пример не обещание: 20 + 5 + 50 + 40 + 20 + 15 = 150 ms. Одностороннее время пути через хост зависит от обеих сетей; RTT/2 лишь приближение при симметрии.

Пример wire payload budget: 24 kbps Opus + 24 B header × 50 × 8 = 33.6 kbps на один speaking stream без UDP/IP/Steam/RPC overhead. Для 6 игроков, все говорят, без distance culling: 5 remote streams incoming к хосту, 5 remote listeners; каждому remote listener 5 streams включая host; host outbound максимум 25 copies/sec-stream-equivalent = 840 kbps, inbound 168 kbps, клиент outbound 33.6 / inbound 168 kbps. Учитывать voice activity, дополнительные заголовки, Steam relay, конкуренцию с physics; измерять actual per-peer bytes. При max packet 1275 B и 50 Hz верхний предел сильно выше nominal bitrate, поэтому ограничивать burst/bytes отдельно. Silence packets baseline поддерживают timeline, но создают overhead; оптимизация DTX/silence suppression требует правильного sample clock, heartbeat и recovery.

## 15. Контракты предлагаемого Godot модуля

| Компонент | API по смыслу, не готовые сигнатуры | Инвариант |
|---|---|---|
| VoiceConfig | sample rate, frame duration, codec settings, profile, capacities | immutable на stream epoch |
| VoiceSession | start/stop, connect/disconnect, local/remote mapping | один session coordinator |
| VoiceDeviceManager | enumerate/select/start/stop, permission state | только local microphone |
| VoiceCapture | read/poll, sample counter, overflow counters | finite bounded ring |
| VoiceDSP | filter, encode, decode, resample | не обращаться к scene tree |
| VoiceTransport | send media/control, on packet, route status | sender identity from transport, no codec knowledge |
| VoiceRelay | accept, validate, recipient selection, forward | не отправлять обратно owner, no private leak |
| VoicePeerStream | open, ingest, mute, close | decoder/NetEQ per speaker and epoch |
| VoicePlayout | push PCM/encoded (по режиму), pull, reset, stats | single owner of native state |
| VoiceEmitter | attach to mouth, position, volume/effects | local presentation, no networking |
| VoicePreferences | PTT, mute, device, gain, deafen | local privacy override |
| VoiceDiagnostics | counters, histograms, optional test signal | no PCM/secret logs |

## 16. Структура файлов

```text
addons/voice_chat/
  voice_session.gd
  voice_config.gd
  devices/voice_device_manager.gd
  transport/voice_transport.gd
  transport/godot_rpc_voice.gd
  transport/steam_voice_route.gd       # optional, not mandatory
  transport/voice_relay.gd
  playback/voice_peer_stream.gd
  playback/voice_emitter.tscn
  playback/voice_emitter.gd
  ui/voice_settings.gd
  diagnostics/voice_metrics.gd
  native/
    voice.gdextension
    src/codec_opus.*
    src/capture_resampler.*
    src/voice_dsp.*
    src/packet_pool.*
    src/pcm_ring.*
    src/voice_stream_playback.*
    neteq_bridge/Cargo.toml
    neteq_bridge/Cargo.lock
    neteq_bridge/src/lib.rs
    third_party/                     # notices and pinned dependencies
  tests/
    fixtures/                        # synthetic sine/chirp or consented clips
    unit/
    integration/
    network/
  README.md
  THIRD_PARTY_NOTICES.md
```

Конкретные имена — DESIGN, не существующие файлы проекта. C++ boundary передаёт batches/handles, не отдельные float через GDScript FFI. Собирать Windows x64 Debug/Release и экспорт с `.gdextension` и зависимостями; Linux/Steam Deck отдельно, не обещать до теста. AGENTS.md: запрещено переписывать остальную игру, менять transport/gameplay authority без ADR, добавлять managed cloud backend и отправлять raw PCM для production.

## 17. Тесты: перенос покрытия исходника и дополнительные критерии

REF: исходные тесты проверяют shape mono/48k, 10/20/40 ms, invalid frames, mapping index/time/silence, decode-to-output, pitch на разных output rates, mono→multi-channel, buffer prefetch, loss/reorder/silence recovery, pool burst, output format switch, disable/destroy при callback, silence without native state, cleanup, повторные крупные allocation. Не утверждать, что эти тесты запущены здесь.

| № | Тест порта | Проверка |
|---:|---|---|
| 1 | 10/20/40 ms capture | 480/960/1920 samples, continuity |
| 2 | 44.1/48/96 kHz input/output | правильная длительность/частота synthetic tone |
| 3 | Encoder/decoder fixture | конечные samples, корректная длина, error handling |
| 4 | Mono/stereo input | downmix без clipping/phase surprise |
| 5 | Explicit silence vs loss | раздельная семантика, отсутствие старой речи |
| 6 | Duplicate/reorder/late packets | bounded, no double play, recovery |
| 7 | Sequence/timestamp wrap | modular arithmetic, stale epoch rejection |
| 8 | Malformed header/size | drop до allocation, no crash |
| 9 | Flood/oversize per sender | rate limit, bounded memory, other peers unaffected |
| 10 | Jitter and burst loss | compare profiles, no permanent pitch distortion |
| 11 | 100/250/500 ms main thread stall | no unlimited backlog; recovery, metrics |
| 12 | 30/60/144 FPS | stable playout and correct pitch |
| 13 | Mic absent/unplug/default switch | no crash, recover preferred device |
| 14 | Output device/rate switch | reset conversion safely, resume |
| 15 | PTT / mute / deafen | no actual speech sent under local mute; UI correct |
| 16 | Mute remote and echo | no stale playback, no duplicate own audio |
| 17 | Private radio / proximity policy | unauthorized listener receives no media when private |
| 18 | Late spawn and late join | no crash/misrouting; bounded pending |
| 19 | Reconnect and same peer ID | old epoch dropped, new decoder and buffer |
| 20 | Host exit | clean shutdown, no dangling native pointers |
| 21 | 6-player all-speaking | 5 streams/client, measured uplink and CPU |
| 22 | Shared rigidbody workload | voice does not stall game; no reliable HOL contention |
| 23 | Concurrent destroy/reset | no UAF, double free, race or deadlock |
| 24 | Warm callback | no per-sample allocations or blocking calls in native sink |
| 25 | Long run (≥1 hour) | drift, RSS plateau, no queue growth |
| 26 | Steam invite on separate networks | actual relay/transport status, distinct accounts |
| 27 | Clean export | native libraries load, no editor dependency |
| 28 | A/B vs MetaVoiceChat 4.3 | same PCM fixtures, packet traces, frame settings and comparable audio device; latency/loss/quality measured |

Network matrix: RTT 0/50/100/150/200 ms, loss 0/1/3/5%, reorder, duplicate, jitter and burst loss; measure host load, actual bytes, late frames, underruns, time-to-recovery, codec worker p95/p99, queue depths, NetEQ buffer, audio callback time and mouth-to-ear p50/p95. Tests must include exported real clients and actual microphones, not only loopback/headless. Define acceptance targets before comparing: provisional LAN mouth-to-ear p95 ≤150 ms, simulated typical WAN p95 ≤250 ms, no unbounded delay or crashes, no repeatable sustained pitch distortion, voice CPU budget to be established on target hardware. These are proposed goals, not achieved benchmark results. Subjective listening with several listeners and identical level is essential; objective signal metrics cannot fully predict speech quality.

## 18. План реализации и gates для Codex

| Stage | Результат | Gate |
|---|---|---|
| P0 | ADR: exact versions, licenses, platform, capture/sink/transport | dependency matrix + reproducible build, no unrelated changes |
| P1 | Local capture → resample → output; microphone selection | synthetic tone + real microphone; mute and no audible loopback |
| P2 | libopus or Concentus local encode/decode, frame pool | codec fixtures pass; 20 ms mono, error paths |
| P3 | PCM NetEQ bridge + synthetic network queue | reorder/loss trace; compare LowLatency/Balanced/Stable |
| P4 | Generator sink, 3D emitter and session lifecycle | clean start/stop, silence, 3D audio, device reset |
| P5 | ENet local host/remote voice relay | two processes, both directions, host local voice once |
| P6 | Steam peer / SDR, identity and lobby integration | separate accounts/networks, actual relay route, channel behavior |
| P7 | Worker/native sink optimization if justified | measured improvement at low FPS/stalls, no UAF |
| P8 | PTT, mute, optional RNNoise, effects, 6-player soak | privacy tests + mixed gameplay/voice load |
| P9 | Compare to reference, document differences | signed-off parity checklist; no claims of 1:1 without measurement |

### Agent task

Read this document and current Godot project, identify existing network/session and audio architecture. Do not replace the game stack. Create an ADR with exact package versions, licenses and alternatives. Implement P0–P2 first in isolated addon, use synthetic input and separate test scene; compile and run tests through CLI. Then proceed in gated increments. Use independent native wrapper around licensed upstream APIs. Do not port Unity types or FishNet code. Treat every proposed parameter as configurable. For each stage return changed paths, commands, logs, measured values, untested items and next risks. Never mark voice working on Steam until real remote clients were tested. Do not add cloud accounts or paid services without user approval.

## 19. Параметры, которые ещё не подтверждены

- Совместимость конкретных Godot, godot-cpp, GodotSteam/MultiplayerPeer, netfox и native build; channel support, relay route и actual MTU.
- Точная версия shipped native DLL относительно wrapper Cargo.lock; анализ репозитория не проверка бинарника.
- Лицензия отдельного wrapper и точные license obligations всех crate features.
- Реальная необходимость C++ sink vs generator; измерить на целевой конфигурации.
- Качество PCM-before-NetEQ при reordered encoded packets; приёмочные тесты улучшенного порядка обязательны.
- AEC не обнаружен в базовой библиотеке. При необходимости изучить WebRTC APM отдельно (render reference, delay alignment, acoustic feedback), не обещать RNNoise как echo cancellation.
- Voice effects, приватные комнаты, server distance filtering — расширения, не обязательные функции MetaVoiceChat.
- Паритет звука не доказан: нужен A/B с референсным Unity sample и реальным Godot build. Исходники доступны; не нужно строить предположения о proprietary алгоритмах.

## 20. Первичные источники (фиксированные ссылки)

- [MetaVoiceChat README](https://github.com/Metater/MetaVoiceChat/blob/4aa1feb2db10eb7f8028261674f54c0268056c7d/README.md), [CHANGELOG](https://github.com/Metater/MetaVoiceChat/blob/4aa1feb2db10eb7f8028261674f54c0268056c7d/CHANGELOG.md), [LICENSE](https://github.com/Metater/MetaVoiceChat/blob/4aa1feb2db10eb7f8028261674f54c0268056c7d/LICENSE).
- [VcConfig](https://github.com/Metater/MetaVoiceChat/blob/4aa1feb2db10eb7f8028261674f54c0268056c7d/VcConfig.cs), [MetaVc](https://github.com/Metater/MetaVoiceChat/blob/4aa1feb2db10eb7f8028261674f54c0268056c7d/MetaVc.cs), [capture](https://github.com/Metater/MetaVoiceChat/tree/4aa1feb2db10eb7f8028261674f54c0268056c7d/Input), [Opus](https://github.com/Metater/MetaVoiceChat/tree/4aa1feb2db10eb7f8028261674f54c0268056c7d/Opus), [FishNet provider](https://github.com/Metater/MetaVoiceChat/tree/4aa1feb2db10eb7f8028261674f54c0268056c7d/NetProviders/FishNet).
- [New output and config](https://github.com/Metater/MetaVoiceChat/tree/4aa1feb2db10eb7f8028261674f54c0268056c7d/Output/OnAudioFilterReadVcOutput), [default asset](https://github.com/Metater/MetaVoiceChat/blob/4aa1feb2db10eb7f8028261674f54c0268056c7d/Configs/Default%20OnAudioFilterRead%20VC%20Config.asset), [NetEQ interop](https://github.com/Metater/MetaVoiceChat/blob/4aa1feb2db10eb7f8028261674f54c0268056c7d/NetEQ/NetEqInterop.cs), [upstream tests](https://github.com/Metater/MetaVoiceChat/tree/4aa1feb2db10eb7f8028261674f54c0268056c7d/Tests/Editor).
- [Rust wrapper](https://github.com/Metater/meta-voice-chat-neteq/tree/cf2b7e80b12c41374a1eee2bea2059d65a9258a9), [neteq 0.7.1 documentation](https://docs.rs/crate/neteq/0.7.1), [WebRTC NetEQ concepts](https://webrtc.googlesource.com/src/+/refs/heads/main/modules/audio_coding/neteq/g3doc/index.md) (concepts, not identical implementation).
- [Opus](https://opus-codec.org/), [RFC 6716](https://datatracker.ietf.org/doc/html/rfc6716), [Opus recommended settings](https://wiki.xiph.org/Opus_Recommended_Settings), [Concentus](https://github.com/lostromb/concentus), [RNNoise](https://github.com/xiph/rnnoise).
- Godot: [AudioEffectCapture](https://docs.godotengine.org/en/stable/classes/class_audioeffectcapture.html), [AudioStreamMicrophone](https://docs.godotengine.org/en/stable/classes/class_audiostreammicrophone.html), [AudioServer](https://docs.godotengine.org/en/stable/classes/class_audioserver.html), [AudioStreamGenerator](https://docs.godotengine.org/en/stable/classes/class_audiostreamgenerator.html), [AudioStreamGeneratorPlayback](https://docs.godotengine.org/en/stable/classes/class_audiostreamgeneratorplayback.html), [AudioStreamPlayer3D](https://docs.godotengine.org/en/stable/classes/class_audiostreamplayer3d.html), [High-level multiplayer](https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html), [godot-cpp](https://github.com/godotengine/godot-cpp).
- [GodotSteam](https://github.com/GodotSteam/GodotSteam), [netfox](https://github.com/foxssake/netfox), [Steam Datagram Relay](https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay). Verify selected peer specifically, not only SDK.
