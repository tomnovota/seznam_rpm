-- Layout fixes for the PDF export: column widths for the proposal tables (pandoc gives long pipe tables equal columns)
-- Matches tables by column count, so the Markdown stays untouched.
local WIDTHS = {
  [6] = {0.24, 0.13, 0.17, 0.13, 0.11, 0.22},  -- signal weights
  [3] = {0.26, 0.26, 0.48},                    -- query types / ideal top 3
}
function Table(t)
  local n = #t.colspecs
  local w = WIDTHS[n]
  if n == 2 then  -- risk table and "where the numbers come from"
    w = {0.5, 0.5}
  end
  if w then
    for i, cs in ipairs(t.colspecs) do t.colspecs[i] = {cs[1], w[i]} end
  end
  return t
end

-- Let long inline code (file paths) break after "/" and "_" instead of running into the margin.
function Code(c)
  if FORMAT:match("latex") and (c.text:find("/") or #c.text > 18) then
    local esc = c.text:gsub("\\", "\\textbackslash{}"):gsub("([#$%%&{}])", "\\%1"):gsub("_", "\\_")
    esc = esc:gsub("/", "/\\allowbreak{}"):gsub("\\_", "\\_\\allowbreak{}")
    return pandoc.RawInline("latex", "\\texttt{" .. esc .. "}")
  end
end
