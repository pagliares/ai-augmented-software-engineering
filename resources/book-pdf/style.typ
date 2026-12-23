// Style of the book PDF (see scripts/book_pdf.py).
#let accent = rgb("#a4551f")
#let graphite = rgb("#1d1d1b")
#let copper = rgb("#e09156")

#set text(hyphenate: true)
#set par(justify: true)
#show link: set text(fill: accent)
#show heading: set text(fill: graphite, hyphenate: false)
#show heading: set par(justify: false)
#show heading.where(level: 1): set text(size: 1.5em)
#show heading.where(level: 1): set block(below: 1.2em)
#show heading.where(level: 2): set text(size: 1.25em)
#show heading.where(level: 2): set block(above: 2em, below: 1em)
#show heading.where(level: 3): set text(size: 1.12em)
#show heading.where(level: 3): set block(above: 1.6em, below: 0.8em)
#show heading.where(level: 4): set block(above: 1.4em, below: 0.7em)
#show table: set par(justify: false)
#show raw: set text(hyphenate: false)

// Status of the section, with the website colors.
#let status(body, color, bg, border) = box(
  fill: bg, stroke: 0.6pt + border, radius: 1em,
  inset: (x: 0.6em), outset: (y: 0.28em),
  text(size: 0.8em, weight: "bold", fill: color, body),
)
#let status-soon(t) = status(t, rgb("#56635f"), rgb("#eef2f0"), rgb("#ccd6d2"))
#let status-draft(t) = status(t, rgb("#7a5200"), rgb("#fff3d6"), rgb("#f0cf85"))
#let status-published(t) = status(t, rgb("#0b5c49"), rgb("#dcf5ec"), rgb("#93d6c0"))

#let cover(title, author, lines, version) = page(
  fill: graphite, numbering: none, margin: (x: 2.8cm, y: 3.5cm),
)[
  #set text(fill: white, hyphenate: false)
  #set par(justify: false)
  #v(4cm)
  #text(size: 34pt, weight: "bold", title)
  #v(0.6cm)
  #line(length: 3.5cm, stroke: 3pt + copper)
  #v(0.6cm)
  #text(size: 16pt, author)
  #v(1fr)
  #set text(size: 11pt, fill: rgb("#cfcfc6"))
  #for l in lines [#l \ ]
  #text(fill: copper, version)
]

#let contents() = {
  show outline.entry.where(level: 1): set block(above: 1.3em)
  show outline.entry.where(level: 1): set text(weight: "bold")
  show link: set text(fill: black)
  outline(title: [Contents], depth: 2, indent: 1.2em)
}
