-- Adapts the website text to the book PDF (see scripts/book_pdf.py):
-- links between sections become internal, links to the rest of the website
-- become full addresses, and status marks get the website colors.
local site = ""

local function typst_string(s)
  return '"' .. s:gsub("\\", "\\\\"):gsub('"', '\\"') .. '"'
end

local function Link(el)
  local target = el.target
  if target:match("^%a[%w+.-]*:") or target:match("^#") then return nil end
  -- Another book section: "1-2-name.qmd" or "1-2-name.qmd#anchor".
  local ch, sec, anchor = target:match("^(%d+)%-(%d+)%-[^/#]*%.qmd#?(.*)$")
  if ch then
    el.target = anchor ~= "" and "#" .. anchor or "#book-" .. ch .. "-" .. sec
    return el
  end
  -- Another page of the website. Paths start at book/.
  local path = target:match("^%.%./(.*)$") or target:match("^/(.*)$") or "book/" .. target
  el.target = site .. path:gsub("%.qmd", ".html", 1)
  return el
end

local function Span(el)
  for _, kind in ipairs({ "soon", "draft", "published" }) do
    if el.classes:includes("status-" .. kind) then
      return pandoc.RawInline("typst",
        "#status-" .. kind .. "(" .. typst_string(pandoc.utils.stringify(el)) .. ")")
    end
  end
end

return {
  { Meta = function(m) site = pandoc.utils.stringify(m["site-address"]) end },
  { Link = Link, Span = Span },
}
