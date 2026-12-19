# Промпт-инжиниринг: журнал проекта

## 1. Исходная постановка задачи
Фактические запросы пользователя (фрагменты):
- «Мне по промпт инжинирингу нужно сделать творческий проект, очень крутой. Суть в том, что его можно и нужно сгенерировать через жпт».
- «Давай первое. Очень интересно. Реализуем. Защищать мы это не будем, только прекрепляем отчет. В отчете должны быть цели задачи, сколько ушло токенов, картинки ну и тп».
- Выбранный вариант: «Кража редкого артефакта из музея».

## 2. Формализованные промпты для воспроизведения
Эти тексты составлены по фактическим этапам работы и являются воспроизводимыми шаблонами, а не дословной стенограммой скрытого процесса генерации.

### P1. Сюжет (роль + контекст + ограничения)
Ты сценарист оригинальной детективной игры. Создай дело о пропаже редкого вымышленного артефакта из музея. Четыре подозреваемых, восемь независимых улик, один виновный и один мотив. Сделай три доказательства необходимыми для обвинения: возможность, прямое свидетельство мотива, связь с экспонатом. Остальным персонажам дай проверяемые алиби. Не описывай реальные методы совершения кражи. Выведи: фабулу, персонажей, список улик, хронологию и решение.

### P2. Структурированная генерация
На основе согласованной фабулы сформируй объект JavaScript CASE: title, intro, evidence[], suspects[], timeline[], motives[], solution. Все сущности получают уникальные идентификаторы; ссылки из timeline и solution указывают на существующие идентификаторы. Для каждого подозреваемого подготовь по три вопроса и ответа. Не раскрывай финальный ответ до предъявления обвинения. Проверь внутреннюю согласованность.

### P3. Интерфейс и функциональность
Ты фронтенд-разработчик. Реализуй приложение на HTML, CSS и JavaScript без сторонних библиотек. Тёмный лаконичный интерфейс детективного бюро, золотистый акцент, шесть разделов. Улики раскрываются по нажатию; показания сохраняются; хронология раскрывается по мере изучения материалов; заметки редактируются; обвинение сравнивается с эталоном. Состояние хранится в localStorage. Предусмотри клавиатурную навигацию, адаптивность и сброс. Не используй API.

### P4. Проверка и исправления
Ты тестировщик. Проверь уникальность ID, корректное отображение разделов, накопление улик без повторов, проверку неполного и ошибочного обвинения, успешное обвинение, сохранение заметок, прогресс и сброс. Подготовь браузерный сценарий. Разграничь выполненные проверки и проверки, которые не удалось запустить.

## 3. Фактические промпты генератора изображений
### I0. Черновая концепция (не использована)
Create one cinematic wide 16:9 photographic background for an original Russian-language detective browser game 'MindCrime'. A remote mountain astronomical observatory at blue hour during a snowstorm, dramatic rocky mountain slopes, low clouds, isolated weathered concrete observatory dome with a few warm amber windows, dark desaturated navy tones and teal shadows, film noir atmospheric grain, powerful composition with the dome on the right, left mostly shadowy sky and snow. Realistic architectural photography, premium thriller game environment visual, no people, no text, no typography, no borders.

После выбора музея фон обсерватории не вошёл в итоговую сборку.

### I1. Портреты (использовано)
A clean 2 by 2 square contact sheet, four distinct fictional adult characters for a premium realistic noir detective video game set in a remote snowbound observatory. Each quadrant is a separate equal square portrait, no gaps, lines or text. All faces centered within each quadrant, equal composition head-and-shoulders, restrained cinematic lighting, charcoal navy background. TOP LEFT: mature woman observatory director, short dark brown hair, severe face, grey wool sweater. TOP RIGHT: male engineer around 35, short dark blond hair, stubble, dark technical jacket. BOTTOM LEFT: young adult woman astronomer around 28, short auburn hair, thoughtful expression, dark turtleneck. BOTTOM RIGHT: older male security guard with grey beard and heavy sweater, weary kind eyes. Photorealistic, realistic facial features, subtle film grain, neutral expressions, no props, no words.

Изначально роли были связаны с обсерваторией. Нейтральные портреты без специфических объектов были переиспользованы как директор музея, инженер выставки, куратор и охранник.

### I2. Финальная сцена музея (использовано)
Wide 16:9 cinematic realistic photographic environment background for an original noir detective video game set in a fictional private museum in winter. An ornate but restrained historical museum gallery at night, dark marble floor, arched doorway, moody teal and charcoal shadows, amber spotlights, a single empty glass display case on a pedestal on the right, exhibition plinth covered in deep velvet, subtle rain on tall windows. Left side darker with negative space, realistic premium film still, elegant suspense and mystery, no people, no writing, no logos, no text.

### I3. Лунный компас (использовано)
Landscape museum catalog photograph for a fictional mystery game, an original rare 19th-century fictional artifact: 'Moon Compass', a small intricate antique brass circular astronomical instrument with a dark enamel dial, engraved crescent moon and tiny star motifs, elegant patina, sitting on dark navy velvet in a museum conservation photography studio. Focus on the object, softly illuminated from the left with warm light, deep teal-black background, realistic macro detail, cinematic evidence photograph, no hands, no typography or readable letters, no watermark, no frame.

Итог: четыре вызова генератора изображений; три файла использованы в игре (фон музея, портретный лист и артефакт), первый фон не использован.

## 4. Итерации и критерии
- Вместо абстрактного «сделай детектив» — фиксированное число улик и подозреваемых, единственное решение, проверяемые алиби.
- Вместо общего «создай красивый сайт» — конкретная палитра, сетка, навигация, функциональные ограничения.
- Вместо «сделай картинки» — композиция, ракурс, свет, отсутствие текста, распределение пространства.
- После выбора пользователем музея обновлён фон, сохранена нейтральная портретная серия.
- Вместо неподтверждённого отчёта о тестах — фактические результаты Node.js и отдельно подготовленный браузерный сценарий.

## 5. Учёт токенов
Точное число входных/выходных токенов переписки и генератора изображений в используемом интерфейсе недоступно. Для воспроизводимой грубой оценки учитываются символы в четырёх исходных файлах и данном журнале, без изображений, отчёта и промежуточного контекста. Диапазон рассчитан по условной норме 2–4 символа на токен; это ориентир текстового объёма, а не фактический расход модели.
