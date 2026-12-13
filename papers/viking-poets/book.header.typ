// ═══════════════════════════════════════════════════════════════════
//  What the Viking Poets Knew — Typst typesetting source
//  Compile with:  typst compile book.typ book.pdf
// ═══════════════════════════════════════════════════════════════════

#import "@preview/cmarker:0.1.1": render

// ─────────────────────────────────────────────────────────────────
//  METADATA  (edit these before going to print)
// ─────────────────────────────────────────────────────────────────

#let book-title     = "What the Viking Poets Knew"
#let book-subtitle  = "That AI Researchers Need To"
#let book-tagline   = "The beauty of the baud, the poetry of the process"
#let book-author    = "David Walther"
#let book-year      = "2026"
#let book-publisher = "Publisher Name"
#let book-city      = "City"
#let book-isbn      = "000-0-000000-00-0"

// ─────────────────────────────────────────────────────────────────
//  HELPERS
// ─────────────────────────────────────────────────────────────────

// Full title from a Markdown file's first H1 line
#let md-title(src) = {
  let line = src.split("\n").find(l => l.starts-with("# "))
  if line != none { line.slice(2).trim() } else { "" }
}

// Everything after the first H1 (the body text)
#let md-body(src) = {
  let lines = src.split("\n")
  let idx   = lines.position(l => l.starts-with("# "))
  if idx != none { lines.slice(idx + 1).join("\n") } else { src }
}

// Running-header title: strip "Chapter N — " / "Part I — " or, for the
// unnumbered front/back divisions, "Introduction: " / "Conclusion: ".
#let md-short-title(src) = {
  let full  = md-title(src)
  let parts = full.split(" — ")
  if parts.len() > 1 { parts.slice(1).join(" — ") }
  else {
    let cparts = full.split(": ")
    if cparts.len() > 1 { cparts.slice(1).join(": ") } else { full }
  }
}

// Render $...$ from Markdown as native Typst math, so exponents, subscripts,
// radicals and Greek set properly instead of appearing as literal "^2" or "a^b".
// cmarker treats $...$ as plain text unless a callback is supplied.
// Write Typst math syntax inside the dollars, e.g. $z_(n+1) = z_n^2 + c$.
// Use `slash` rather than "/" for an inline solidus: "/" builds a fraction,
// and a backslash-escaped "\/" may be consumed by the Markdown parser first.
#let render-math(body, block: false) = math.equation(
  block: block,
  eval(body, mode: "math"),
)

// Convert Markdown footnotes ([^id] / [^id]: text) to inline Typst footnotes.
// cmarker does not support Markdown footnote syntax, so we preprocess.
// Each [^id]: definition is collected, the definition lines are stripped,
// and each inline [^id] reference is replaced with a <!--raw-typst #footnote(...)-->
// block that cmarker will evaluate as live Typst.
#let process-footnotes(src) = {
  // Collect definitions: [^id]: text-to-end-of-line
  let footnotes = (:)
  for m in src.matches(regex("\[\^([^\]]+)\]: ([^\n]+)")) {
    footnotes.insert(m.captures.at(0), m.captures.at(1).trim())
  }

  // Strip definition lines
  let result = src.replace(regex("\n\[\^[^\]]+\]: [^\n]+"), "")

  // Replace inline [^id] references with raw-typst footnote calls.
  // The footnote body passes through render() so Markdown italics, em-dashes
  // etc. are handled correctly.
  for (id, text) in footnotes {
    let escaped = text.replace("\\", "\\\\").replace("\"", "\\\"")
    result = result.replace(
      "[^" + id + "]",
      "<!--raw-typst #footnote(render(\"" + escaped + "\", h1-level: 0, math: render-math))-->"
    )
  }
  result
}

// Page anchors — for {{page:…}} and {{anchor:…}} tokens resolved by buildabook.
// pgan plants a label at this exact spot; pageof returns its page number.
#let pgan(id) = [#metadata(none)#label("pg-" + id)]
#let pageof(id) = context {
  str(counter(page).at(locate(label("pg-" + id))).first())
}

// Chapter argument: centered italic index of the chapter's topics,
// typeset between the chapter title and the body text.
// Called from <!--raw-typst #chapter-argument[...]--> in Markdown.
#let chapter-argument(content) = {
  v(-0.9in)   // pull back against the 1in heading gap
  align(center,
    text(size: 10.5pt, style: "italic",
      par(first-line-indent: 0em, leading: 1.5em, content)
    )
  )
  v(0.6in)    // restore space before body text
}

// Licence clauses (Appendix: The Licence): a lettered or numbered item with a
// hanging label, indented one step per level; licpara continues the item above.
#let licitem(level, label, body) = {
  pad(left: (level - 1) * 1.7em, par(first-line-indent: 0em, hanging-indent: 1.7em, spacing: 0.7em)[#box(width: 1.7em)[#label]#body])
}
#let licpara(level, body) = {
  pad(left: level * 1.7em, par(first-line-indent: 0em, spacing: 0.7em, body))
}

