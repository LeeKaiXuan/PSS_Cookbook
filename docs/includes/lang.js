// Stay on the same page and section when the reader switches the language: both languages use the
// same paths and anchors, and the Chinese site is in zh/ of the English one.
(function() {
  const base = JSON.parse(document.getElementById("__config").textContent).base
  const root = new URL(base.replace(/\/?$/, "/"), location)
  document.addEventListener("click", function(event) {
    const link = event.target.closest("a.md-select__link[hreflang]")
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey) return
    event.preventDefault()
    event.stopPropagation()
    if (link.hreflang === document.documentElement.lang) return
    const other = new URL(link.hreflang === "en" ? "../" : "zh/", root)
    location.href = other + location.pathname.slice(root.pathname.length) + location.hash
  }, true)
})()
