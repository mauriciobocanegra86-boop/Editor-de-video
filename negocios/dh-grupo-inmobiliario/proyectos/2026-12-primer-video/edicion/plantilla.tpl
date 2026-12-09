<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- ARCHIVO GENERADO por generar.py desde plantilla.tpl: editar esos dos y volver a generar. -->
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* Marca DH (marca/estilo.json): rojo + blanco, gris de apoyo; Lato títulos, Outfit textos. */
      :root { --rojo: #c62026; --gris: #5a5957; --blanco: #ffffff; --font-titulos: "Lato"; --font-texto: "Outfit"; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; color: var(--blanco); font-family: var(--font-texto); }
      .toma { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
      #velo { position: absolute; inset: 0; z-index: 20; background: linear-gradient(180deg, rgba(0,0,0,0.35) 0%, rgba(0,0,0,0) 26%, rgba(0,0,0,0) 50%, rgba(0,0,0,0.45) 78%, rgba(0,0,0,0.55) 100%); }
      /* Logo pegado a la esquina superior derecha, más chico */
      #logo { position: absolute; top: 56px; right: 44px; width: 190px; z-index: 40; }
      .sombra { text-shadow: 0 4px 18px rgba(0,0,0,0.55); }
      .arriba, .abajo, .grande, .sub, #gancho { z-index: 30; }

      /* Gancho */
      #gancho { position: absolute; left: 120px; right: 260px; }
      #g-l1 { font-family: var(--font-titulos); font-weight: 900; font-size: 80px; line-height: 0.95; text-transform: uppercase; }
      .pal { display: inline-block; }
      #g-chips { margin-top: 18px; display: flex; gap: 14px; }
      .chip { padding: 8px 18px 10px; border: 3px solid var(--blanco); border-radius: 40px; font-size: 38px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; background: rgba(0,0,0,0.25); }
      #g-caja { display: inline-block; margin-top: 16px; padding: 6px 18px 10px; background: var(--rojo); transform-origin: 0% 50%; }
      #g-l2 { display: block; white-space: nowrap; font-family: var(--font-titulos); font-weight: 900; font-size: 64px; line-height: 1; text-transform: uppercase; }

      /* Bloques de la franja de arriba */
      .arriba { position: absolute; left: 120px; right: 260px; }
      #salle { display: flex; align-items: center; gap: 18px; }
      #salle svg { width: 84px; height: 84px; flex: none; }
      #salle b { display: block; font-family: var(--font-titulos); font-weight: 900; font-size: 62px; line-height: 1; text-transform: uppercase; }
      #salle span { display: block; margin-top: 6px; font-size: 40px; }
      .etiqueta { display: flex; align-items: center; gap: 20px; padding: 14px 30px 14px 18px; background: rgba(90,89,87,0.82); border-radius: 18px; width: fit-content; }
      .etiqueta svg { width: 88px; height: 88px; flex: none; }
      .etiqueta b { display: block; font-size: 50px; font-weight: 700; line-height: 1.05; }
      .etiqueta span { display: block; font-size: 34px; }
      #lm-t { font-family: var(--font-titulos); font-weight: 900; font-size: 84px; text-transform: uppercase; transform-origin: 0% 50%; }
      .titulo { display: inline-block; width: fit-content; padding: 6px 22px 12px; background: var(--rojo); }
      .titulo span { display: inline-block; font-family: var(--font-titulos); font-weight: 900; font-size: 68px; line-height: 1; text-transform: uppercase; }
      .titulo.blanco { background: var(--blanco); } .titulo.blanco span { color: var(--rojo); }
      .titulo { transform-origin: 0% 50%; }

      /* Textos grandes al centro, sobre las tomas de ambientes (sin cara) */
      .grande { position: absolute; left: 120px; right: 192px; top: 640px; height: 560px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }
      .grande .ico { width: 150px; height: 150px; margin-bottom: 10px; }
      .grande b { font-family: var(--font-titulos); font-weight: 900; font-size: 120px; line-height: 1; text-transform: uppercase; }
      .grande b.num { font-size: 300px; letter-spacing: -0.03em; }
      .grande b.num span { font-size: 120px; margin-left: 10px; }
      .grande small { display: inline-block; margin-top: 14px; padding: 6px 22px 10px; background: var(--rojo); font-size: 54px; font-weight: 700; text-transform: uppercase; }

      /* Píldoras de la franja de abajo (un ítem a la vez) */
      .abajo { position: absolute; left: 120px; right: 300px; display: flex; justify-content: center; }
      .pildora { align-items: center; }
      .pildora > svg { width: 64px; height: 64px; flex: none; }
      .pildora > span { display: inline-block; margin-left: -18px; padding: 12px 26px 14px 30px; background: var(--rojo); border-radius: 0 50px 50px 0; font-size: 44px; font-weight: 700; white-space: nowrap; box-shadow: 0 10px 30px rgba(0,0,0,0.35); }
      .pildora > svg { position: relative; z-index: 1; filter: drop-shadow(0 6px 14px rgba(0,0,0,0.35)); }

      /* Subtítulos palabra por palabra (franja de abajo): blancos; la palabra dicha sobre bloque rojo */
      .sub { position: absolute; left: 120px; right: 300px; bottom: 690px; display: flex; flex-wrap: wrap; justify-content: center; align-content: flex-end; gap: 4px 6px; }
      .w { position: relative; display: inline-block; padding: 4px 12px 8px; font-weight: 700; font-size: 62px; line-height: 1; text-transform: uppercase; text-shadow: 0 4px 16px rgba(0,0,0,0.55); }
      .w i { position: absolute; inset: 0; z-index: 0; background: var(--rojo); border-radius: 6px; transform-origin: 0% 50%; }
      .w span { position: relative; z-index: 1; }

      /* Transiciones con paneles de marca */
      .trans { position: absolute; inset: 0; z-index: 60; overflow: hidden; pointer-events: none; }
      .hoja { position: absolute; inset: -10%; }
      .hoja.r { background: var(--rojo); }
      .hoja.g { background: var(--gris); }
      .diagonal .hoja { transform: rotate(-18deg); }
      .disco { position: absolute; left: 50%; top: 50%; width: 2400px; height: 2400px; margin: -1200px 0 0 -1200px; border-radius: 50%; background: var(--rojo); }
      .tira { position: absolute; top: 0; width: 217px; height: 100%; background: var(--rojo); transform-origin: 50% 0%; }

      /* Cierre */
      #cierre { position: absolute; inset: 0; z-index: 70; background: var(--rojo); }
      #c-logo { position: absolute; left: 150px; top: 660px; width: 600px; }
      #c-cta { position: absolute; left: 120px; right: 300px; top: 990px; text-align: center; font-family: var(--font-titulos); font-weight: 900; font-size: 66px; text-transform: uppercase; line-height: 1; }
      #c-dato { position: absolute; left: 120px; right: 300px; top: 1090px; text-align: center; font-size: 42px; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{TOTAL}}" data-width="1080" data-height="1920" data-fps="30">
{{ELEMENTOS}}

      <div id="cierre" class="clip" data-start="{{FIN}}" data-duration="{{CIERRE}}" data-track-index="10" data-track-kind="graphics">
        <img id="c-logo" src="assets/logo-blanco.png" alt="DH Grupo Inmobiliario" />
        <div id="c-cta">Agenda tu visita</div>
        <div id="c-dato">Ciudad La Salle · Bogotá</div>
      </div>
    </div>

    <script>
      const tl = gsap.timeline({ paused: true });
      const ease = "power3.out";

      function salidaIris(sel, t) {
        tl.to(sel, { clipPath: "circle(0% at 50% 45%)", duration: 0.35, ease: "power3.in" }, t);
      }

      function etiqueta(sel, t) {
        tl.fromTo(sel, { x: -80, opacity: 0 }, { x: 0, opacity: 1, duration: 0.4, ease: "back.out(1.6)" }, t);
        tl.fromTo(sel + " svg", { rotation: -25, scale: 0.4 }, { rotation: 0, scale: 1, duration: 0.45, ease: "back.out(2.5)" }, t + 0.1);
      }
      function titulo(sel, t) {
        tl.fromTo(sel, { scaleX: 0 }, { scaleX: 1, duration: 0.35, ease: "expo.out" }, t);
        tl.fromTo(sel + " span", { y: 20, opacity: 0 }, { y: 0, opacity: 1, duration: 0.25, ease: "power2.out" }, t + 0.12);
      }
      // dir: 1 entra desde la derecha, -1 desde la izquierda
      function pildora(sel, t, dir) {
        tl.fromTo(sel + " > span", { x: 260 * dir, opacity: 0 }, { x: 0, opacity: 1, duration: 0.35, ease: "expo.out" }, t);
        tl.fromTo(sel + " > svg", { scale: 0, rotation: -90 }, { scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2.5)" }, t + 0.05);
      }

      function subtitulo(sel, tiempos) {
        gsap.utils.toArray(sel + " .w").forEach((w, k) => {
          const [a, b] = tiempos[k];
          tl.fromTo(w, { y: 22, opacity: 0, scale: 0.9 }, { y: 0, opacity: 1, scale: 1, duration: 0.15, ease: "back.out(2)" }, a);
          const bg = w.querySelector("i");
          tl.fromTo(bg, { scaleX: 0, opacity: 1 }, { scaleX: 1, duration: 0.1, ease: "power2.out" }, a);
          tl.to(bg, { opacity: 0, duration: 0.08 }, Math.max(a + 0.12, b));
        });
      }

      // Transiciones entre clips: el panel cubre el final del clip saliente y descubre el entrante.
      function transicion(sel, forma, t) {
        if (forma === "barrido") {
          tl.fromTo(sel + " .hoja.g", { xPercent: -120 }, { xPercent: 0, duration: 0.28, ease: "power3.in" }, t);
          tl.fromTo(sel + " .hoja.r", { xPercent: -120 }, { xPercent: 0, duration: 0.28, ease: "power3.in" }, t + 0.04);
          tl.to(sel + " .hoja", { xPercent: 120, duration: 0.3, ease: "power3.out", stagger: 0.04 }, t + 0.32);
        }
        if (forma === "diagonal") {
          tl.fromTo(sel + " .hoja", { yPercent: 130 }, { yPercent: 0, duration: 0.28, ease: "power3.in", stagger: 0.05 }, t);
          tl.to(sel + " .hoja", { yPercent: -130, duration: 0.3, ease: "power3.out", stagger: 0.05 }, t + 0.32);
        }
        if (forma === "circulo") {
          tl.fromTo(sel + " .disco", { scale: 0 }, { scale: 1, duration: 0.3, ease: "power3.in" }, t);
          tl.to(sel + " .disco", { clipPath: "circle(0% at 50% 50%)", duration: 0.32, ease: "power3.out" }, t + 0.31);
          tl.set(sel + " .disco", { clipPath: "circle(50% at 50% 50%)" }, t);
        }
        if (forma === "persianas") {
          tl.fromTo(sel + " .tira", { scaleY: 0, transformOrigin: "50% 0%" }, { scaleY: 1, duration: 0.25, ease: "power3.in", stagger: 0.03 }, t);
          tl.to(sel + " .tira", { scaleY: 0, transformOrigin: "50% 100%", duration: 0.28, ease: "power3.out", stagger: 0.03 }, t + 0.33);
        }
      }

      function cierre(t) {
        tl.fromTo("#cierre", { clipPath: "inset(100% 0 0 0)" }, { clipPath: "inset(0% 0 0 0)", duration: 0.45, ease: "expo.inOut" }, t);
        tl.fromTo("#c-logo", { scale: 0.85, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.5, ease }, t + 0.25);
        tl.fromTo("#c-cta", { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease }, t + 0.4);
        tl.fromTo("#c-dato", { y: 20, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease }, t + 0.5);
      }

      tl.fromTo("#logo", { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.4, ease }, 0.15);
      tl.fromTo("#c1", { scale: 1.08 }, { scale: 1.0, duration: 6, ease: "none" }, 0);

{{ANIMACIONES}}

      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
