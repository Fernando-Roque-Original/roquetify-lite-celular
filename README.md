# Roquetify Lite Celular (v5.1.0)

Edição Android ultraleve do **Roquetify** (`com.roquetify.lite`), 100% Java puro (**0 bibliotecas nativas `.so`**), arranque instantâneo via `ServidorLocal.java` embarcado e paridade SHA-256 total (`284` arquivos web + `11` classes Java compartilhadas com o Normal + Ondas 2–6).

- **APK assinado (v2 + v3):** `app-android/build/Roquetify-Lite-5.1.0.apk` (`1.387.659 bytes` / `1,32 MB`, **0 `.so`**, independente de ABI)
- **Requisitos:** Android 7.0+ (`minSdkVersion 24`, `targetSdkVersion 35`) · compatível com WebView 72+ (Android 9 / Galaxy S8+)
- **Coexistência:** instala lado a lado com o **Roquetify Normal** (`com.roquetify.desktop`)

## Principais Recursos e Correções (`2026-12-04`)

- **Paridade completa de backend em Java puro (`ServidorLocal.java`):** rádio automática por gênero (`/api/music-related` com 5 artistas relacionados e resolução canônica de handles de uploader), LRCLIB sincronizado + tentativa de fallback por título canônico e duração (`±12 s`) + `normalizarLrcComOffset` + `removerPrefixoArtista`, Pathfinder Spotify (>100 faixas), Google/YouTube OAuth PKCE S256 (`/api/youtube/auth/*`, `/api/youtube/playlists`, `@canal` zero-login via `ytInitialData`, importação YouTube em `/api/playlist-import`), `/api/artwork`, `/api/artist-similar`, `/api/music-radio/*`, `/api/music-stream/*` e serviço de módulos `.mjs` com MIME `application/javascript; charset=utf-8`.
- **Downloads integrais (`.m4a` + `.mp3` + ID3v2.4):** corrigido o truncamento de `.m4a` em 512 KB e o EOF `HTTP 416` em `Downloads.descarregarPara`; conversão MP3 em Java puro com LAME (`jump3r`) + `TagId3Lite.java` (ID3v2.4 UTF-8) via `MediaStore` (`Downloads/Roquetify/`) usando ponte assíncrona `RoquetifyDownload` sem travar o WebView.
- **UI/UX Mobile + WebView 72+ + Ondas 4 & 5 (16 temas, Estúdio Glass & zero ilhas):** identidade **Obsidian Acoustic Console**, Barra Ondulada Sinusoidal (`src/barra-ondulada.mjs`), Estúdio Glass na Vitrine + Tempo & Pitch `preservesPitch` (`src/vitrine-estudio.mjs`), 16 temas sem linha fantasma (incluindo `Catppuccin`, `Dracula`, `Amethyst`, `Nord`), Paleta de Comandos, True Fisher-Yates Shuffle, Loop A–B, Bloqueio, Smart Playlists, Karaokê Enhanced LRC, Retrospectiva Sonora (`#mais-ouvidos-open` restaurado no mobile), Aura Dinâmica da Capa, Cenas da Vitrine (`Padrão`/`Cinema`/`Vinil`), visualizador radial simétrico, botões `outset` zerados e fallbacks completos para `inset`, `dvh`, `color-mix` e `:has()`.
- **Ciclo de vida, `MediaSession` e bateria:** botão Voltar fecha modais/Vitrine/fila via `window.__roquetifyConsumirVoltar()` e usa `moveTaskToBack(true)` na raiz (mantendo `ServidorLocal` e `<audio>` tocando em segundo plano); `onStart`/`onStop` pausam o canvas (`roquetify:visibilidade`) sem interromper o áudio; notificação `ServicoDeMedia` com `±10s`, `stop`, sincronização de seek (`> 2,5 s`) e proteção Android 14/15; `|uiMode` em `configChanges`.

## Build e Instalação

```powershell
Set-Location "C:\Users\ferna\Desktop\03 - Projetos e Código\Roquefity tudo\roquetify-lite-celular"

# Compilar e assinar APK Java puro
powershell -NoProfile -ExecutionPolicy Bypass -File app-android\build-apk.ps1

# Instalar via ADB (coexiste com o Roquetify Normal)
adb install -r app-android\build\Roquetify-Lite-5.1.0.apk
```
