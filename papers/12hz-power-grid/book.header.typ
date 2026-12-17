// 12 Hz Power for Energy Security — Typst template for buildabook
// Contract: book-title, running-title, fm-pages, body-pages,
//           chapter(path, token, part, toc), pgan(id), pageof(id), cmarker render.
// buildabook appends one #chapter(...) call per outline entry below the marker.

#import "@preview/cmarker:0.1.8": render

#let book-title     = "12 Hz Power for Energy Security"
#let book-subtitle  = "When the Supply Chains Fail, Our Power Won't"
#let book-tagline   = "Keeping the lights on and the water running with 12 Hz / 12.5 Hz commodity-steel AC grids"
#let book-author    = "David Walther"
#let book-year      = "2026"

#set document(title: book-title, author: book-author)

#let pgan(id) = [#metadata(none)#label("pg-" + id)]
#let pageof(id) = context {
  str(counter(page).at(locate(label("pg-" + id))).first())
}
#let licitem(level, label, body) = {
  pad(left: (level - 1) * 1.7em, par(first-line-indent: 0em, hanging-indent: 1.7em, spacing: 0.7em)[#box(width: 1.7em)[#label]#body])
}
#let licpara(level, body) = {
  pad(left: level * 1.7em, par(first-line-indent: 0em, spacing: 0.7em, body))
}

#let md-title(src) = {
  let line = src.split("\n").find(l => l.starts-with("# "))
  if line != none { line.slice(2).trim() } else { "" }
}
#let md-body(src) = {
  let lines = src.split("\n")
  let idx   = lines.position(l => l.starts-with("# "))
  if idx != none { lines.slice(idx + 1).join("\n") } else { src }
}
#let md-short-title(src) = {
  let full  = md-title(src)
  let parts = full.split(" — ")
  if parts.len() > 1 { parts.slice(1).join(" — ") } else { full }
}

#let running-title = state("running-title", "")

#set page(
  width: 6in,
  height: 9in,
  margin: (top: 0.8in, bottom: 0.8in, inside: 0.9in, outside: 0.65in),
)
#set text(font: ("Liberation Serif", "EB Garamond", "DejaVu Serif"), size: 10.5pt, lang: "en")
#set par(justify: true, leading: 0.62em, spacing: 0.78em)
#set list(indent: 0.8em, body-indent: 0.5em)
#show raw: set text(font: ("Liberation Mono", "DejaVu Sans Mono"), size: 0.84em)
#show raw.where(block: true): it => block(
  width: 100%,
  fill: luma(246),
  inset: 7pt,
  radius: 2pt,
  breakable: true,
  text(size: 8.2pt, it),
)
#set table(stroke: 0.4pt + luma(150), inset: (x: 4.5pt, y: 3.5pt))
#show table: set text(size: 8.6pt)
#show table: set par(justify: false, leading: 0.5em)
#show table: set block(above: 0.9em, below: 0.9em)
#set line(stroke: 0.4pt + luma(180))
#show quote.where(block: true): it => block(
  width: 100%,
  inset: (left: 10pt, top: 6pt, bottom: 6pt, right: 8pt),
  stroke: (left: 2pt + luma(120)),
  fill: luma(249),
  breakable: true,
  text(size: 9.8pt, it.body),
)
#show link: set text(fill: rgb("#1a4f8b"))

// Part heading (level 1): starts a new page with a clean banner
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  v(0.5in)
  block(
    width: 100%,
    below: 0.35in,
    stroke: (bottom: 1.2pt + luma(60)),
    inset: (bottom: 8pt),
    text(size: 20pt, weight: "bold", tracking: 0.01em, it.body),
  )
}
// Major section (markdown ## -> level 2 when rendered inside a Part)
#show heading.where(level: 2): it => block(
  above: 1.4em,
  below: 0.55em,
  sticky: true,
  text(size: 13pt, weight: "bold", it.body),
)
// Subsection (markdown ### -> level 3)
#show heading.where(level: 3): it => block(
  above: 1.15em,
  below: 0.45em,
  sticky: true,
  text(size: 11.2pt, weight: "bold", it.body),
)
// Sub-subsection (markdown #### -> level 4)
#show heading.where(level: 4): it => block(
  above: 0.95em,
  below: 0.35em,
  sticky: true,
  text(size: 10.5pt, style: "italic", weight: "bold", it.body),
)

#let body-pages(doc) = {
  set page(
    header: context {
      let n = counter(page).at(here()).first()
      set text(size: 8.5pt, tracking: 0.04em, fill: luma(80))
      if calc.odd(n) {
        align(right, smallcaps(running-title.at(here())))
      } else {
        align(left, smallcaps(book-title))
      }
    },
    footer: context {
      align(center, text(size: 9.5pt, str(counter(page).at(here()).first())))
    },
    numbering: "1",
  )
  doc
}

#let fm-pages(doc) = {
  set page(
    header: none,
    footer: context {
      align(center, text(size: 9.5pt, counter(page).display("i")))
    },
    numbering: "i",
  )
  doc
}

#let chapter(path, token: none, part: false, toc: true) = {
  let src = read(path)
  running-title.update(md-short-title(src))
  heading(level: 1, outlined: toc, numbering: none)[#md-title(src)]
  if token != none { pgan(token.split(":").last()) }
  render(
    md-body(src),
    h1-level: 1,
    scope: (render: render, pgan: pgan, pageof: pageof, licitem: licitem, licpara: licpara),
  )
}

// Title page
#page(header: none, footer: none, numbering: none)[
  #v(2.3in)
  #align(center)[
    #text(size: 28pt, weight: "bold", tracking: 0.01em, book-title)
    #v(0.6em)
    #text(size: 14pt, style: "italic", book-subtitle)
    #v(1.1em)
    #line(length: 2.4in, stroke: 0.5pt + luma(100))
    #v(1.1em)
    #text(size: 10.5pt, tracking: 0.03em, book-tagline)
    #v(2.8em)
    #text(size: 13.5pt, book-author)
    #v(0.4em)
    #text(size: 10.5pt, fill: luma(90), book-year)
  ]
]

// Copyright & edition page
#page(header: none, footer: none, numbering: none)[
  #v(1fr)
  #set text(size: 9.5pt)
  #set par(first-line-indent: 0em, leading: 0.7em)
  Copyright #sym.copyright #book-year by #book-author. This work is licensed under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0), https://creativecommons.org/licenses/by-nc-nd/4.0/. It may be shared, unchanged and with credit, for non-commercial purposes. Commercial publication, including any paper edition for sale, is reserved to the copyright holder. The full legal text appears in Appendix C.

  Compiled into a single volume with `buildabook` and typeset with Typst. Each paper in the 12 Hz series occupies its own Part with cross-referenced section identifiers.
]

#show: fm-pages
#counter(page).update(1)
#v(0.15in)
#align(center, text(size: 14pt, tracking: 0.16em, upper[Contents]))
#v(0.25in)
#show outline.entry.where(level: 1): set text(weight: "bold")
#show outline.entry: set par(first-line-indent: 0em, leading: 0.80em)
#outline(title: none, depth: 2, indent: 1.2em)

// {{FRONT-MATTER}}

#show: body-pages
#counter(page).update(1)

// Chapter list appended below by buildabook — DO NOT EDIT BELOW THIS LINE
