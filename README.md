<a href="https://adityachanda.vercel.app/"><img src="assets/header.svg" width="100%" alt="Aditya Chanda. I build tools, apps and models. Sugar Land, Texas."></a>

I'm a 9th grader who likes finding out why things break. I make command-line tools, apps and machine learning projects, and I fix bugs in open source software. **More than 60 of my pull requests** have been [merged into other people's projects](https://github.com/search?q=is%3Apr+is%3Amerged+author%3Athecodeworm+-user%3Athecodeworm&type=pullrequests).

**[See my portfolio](https://adityachanda.vercel.app/)**

## Things I've built

<a href="https://github.com/thecodeworm/whynot"><img src="assets/whynot.svg" width="100%" alt="whynot: of all the differences between your terminal and cron, PATH is the one that breaks the command"></a>

**[whynot](https://github.com/thecodeworm/whynot)** finds out why a command works in your terminal but fails in cron or CI. It reruns the command with different mixes of settings until it has the smallest set that makes it pass, so you get proof and not a guess. Written in Go, for Mac and Linux.

```sh
brew install thecodeworm/tap/whynot
whynot cron -- ./backup.sh
```

<br>

<a href="https://usemindbridge.vercel.app"><img src="assets/mindbridge.svg" width="100%" alt="MindBridge: a sample year of moods, one colored square per day"></a>

**[MindBridge](https://usemindbridge.vercel.app)** is a private mood tracker for teenagers. Say how you feel and get one coping technique you can try right away, then see over time what lifts you. I built it for the 2026 Congressional App Challenge with Flutter, Supabase and Claude. [Read the code](https://github.com/thecodeworm/mindbridge)

<br>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/thecodeworm/agent-undo-test"><img src="assets/agent-undo-test.svg" width="100%" alt="agent-undo-test: results grid of 16 disasters against 13 setups. Darker means more files came back"></a>
<br><br>
<b><a href="https://github.com/thecodeworm/agent-undo-test">agent-undo-test</a></b> checks whether undo tools for AI coding agents really bring your files back. 10 tools, 16 disasters, and every raw log. The picture is the real result.
<br><br>
Python, Docker
</td>
<td width="50%" valign="top">
<a href="https://clearspeech.app"><img src="assets/clearspeech.svg" width="100%" alt="ClearSpeech: a noisy waveform turning into clean speech"></a>
<br><br>
<b><a href="https://clearspeech.app">ClearSpeech</a></b> removes background noise from a recording with a custom U-Net model, then writes out what was said with Whisper. <a href="https://github.com/thecodeworm/ClearSpeech">Read the code</a>
<br><br>
Python, FastAPI
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://thecodeworm.github.io/ringlet/"><img src="assets/ringlet.svg" width="100%" alt="Ringlet: a focus timer with 17 minutes left"></a>
<br><br>
<b><a href="https://thecodeworm.github.io/ringlet/">Ringlet</a></b> is a calm focus timer that floats above your other windows, with music and tasks built in. No account and no tracking. <a href="https://github.com/thecodeworm/ringlet">Read the code</a>
<br><br>
Rust, Tauri, React, TypeScript
</td>
<td width="50%" valign="top">
<a href="https://github.com/thecodeworm/numpy-mnist"><img src="assets/numpy-mnist.svg" width="100%" alt="numpy-mnist: a handwritten 8 on a 28 by 28 grid. 98% test accuracy"></a>
<br><br>
<b><a href="https://github.com/thecodeworm/numpy-mnist">numpy-mnist</a></b> reads handwritten digits with a neural network built from nothing but matrix math, including the backpropagation. No PyTorch, no TensorFlow.
<br><br>
Python, NumPy
</td>
</tr>
</table>

## Merged into open source

<img src="assets/merged.svg" width="100%" alt="Merged into fasthttp, grpc-gateway, snapcraft and skylos">

| Project | What I did |
| --- | --- |
| **[fasthttp](https://github.com/valyala/fasthttp/pull/2739)**, 23k stars | Stopped it rereading the same data when trailers arrive slowly. **85 times faster** in the 4 KB benchmark |
| **[grpc-gateway](https://github.com/grpc-ecosystem/grpc-gateway/pull/7905)**, 20k stars | Stopped an upload that was cut off from being reported as complete |
| **[snapcraft](https://github.com/canonical/snapcraft/pull/6646)**, by Canonical | Made file names clear in linter messages |
| **[skylos](https://github.com/duriantaco/skylos/pull/1416)** | Fixed a false alarm that called working Django REST code unused |
| **[c-ares](https://github.com/c-ares/c-ares/pull/1605)** | Replaced a fragile index walk in the DNS type and class name parser with `bsearch()`, and added a test that checks every value |
| **[sentinel-lint](https://github.com/draarivpatel-ui/sentinel-lint/pulls?q=is%3Apr+is%3Amerged+author%3Athecodeworm)** | More than 20 pull requests: new security rules, automatic fixes and fewer false alarms |
| **[panic-support-website](https://github.com/hasan2733/panic-support-website/pulls?q=is%3Apr+is%3Amerged+author%3Athecodeworm)** | Taught it to notice crisis messages in Bangla, and made chat replies appear as they are written |
| **[spring-check](https://github.com/Siddardha-CH/spring-check/pulls?q=is%3Apr+is%3Amerged+author%3Athecodeworm)** | New rules, plus JSON and SARIF output |

**Waiting for review:** [scikit-learn](https://github.com/scikit-learn/scikit-learn/pull/35840), [Hugging Face diffusers](https://github.com/huggingface/diffusers/pull/15613), [SHAP](https://github.com/shap/shap/pull/5423), [nsjail](https://github.com/google/nsjail/pull/508), [supabase-js](https://github.com/supabase/supabase-js/pull/3069), [PrestaShop](https://github.com/PrestaShop/PrestaShop/pull/44094) and [more](https://github.com/search?q=is%3Apr+is%3Aopen+author%3Athecodeworm&type=pullrequests).

## Also

- **Security research.** Credited as the reporter on [seven published advisories](https://github.com/draarivpatel-ui/sentinel-lint/security/advisories?state=published) for sentinel-lint.
- **First place** in Codeyoung's Winter Wonderland CodeRush, with a [snowfall forecaster](https://github.com/thecodeworm/PythonAdvanced_AdityaChanda_8) that uses an LSTM and 10 years of weather data.
- **Robotics.** I write code for a FIRST Tech Challenge team.
- **Websites.** I design and build them for [local businesses](https://adityachanda.vercel.app/) around Sugar Land and Houston.

Want to work on something together? [Open an issue on whynot](https://github.com/thecodeworm/whynot/issues), where some are saved for first-time contributors, or reach me through [my site](https://adityachanda.vercel.app/).
