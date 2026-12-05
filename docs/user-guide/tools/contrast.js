/* Inspect rendered text, including inputs, on its computed background. Screenshot pixels are artwork. */
() => {
  function channels(color) { return (color.match(/[\d.]+/g) || []).map(Number); }
  function luminance(rgb) {
    return rgb.slice(0,3).map(v => {
      v /= 255;
      return v <= .04045 ? v/12.92 : ((v+.055)/1.055)**2.4;
    }).reduce((v,c,i) => v+c*[.2126,.7152,.0722][i],0);
  }
  const errors = [];
  let checked = 0;
  const body = document.body;
  for (const el of body.querySelectorAll('a,button,summary,input,h1,h2,h3,h4,p,li,td,th,dt,dd,figcaption,mark,span,div,code,label,strong,em,legend,small')) {
    if (!el.checkVisibility({visibilityProperty:true,opacityProperty:true}) || !el.getClientRects().length ||
        el.closest('.sr-only, [hidden]')) continue;
    const own = [...el.childNodes].filter(n => n.nodeType === Node.TEXT_NODE).map(n => n.textContent.trim()).join('');
    if (!own && !el.matches('input[type=text],input[type=search],input[type=number]')) continue;
    const computed = getComputedStyle(el);
    const foreground = channels(computed.color);
    let bg = [255,255,255], trail = [];
    for (let a=el; a; a=a.parentElement) trail.push(getComputedStyle(a));
    for (const s of trail.reverse()) {
      const c = channels(s.backgroundColor);
      const alpha = c[3] ?? 1;
      bg = bg.map((v,i) => (1-alpha)*v+alpha*c[i]);
      // Composite each gradient over lower layers, including translucent grid lines.
      for (const layer of s.backgroundImage.split(/,\s*(?=(?:linear|radial)-gradient\()/).reverse()) {
        const stops = layer.match(/rgba?\([^)]+\)/g);
        if (!stops) continue;
        const candidates = stops.map(channels).map(c =>
          bg.map((value, i) => value * (1 - (c[3] ?? 1)) + c[i] * (c[3] ?? 1)));
        const fg = luminance(foreground);
        const ratio = rgb => (Math.max(fg,luminance(rgb))+.05)/(Math.min(fg,luminance(rgb))+.05);
        bg = candidates.sort((a,b) => ratio(a)-ratio(b))[0];
      }
    }
    const size = parseFloat(computed.fontSize);
    const limit = size >= 24 || (size >= 18.66 && +computed.fontWeight >= 700) ? 3 : 4.5;
    const values = [luminance(foreground),luminance(bg)].sort((a,b)=>b-a);
    const ratio = (values[0]+.05)/(values[1]+.05);
    checked++;
    if (ratio < limit) errors.push([own.slice(0,50),ratio.toFixed(2),limit,el.className]);
  }
  return {checked,errors};
}