// ─────────────────────────────────────────────────────────────────
//  STATE
// ─────────────────────────────────────────────────────────────────

// Current chapter's short title, used in recto running headers
#let running-title = state("running-title", "")

// ─────────────────────────────────────────────────────────────────
//  PAGE GEOMETRY  (6 × 9 in trade paperback)
// ─────────────────────────────────────────────────────────────────

#set page(
  width:  6in,
  height: 9in,
  margin: (top: 0.875in, bottom: 0.875in, inside: 1in, outside: 0.75in),
)

// ─────────────────────────────────────────────────────────────────
//  TYPOGRAPHY
// ─────────────────────────────────────────────────────────────────

#set text(font: "EB Garamond", size: 12pt, lang: "en")
#set par(justify: true, leading: 0.65em, first-line-indent: 1.5em)
#set strong(delta: 300)

// ─────────────────────────────────────────────────────────────────
//  ELEMENT STYLES
// ─────────────────────────────────────────────────────────────────

// Footnotes ── small, separated, flush-left
#set footnote.entry(
  separator: pad(bottom: 4pt, line(length: 33%, stroke: 0.4pt)),
  gap: 0.65em,
  indent: 0em,
)
#show footnote.entry: set text(size: 10pt)
#show footnote.entry: set par(first-line-indent: 0em, leading: 0.55em)

// Section breaks ── cmarker renders --- as line(length: 100%)
// Replace with a centred floral ornament
#show line: _ => [
  #v(0.9em)
  #align(center)[#text(size: 14pt)[❧]]
  #v(0.9em)
]

// Block quotes (intro epigraph, pull quotes)
#show quote.where(block: true): it => pad(
  top: 0.8em, bottom: 0.8em,
  left: 2em, right: 2em,
  par(
    first-line-indent: 0em,
    text(style: "italic", it.body)
  )
)

// H1 ── chapter / introduction title
// "Chapter N: Title" already in the string; just centre it large.
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  v(1.5in)
  align(center,
    text(size: 22pt, weight: "regular", tracking: 0.02em, it.body)
  )
  v(1in)
}

// H2 ── section headings (rare; kept for completeness)
#show heading.where(level: 2): it => block(
  above: 1.4em, below: 0.6em,
  text(size: 13pt, style: "italic", weight: "regular", it.body)
)

// ─────────────────────────────────────────────────────────────────
//  BODY-PAGE TEMPLATE  (running headers + Arabic page numbers)
// ─────────────────────────────────────────────────────────────────

#let body-pages(doc) = {
  set page(
    header: context {
      // Suppress header on chapter-opening pages
      // (those pages begin with a heading, so the header runs blank
      //  if we simply check whether the first element on the page
      //  is a heading — Typst handles this via weak pagebreaks.)
      let n = counter(page).at(here()).first()
      set text(size: 9pt, tracking: 0.06em)
      if calc.odd(n) {
        align(right, smallcaps(running-title.at(here())))
      } else {
        align(left, smallcaps(book-title))
      }
    },
    footer: context {
      let n = counter(page).at(here()).first()
      align(center, text(size: 10pt, str(n)))
    },
    numbering: "1",
  )
  doc
}

// Verse quotation. Markdown collapses soft line breaks inside a blockquote,
// so quoted poetry is passed through raw-typst instead, with "\\" ending each
// line. Called from <!--raw-typst #verse-quote[...]--> in Markdown.
#let verse-quote(body) = block(
  above: 1.3em, below: 1.3em,
  pad(left: 2.2em, right: 1.2em,
    text(size: 11pt, style: "italic",
      par(first-line-indent: 0em, justify: false, leading: 0.75em, body)
    )
  )
)

// ─────────────────────────────────────────────────────────────────
//  PLATES  (figures and colour plates)
// ─────────────────────────────────────────────────────────────────
//
//  Images live in plates/ as PNG, JPEG, GIF, or SVG. For print, supply
//  raster art at ~300 dpi at final printed size: a full-page plate on
//  this 5.5x8.5in trim wants roughly 1500x2300 px. SVG is preferable
//  for anything line-based (the dragon curve, the Koch snowflake),
//  since it stays sharp at any size and costs almost nothing.
//
//  Generate the fractals rather than sourcing them: a rendered
//  Mandelbrot or Barnsley fern is an original work with no rights
//  attached, and a found one almost always has an author.
//
//  #plate("plates/fern.png")[Barnsley's fern.][Four affine maps.]
//    -> full-page plate on its own recto, caption below.
//  #inline-plate("plates/dragon.svg", 70%)[The Heighway dragon.]
//    -> figure set in the text column at 70% of measure.

#let plate(path, title, caption) = {
  pagebreak(to: "odd", weak: true)
  set page(header: none, footer: none, numbering: none)
  align(center + horizon, block(width: 100%, {
    image(path, width: 100%, fit: "contain")
    v(1.2em)
    text(size: 10.5pt, style: "italic", title)
    if caption != none {
      v(0.4em)
      text(size: 9.5pt, caption)
    }
  }))
  pagebreak(weak: true)
}

