# Year in Bloom

A free memory companion. Plant the highs, the lows and the in-betweens in a few words, any time of year. In December, they bloom into a recap of your year.

![Five screens from Year in Bloom: welcome, home, Wheel of Life, your card and planting hopes](screenshots/00-overview.png)

Not a journal, not a habit tracker. No account, no streaks, no deadlines. Everything stays on your phone.

## Try it

Open [`docs/index.html`](docs/index.html) in a browser. It is a click-through of the whole app that you can try as three new users, each opening the app on a different date:

| Person | Opens the app on | What they do |
|---|---|---|
| Aisyah | 28 Dec 2026 | Wraps 2026 from what she remembers, then plants 2027 |
| Priya | 2 Jan 2027 | Starts fresh: picks her petals and plants hopes |
| Mei | 10 Feb 2027 | Mid-year: plants seeds and checks in on her Wheel of Life |

All names and seeds in this repo are sample content.

## What it does

- **Seeds.** A seed is a moment you want to keep, in a few words. One tap picks which petal of life it belongs to.
- **Wheel of Life.** Your life as a flower. Each petal is one part of it (Love, Health, Work & study and so on). Check in any time to see your shape.
- **Wrap.** In December (or in January, for last year) four short steps gather your words, seeds, Wheel of Life and a few questions.
- **Recap.** A short story of your year, made only from your own words and seeds, ending in a card you can save.
- **Plant next year.** A hope for any petal and one word for the year, plus a letter to yourself that stays sealed until next December.

## How I built it

### Three kinds of users

People don't all start in January. Someone might find the app in February, on New Year's Day, or the week after Christmas. So the phone's date picks the welcome, and everything else follows from it:

- **Mid-year (Feb to Nov):** pick your petals, plant hopes, then plant seeds as life happens. The recap opens on 1 Dec.
- **January:** wrap last year from memory, or start fresh with petals and hopes.
- **December:** wrap the year straight away, even with no seeds, then plant the next one.

The words and screens stay the same for all three. Only the season part changes. A consistency sheet lists every screen against the three people with the exact copy, plus a word list where each word has one meaning (seed, petal, Wheel of Life, plant, wrap, recap, hope, blooms and glooms).

### The Wheel of Life

The Wheel of Life is a coaching tool: split your life into parts, then rate how satisfied you feel with each. Here it is the heart of the app, drawn as a flower.

- **Petals:** most people pick 8. You can choose 6 to 12, rename them and add your own.
- **Score:** "How satisfied do you feel with this part of life right now?" from 1 (not at all) to 10 (fully). Petal length is the score, and the tips join into your shape.
- **After scoring:** what do you notice, which petal would you most like to lift, and one small step. Scores of 4 or below can say what's behind them (Out of my hands, Timing, Energy, People and so on), because a low score isn't a report card.
- **Seeds never set the score.** They show which petals your year was full of. The score is how you feel.
- **Hopes live on petals,** and next December's wrap shows each one again.

### The test council

Before sharing it, a council of seven AI testers tapped through the click-through in character, with Playwright driving the browser: people aged 19, 29, 35, 44, 52 and 63, and a life coach. Each reported:

- what confused them
- words that felt off
- where they would stop
- what felt good
- one change

That round found 22 small issues, all fixed (a missing Next button in the recap, the Wheel of Life explained after the petal picker instead of before, hope suggestions that assumed a job, and more). Bigger questions, like whether weather words belong next to scores, went back to the designer to decide.

### Design to click-through

- The design lives on a canvas of boards (`design/boards/*.dc.html`), one per screen. Python generators in `tools/generators/` write the boards from one shared palette, type scale, petal shape and set of stickers.
- `tools/prototype/build.py` stitches the boards into one HTML file with a small runtime: shared state, routing for each person and season, and the year shifting with the phone's date.

```
python3 tools/prototype/build.py      # writes docs/index.html
```

## Repo layout

```
docs/                 The click-through, ready for GitHub Pages (main branch, /docs)
design/boards/        One board per screen, plus canvas.json
design/assets/        Bouquet artwork, grain texture, shared styles
tools/prototype/      build.py and the runtime page
tools/generators/     Python that draws the boards
screenshots/          Images for this README
```

## Status

This is a design prototype. Reminders, saving a backup file and restoring it are shown but not wired up yet; they are planned for the full app build.

## Look and feel

Sharp typography (Archivo Expanded and Instrument Serif), playful stickers, grainy gradients and an original hand-drawn bouquet. Vibrant cobalt, sky, hot pink, yellow, green, lilac, coral and orange on a creamy base, with four colour themes: Spring, Summer, Autumn and Winter.
