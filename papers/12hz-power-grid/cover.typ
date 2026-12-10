// Print cover — 12 Hz Power for Energy Security
// 6x9 in trade paperback, single integrated spread, Lulu-compatible
// Compile: typst compile cover.typ 12hz-power-grid-cover.pdf

#let tw = 6.00in   // trim width (one panel)
#let th = 9.00in   // trim height
#let sw = 0.32in   // spine width (125 pp, 50# cream; confirm against printer spec)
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

    *Every conventional 50 or 60 Hz power grid is held hostage by roughly thirteen grain-oriented electrical steel mills across ten nations and a three-year global transformer queue. Step grid frequency down to 12 Hz (or 12.5 Hz for 50 Hz regions) and the chokehold breaks: permanent transformer cores wind from ordinary automotive sheet steel rolled worldwide, tanks fill with domestically grown canola ester, and recovery from substation sabotage compresses from months to days.*

    #v(0.8em)
    Grounded in 114 years of European 16.7 Hz Bahnstrom low-frequency transmission, _12 Hz Power for Energy Security_ compiles the complete engineering, survivability, institutional, and field blueprint: aging-immune Interstitial-Free sheet-steel metallurgy, fire-resistant natural-ester large power transformers, an unsentimental comparison against all-DC grids, a phased defence-first and civilian transition roadmap, and a practical field guide for working electricians.

    #v(0.7em)
    The question for any nation is plain: do you want a grid whose backbone you can build, maintain, and repair using materials and trade skills inside your own borders, or one that survives only while overseas mills and fabs stay willing to ship?

    #v(0.5em)
    When the supply chains fail, our power won't.
  ]
)

// ISBN
#let isbn-x = bc-l + tw - sm - 1.8in
#let isbn-y = th - sm - 1.0in
#place(top + left, dx: isbn-x, dy: isbn-y,
  rect(width: 1.8in, height: 0.9in, stroke: 0.5pt + luma(160)))
#place(top + left, dx: isbn-x, dy: isbn-y + 0.20in,
  block(width: 1.8in,
    align(center + horizon,
      text(fill: luma(160), size: 8pt, font: "Liberation Sans")[
        ISBN 978-0-000000-00-0 \
        9 0 0 0 0
      ]
    )
  )
)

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

// ═══════════════════════════════════════════════════════════════════════════
//  CROP MARKS
// ═══════════════════════════════════════════════════════════════════════════

#let mk-len = 0.16in
#let mk-lw  = 0.4pt

#let crop(x, y, hd, vd) = {
  let hx = if hd == -1 { x - mk-len } else { x }
  place(top + left, dx: hx, dy: y, line(length: mk-len, stroke: mk-lw, angle: 0deg))
  let vy = if vd == -1 { y - mk-len } else { y }
  place(top + left, dx: x, dy: vy, line(length: mk-len, stroke: mk-lw, angle: 90deg))
}

#crop(bc-l,        bd,      -1, -1)
#crop(bc-l + tw,   bd,       1, -1)
#crop(bc-l,        bd + th, -1,  1)
#crop(bc-l + tw,   bd + th,  1,  1)
#crop(fc-l,        bd,      -1, -1)
#crop(fc-l + tw,   bd,       1, -1)
#crop(fc-l,        bd + th, -1,  1)
#crop(fc-l + tw,   bd + th,  1,  1)

// fold guides (dashed lines at spine edges)
#let fold(x) = {
  place(top + left, dx: x, dy: bd,
    line(length: th,
         stroke: (paint: luma(160), dash: "dashed", thickness: 0.3pt),
         angle: 90deg))
}
#fold(bc-l + tw)
#fold(fc-l)
