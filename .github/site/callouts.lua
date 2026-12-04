-- Turn Obsidian callouts (> [!type] Title / > [!type]- Title) into HTML.
-- Foldable ones (- or +) become <details>, so quiz answers stay collapsed.

local function esc(s)
  return (s:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;"))
end

function BlockQuote(el)
  local first = el.content[1]
  if not first or (first.t ~= "Para" and first.t ~= "Plain") then return nil end
  local inl = first.content
  if #inl == 0 or inl[1].t ~= "Str" then return nil end
  local kind, fold, rest = inl[1].text:match("^%[!([%w%-]+)%]([%+%-]?)(.*)$")
  if not kind then return nil end
  kind = kind:lower()

  -- Title: the inlines after the marker, up to the first line break.
  local title, body, i = pandoc.Inlines{}, pandoc.Inlines{}, 2
  if rest ~= "" then title:insert(pandoc.Str(rest)) end
  while i <= #inl and inl[i].t ~= "SoftBreak" and inl[i].t ~= "LineBreak" do
    title:insert(inl[i]); i = i + 1
  end
  for j = i + 1, #inl do body:insert(inl[j]) end
  while #title > 0 and title[1].t == "Space" do title:remove(1) end

  local title_html
  if #title == 0 then
    title_html = esc(kind:sub(1, 1):upper() .. kind:sub(2))
  else
    title_html = pandoc.write(pandoc.Pandoc({pandoc.Plain(title)}), "html", {html_math_method = "katex"})
  end

  local blocks = pandoc.Blocks{}
  if #body > 0 then blocks:insert(pandoc.Para(body)) end
  for j = 2, #el.content do blocks:insert(el.content[j]) end

  local out = pandoc.Blocks{}
  if fold ~= "" then
    out:insert(pandoc.RawBlock("html", '<details class="callout callout-' .. kind .. '"' ..
      (fold == "+" and " open" or "") .. '><summary class="callout-title">' .. title_html .. "</summary>"))
    out:insert(pandoc.RawBlock("html", '<div class="callout-content">'))
    out:extend(blocks)
    out:insert(pandoc.RawBlock("html", "</div></details>"))
  else
    out:insert(pandoc.RawBlock("html", '<div class="callout callout-' .. kind ..
      '"><div class="callout-title">' .. title_html .. '</div><div class="callout-content">'))
    out:extend(blocks)
    out:insert(pandoc.RawBlock("html", "</div></div>"))
  end
  return out
end

-- Mermaid diagrams: hand the source to mermaid.js untouched.
function CodeBlock(el)
  if el.classes:includes("mermaid") then
    return pandoc.RawBlock("html", '<pre class="mermaid">' .. esc(el.text) .. "</pre>")
  end
end

-- "- [ ] item" checklists: pandoc renders a box character; make it a real checkbox.
function Str(el)
  if el.text == "☐" then return pandoc.RawInline("html", '<input type="checkbox">') end
  if el.text == "☒" then return pandoc.RawInline("html", '<input type="checkbox" checked>') end
end
