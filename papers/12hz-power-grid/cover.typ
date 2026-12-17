// Print cover — 12 Hz Power for Energy Security
// 6x9 in trade paperback, single integrated spread, Lulu-compatible
// Compile: typst compile cover.typ 12hz-power-grid-cover.pdf

#let tw = 6.00in   // trim width (one panel)
#let th = 9.00in   // trim height
#let sw = 0.65in   // spine width (259 pp, 50# cream)
#let bd = 0.125in  // bleed

#set page(width: tw*2 + sw + bd*2, height: th + bd*2, margin: 0pt)
#set text(font: "EB Garamond", lang: "en")

// Panel edges (left-to-right on the OUTSIDE spread):
//   Back cover: [bd, bd+tw]              (LEFT panel)
//   Spine:      [bd+tw, bd+tw+sw]
//   Front cover:[bd+tw+sw, bd+tw*2+sw]   (RIGHT panel)

#let bc-l = bd                         // back-cover left edge
#let fc-l = bd + tw + sw               // front-cover left edge
#let fc-c = fc-l + tw/2                // front-cover horizontal centre
#let bc-c = bc-l + tw/2                // back-cover horizontal centre
#let sc   = bd + tw + sw/2             // spine horizontal centre
#let sm   = 0.50in                     // safety margin from trim edges

// ── background ──────────────────────────────────────────────────────────
#rect(width: 100%, height: 100%, fill: rgb(98, 89, 71))

// ═══════════════════════════════════════════════════════════════════════════
//  BACK COVER  (left panel)
// ═══════════════════════════════════════════════════════════════════════════

// Blurb
#place(top + left, dx: bc-l + sm, dy: 1.00in,
  block(width: tw - sm*2)[
    #set text(fill: luma(205), size: 11pt)
    #set par(first-line-indent: 0em, leading: 0.65em)

    *Every conventional 50 or 60 Hz power grid is held hostage by about a dozen grain-oriented electrical steel mills across roughly ten nations and a three-year global transformer queue. Step grid frequency down to 12 Hz (or 12.5 Hz for 50 Hz regions) and the chokehold breaks: peacetime fleets can run widely traded motor steel while surge builds drop seamlessly to ordinary automotive sheet steel rolled worldwide, tanks fill with domestically grown canola ester, and recovery from substation sabotage compresses from years to days or weeks.*

    #v(0.8em)
    *The saving for America: \$659 billion over thirty years and \$1.64 trillion over sixty, more than its whole transformer fleet costs to buy and power (131% and 163%), with fires, sabotage, data-center delays and blockade counted.*

    #v(0.8em)
    Grounded in 114 years of European 16.7 Hz Bahnstrom low-frequency transmission, _12 Hz Power for Energy Security_ compiles the complete engineering, survivability, institutional, and field blueprint: aging-immune Interstitial-Free sheet-steel metallurgy, fire-resistant natural-ester large power transformers, a full lifecycle comparison against 50/60 Hz GOES and all-DC grids, a phased defence-first and civilian transition roadmap, and a practical field guide for working electricians.

    #v(0.7em)
    The question for any nation is plain: do you want a grid whose backbone you can build, maintain, and repair using materials and trade skills inside your own borders, or one that survives only while overseas mills and fabs stay willing to ship?

    #v(0.5em)
    When the supply chains fail, our power won't.
  ]
)

// Barcode zone: intentionally empty.  KDP places the barcode itself in the lower right
// of the back cover (about 2 x 1.2 in, 0.25 in from the trim edge); anything drawn
// there makes the cover fail upload.  Keep this corner clear of text and artwork.

// ═══════════════════════════════════════════════════════════════════════════
//  SPINE
// ═══════════════════════════════════════════════════════════════════════════

#let spine-text(body, size: 11pt, fill: luma(225), dy: 4.5in, tracking: 0.04em) = {
  let box-w = th - 1.2in
  place(top + left,
    dx: sc - box-w / 2,
    dy: dy,
    rotate(-90deg,
      block(width: box-w,
        align(center + horizon,
          text(fill: fill, size: size, weight: "regular",
               tracking: tracking, hyphenate: false)[#body]
        )
      )
    )
  )
}

#spine-text("12 Hz Power for Energy Security", size: 11pt, dy: 3.45in)
#spine-text("David Walther", size: 9.5pt, fill: luma(165), dy: 7.35in)

// ═══════════════════════════════════════════════════════════════════════════
//  FRONT COVER  (right panel)
// ═══════════════════════════════════════════════════════════════════════════

// Title
#place(top + left, dx: fc-l, dy: 0.55in,
  block(width: tw,
    align(center + horizon,
      text(fill: luma(245), size: 27pt, weight: "regular", tracking: 0.02em)[
        12 Hz Power for Energy Security
      ]
    )
  )
)

// Subtitle — below the title
#place(top + left, dx: fc-l, dy: 1.35in,
  block(width: tw,
    align(center + horizon,
      text(fill: luma(215), size: 15pt, style: "italic")[
        When the Supply Chains Fail, Our Power Won't
      ]
    )
  )
)

// Tagline — below the subtitle
#place(top + left, dx: fc-l, dy: 1.85in,
  block(width: tw,
    align(center + horizon,
      text(fill: luma(205), size: 12pt, weight: "regular", tracking: 0.02em)[
        Keeping the lights on and the water running \
        with 12 / 12.5 Hz commodity-steel AC grids
      ]
    )
  )
)

// Cover art — bronze 12-phasor wheel over hydro dam
#let img-w = tw - sm*2
#place(top + left, dx: fc-l, dy: 3.00in,
  block(width: tw,
    align(center + horizon,
      image("cover.png", width: img-w, fit: "contain")
    )
  )
)

// Author
#place(top + left, dx: fc-l, dy: th - sm - 0.20in,
  block(width: tw,
    align(center + horizon,
      text(fill: luma(185), size: 15pt)[David Walther]
    )
  )
)
