-- Level-3 headings label items inside a slide (cards, steps, columns).
-- Pandoc would turn a div that starts with a heading into a nested <section>,
-- which Reveal.js reads as an extra vertical slide, so they become plain blocks.
function Header(el)
  if el.level == 3 then
    return pandoc.Div(
      { pandoc.Plain(el.content) },
      pandoc.Attr("", { "item-title" }, { role = "heading", ["aria-level"] = "3" })
    )
  end
end
