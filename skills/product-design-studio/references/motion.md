# Motion

A product website is animated unless the user asks for a still design. Motion
should explain the product or guide the eye. Decoration that does neither is
cut.

## Levels

Ask once, with the directions. Default to **Product**.

| Level | For | Includes |
| --- | --- | --- |
| Calm | Healthcare, finance, admin | Entrances, hover and press states, page change |
| Product | Most product and app sites | Calm, plus a scroll story or demo, headline sequence, staggered groups |
| Showcase | Launches, brand led sites | Product, plus parallax, a moving strip, a longer signature sequence |

## The layers a Product level site needs

1. **Opening:** headline and product visual arrive in order within 1 second.
2. **Scroll:** content reveals as it comes into view. Groups stagger.
3. **Signature:** one scroll story or interactive demo built on real screens.
4. **Response:** every button, link and card reacts to hover, focus and press.
5. **Continuity:** a smooth change between pages where the browser supports it.

## Use the kit

Copy `assets/motion-kit/motion.css` and `motion.js` into the project and load
both in `<head>` of every page, the script without `defer`.

| Add this | To get |
| --- | --- |
| `data-reveal` (`left`, `right`, `scale`, `fade`) | Entrance on scroll |
| `data-stagger` on a parent | Children arrive one by one |
| `data-split` on a headline | Words rise in sequence |
| `data-story`, `.story-media`, `data-story-screen`, `data-story-step` | Screens change while text scrolls |
| `data-tabs` with tab roles | Demo switcher with keyboard support |
| `data-compare` with a range input and `.compare-after` | Before and after slider |
| `data-marquee`, `.marquee-track`, `data-marquee-toggle` | Endless strip with pause |
| `data-count="94" data-suffix="%"` | Number counts up (real numbers only) |
| `data-header`, `data-parallax="0.08"` | Header state, gentle depth |

Scroll story markup:

```html
<div data-story>
  <div class="story-media">
    <img data-story-screen src="one.png" alt="..."><img data-story-screen src="two.png" alt="...">
  </div>
  <div>
    <div data-story-step><h3>First</h3><p>...</p></div>
    <div data-story-step><h3>Second</h3><p>...</p></div>
  </div>
</div>
```

The kit is a floor. Add a custom sequence for the signature moment when the
product calls for it. In a React or Next.js codebase, follow the project's
animation library and keep the same rules.

## Numbers that work

- Hover and press: 150 to 250 ms. Entrances: 500 to 800 ms. Ease out.
- Animate position, scale and opacity. Avoid animating width, height or top.
- Stagger 60 to 100 ms. Keep a whole group under 600 ms of delay.
- Never hijack scrolling or delay reading behind a loading animation.
- Anything that moves on its own for more than 5 seconds needs a pause control.
- Reduced motion shows all content at once. Test it.

## Prove it moves

A screenshot cannot show motion. Run `scripts/check_site.py` (see
`visual-qa.md`), then watch the pages in a browser or record a short video and
look at the frames.