#let inline-plate(path, width, caption) = {
  figure(
    image(path, width: width),
    caption: text(size: 9.5pt, caption),
    kind: image,
    supplement: [Figure],
  )
}

// ─────────────────────────────────────────────────────────────────
//  CHAPTER INCLUDE
// ─────────────────────────────────────────────────────────────────

// buildabook passes the structural kind explicitly from outline.txt:
//   #chapter("file.md")               — chapter/appendix/division (TOC level 1)
//   #chapter("file.md", toc: false)   — omit from the outline
// Filenames carry no structural meaning.
#let chapter(path, token: none, part: false, toc: true) = {
  let src        = read(path)
  let full-title = md-title(src)
  let short      = md-short-title(src)
  let body       = md-body(src)

  // Update running header before the heading so it's live on the
  // opening page and every page that follows.
  running-title.update(short)

  // Proper Typst heading → feeds #outline() automatically
  heading(level: 1, outlined: toc, numbering: none)[#full-title]

  // Plant a page anchor so {{page:…}} tokens resolve to this page.
  if token != none {
    pgan(token.split(":").last())
  }

  // Render Markdown body; pass render into scope so the footnote
  // <!--raw-typst --> blocks can call render() for their own content.
  render(
    process-footnotes(body),
    math: render-math,
    scope: (
      render: render,
      pgan: pgan,
      pageof: pageof,
      chapter-argument: chapter-argument,
      licitem: licitem,
      licpara: licpara,
      render-math: render-math,
      verse-quote: verse-quote,
    ),
  )
}

// ═════════════════════════════════════════════════════════════════
//  FRONT MATTER
// ═════════════════════════════════════════════════════════════════

// ── Half-title ────────────────────────────────────────────────────

#page(header: none, footer: none, numbering: none)[
  #v(2.5in)
  #align(center,
    text(size: 18pt, weight: "regular", tracking: 0.03em, book-title)
  )
]

// ── Blank verso ───────────────────────────────────────────────────

#page(header: none, footer: none, numbering: none)[]

// ── Full title page ───────────────────────────────────────────────

#page(header: none, footer: none, numbering: none)[
  #v(1.5in)
  #align(center)[
    #text(size: 30pt, weight: "regular", tracking: 0.02em, book-title)
    #v(0.6em)
    #text(size: 16pt, style: "italic", weight: "regular", book-subtitle)
    #v(1.4em)
    #line(length: 2.2in, stroke: 0.4pt)
    #v(1.1em)
    #text(size: 12pt, weight: "regular", tracking: 0.04em, book-tagline)
    #v(2.8em)
    #text(size: 13pt, book-author)
    #v(1fr)
    #text(size: 11pt)[#book-publisher #sym.dot.c #book-city]
    #v(0.6in)
  ]
]

// ── Copyright ─────────────────────────────────────────────────────

#page(header: none, footer: none, numbering: none)[
  #v(1fr)
  #set text(size: 10pt)
  #set par(first-line-indent: 0em, leading: 0.8em)

  Copyright #sym.copyright #book-year by #book-author. This work is licensed
  under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0
  International License (CC BY-NC-ND 4.0),
  https://creativecommons.org/licenses/by-nc-nd/4.0/. It may be shared,
  unchanged and with credit, for non-commercial purposes. Commercial
  publication, including any paper edition for sale, is reserved to the
  copyright holder. The full licence text is in the last appendix.

  #v(0.8em)

  First edition, #book-year

  #v(0.8em)

  ISBN #book-isbn

  #v(0.8em)

  Typeset in EB Garamond using Typst. \
  Printed in Canada.
]

// ── Epigraph ──────────────────────────────────────────────────────

#page(header: none, footer: none, numbering: none)[
  #v(3in)
  #align(center)[
    #set text(size: 11pt, style: "italic")
    #set par(first-line-indent: 0em, leading: 1.1em)
    To make a machine think like ourselves, \
    first we must truly see ourselves.
  ]
]

// ── Table of contents ─────────────────────────────────────────────

#set page(
  header: none,
  footer: context {
    align(center,
      text(size: 10pt, counter(page).display("i"))
    )
  },
  numbering: "i",
)

#counter(page).update(1)

#v(0.5in)
#align(center,
  text(size: 14pt, tracking: 0.18em, upper[Contents])
)
#v(0.7in)

#show outline.entry: set text(size: 11pt)
#show outline.entry: set par(first-line-indent: 0em, leading: 1.6em)

#outline(
  title: none,
  depth: 1,
  indent: 0em,
)

// ═════════════════════════════════════════════════════════════════
//  BODY
// ═════════════════════════════════════════════════════════════════

#show: body-pages
#counter(page).update(1)

// Chapter list appended below by buildabook — DO NOT EDIT BELOW THIS LINE
