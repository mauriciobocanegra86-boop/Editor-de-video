<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- ARCHIVO GENERADO por generar.py desde plantilla.tpl: editar plantilla.tpl y volver a generar. -->
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* Marca DH (marca/estilo.json): rojo + blanco, gris de apoyo; Lato títulos, Outfit textos. */
      :root { --rojo: #c62026; --gris: #5a5957; --blanco: #ffffff; --font-titulos: "Lato"; --font-texto: "Outfit"; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; color: var(--blanco); font-family: var(--font-texto); }
      .toma { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
      #velo { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0.30) 0%, rgba(0,0,0,0) 20%, rgba(0,0,0,0) 42%, rgba(0,0,0,0.50) 75%, rgba(0,0,0,0.60) 100%); }
      #logo { position: absolute; top: 300px; right: 192px; width: 230px; }
      .sombra { text-shadow: 0 4px 18px rgba(0,0,0,0.55); }

      /* Gancho */
      #gancho { position: absolute; left: 120px; right: 260px; top: 400px; }
      #g-l1 { font-family: var(--font-titulos); font-weight: 900; font-size: 76px; line-height: 0.95; text-transform: uppercase; }
      #g-chips { margin-top: 18px; display: flex; gap: 14px; }
      .chip { padding: 8px 18px 10px; border: 3px solid var(--blanco); border-radius: 40px; font-size: 38px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; background: rgba(0,0,0,0.25); }
      #g-caja { display: inline-block; margin-top: 16px; padding: 6px 18px 10px; background: var(--rojo); transform-origin: 0% 50%; }
      #g-l2 { display: block; white-space: nowrap; font-family: var(--font-titulos); font-weight: 900; font-size: 64px; line-height: 1; text-transform: uppercase; }

      /* Subtítulos palabra por palabra: blancos; la palabra que se dice, sobre bloque rojo */
      .sub { position: absolute; left: 120px; right: 300px; bottom: 690px; align-content: flex-end; display: flex; flex-wrap: wrap; justify-content: center; gap: 4px 6px; }
      .w { position: relative; display: inline-block; padding: 4px 12px 8px; font-weight: 700; font-size: 62px; line-height: 1; text-transform: uppercase; text-shadow: 0 4px 16px rgba(0,0,0,0.55); }
      .w i { position: absolute; inset: 0; z-index: 0; background: var(--rojo); border-radius: 6px; transform-origin: 0% 50%; }
      .w span { position: relative; z-index: 1; }

      /* Datos del recorrido (arriba del cuerpo) */
      .dato { position: absolute; left: 120px; right: 300px; top: 640px; }
      #salle { display: flex; align-items: center; gap: 18px; }
      #salle svg { width: 84px; height: 84px; flex: none; }
      #salle b { display: block; font-family: var(--font-titulos); font-weight: 900; font-size: 64px; line-height: 1; text-transform: uppercase; }
      #salle span { display: block; margin-top: 6px; font-size: 40px; }
      #m2-num { font-family: var(--font-titulos); font-weight: 900; font-size: 170px; line-height: 0.9; letter-spacing: -0.02em; }
      #m2-num sup { font-size: 80px; vertical-align: top; position: relative; top: 14px; }
      #m2-raya { margin-top: 14px; width: 260px; height: 12px; background: var(--rojo); transform-origin: 0% 50%; }
      #cort { display: flex; align-items: center; gap: 18px; padding: 14px 26px 16px 16px; background: var(--rojo); border-radius: 60px; width: fit-content; }
      #cort svg { width: 72px; height: 72px; flex: none; }
      #cort span { font-size: 46px; font-weight: 700; }
      #cort-kicker { font-family: var(--font-titulos); font-weight: 900; font-size: 64px; text-transform: uppercase; margin-bottom: 16px; }

      /* Etiqueta de ambiente: ícono blanco + punto y línea roja (manual: "Espacios") */
      .amb { position: absolute; left: 120px; top: 930px; display: flex; align-items: center; gap: 22px; padding: 14px 30px 14px 18px; background: rgba(90,89,87,0.78); border-radius: 18px; }
      .amb svg { width: 96px; height: 96px; flex: none; }
      .amb-linea { position: absolute; left: 70px; top: -40px; width: 2px; height: 40px; background: var(--rojo); transform-origin: 50% 100%; }
      .amb-punto { position: absolute; left: 62px; top: -58px; width: 18px; height: 18px; border-radius: 50%; background: var(--rojo); }
      .amb-txt { font-weight: 700; font-size: 54px; line-height: 1.05; text-shadow: 0 4px 16px rgba(0,0,0,0.55); }
      .amb-txt small { display: block; font-weight: 400; font-size: 36px; }

      /* Listas (zonas comunes, ubicación): crecen hacia arriba desde el borde de la zona segura */
      .lista { position: absolute; left: 120px; right: 300px; bottom: 680px; display: flex; flex-direction: column; align-items: flex-start; gap: 16px; }
      .l-tit { display: inline-block; padding: 6px 20px 10px; background: var(--rojo); transform-origin: 0% 50%; margin-bottom: 6px; }
      .l-tit span { display: block; font-family: var(--font-titulos); font-weight: 900; font-size: 60px; text-transform: uppercase; line-height: 1; }
      .item { display: flex; align-items: center; gap: 18px; font-size: 46px; font-weight: 700; text-shadow: 0 4px 16px rgba(0,0,0,0.6); }
      .item svg { width: 58px; height: 58px; flex: none; }

      /* Cierre */
      #cierre { position: absolute; inset: 0; background: var(--rojo); }
      #c-logo { position: absolute; left: 150px; top: 660px; width: 600px; }
      #c-cta { position: absolute; left: 120px; right: 300px; top: 990px; text-align: center; font-family: var(--font-titulos); font-weight: 900; font-size: 66px; text-transform: uppercase; line-height: 1; }
      #c-dato { position: absolute; left: 120px; right: 300px; top: 1090px; text-align: center; font-size: 42px; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{TOTAL}}" data-width="1080" data-height="1920" data-fps="30">

      <!-- Clips originales en orden (con su sonido) -->
{{VIDEOS}}

      <div id="velo" class="clip" data-start="0" data-duration="{{FIN_CLIPS}}" data-track-index="2"></div>
      <img id="logo" class="clip" src="assets/logo-blanco.png" alt="DH Grupo Inmobiliario" data-start="0" data-duration="{{FIN_CLIPS}}" data-track-index="3" />

      <!-- 1. Gancho -->
      <div id="gancho" class="clip sombra" data-start="0" data-duration="4.3" data-track-index="4" data-track-kind="graphics">
        <div id="g-l1">¿Buscas<br />apartamento</div>
        <div id="g-chips"><div class="chip" id="g-ch1">Moderno</div><div class="chip" id="g-ch2">Funcional</div></div>
        <div id="g-caja"><span id="g-l2">cerca de la 170?</span></div>
      </div>

      <!-- 2. Recorrido: datos destacados -->
      <div id="salle" class="clip dato sombra" data-start="{{C2_SALLE}}" data-duration="{{C2_SALLE_DUR}}" data-track-index="4" data-track-kind="graphics">
        <svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#C62026"/><path d="M32 50S20 37 20 28a12 12 0 0 1 24 0c0 9-12 22-12 22z" fill="#fff"/><circle cx="32" cy="28" r="4.5" fill="#C62026"/></svg>
        <div><b>Ciudad La Salle</b><span>Bogotá</span></div>
      </div>
      <div id="m2" class="clip dato sombra" data-start="{{C2_M2}}" data-duration="{{C2_M2_DUR}}" data-track-index="4" data-track-kind="graphics">
        <div id="m2-num">41 m<sup>2</sup></div>
        <div id="m2-raya"></div>
      </div>
      <div id="cortinado" class="clip dato sombra" style="top: 1000px" data-start="{{C2_CORT}}" data-duration="{{C2_CORT_DUR}}" data-track-index="4" data-track-kind="graphics">
        <div id="cort-kicker">Lo mejor</div>
        <div id="cort"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#fff"/><path d="M19 33l9 9 17-19" fill="none" stroke="#C62026" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Se entrega encortinado</span></div>
      </div>

      <!-- 2. Recorrido: etiquetas de ambiente -->
{{AMBIENTES}}

      <!-- 3 y 4. Listas -->
{{LISTAS}}

      <!-- Subtítulos -->
{{SUBS}}

      <!-- Cierre -->
      <div id="cierre" class="clip" data-start="{{FIN_CLIPS}}" data-duration="{{CIERRE}}" data-track-index="7" data-track-kind="graphics">
        <img id="c-logo" src="assets/logo-blanco.png" alt="DH Grupo Inmobiliario" />
        <div id="c-cta">Agenda tu visita</div>
        <div id="c-dato">Ciudad La Salle · Bogotá</div>
      </div>
    </div>

    <script>
      const tl = gsap.timeline({ paused: true });
      const ease = "power3.out";

      // Cortes: cada clip entra con un zoom rápido que se asienta (inspirado en las referencias).
      tl.fromTo("#c1", { scale: 1.06 }, { scale: 1.0, duration: 6, ease: "none" }, 0);
      {{CORTES}}.forEach(([sel, t]) => {
        tl.fromTo(sel, { scale: 1.3 }, { scale: 1.03, duration: 0.45, ease: "expo.out" }, t);
        tl.to(sel, { scale: 1.0, duration: 2.5, ease: "none" }, t + 0.45);
      });

      tl.fromTo("#logo", { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.5, ease }, 0.2);

      // 1. Gancho: la pregunta ya está en pantalla en el cuadro 0; cada parte entra cuando se dice.
      tl.fromTo("#g-l1", { y: 24, opacity: 0.5 }, { y: 0, opacity: 1, duration: 0.45, ease }, 0);
      tl.fromTo("#g-ch1", { scale: 0.6, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.5)" }, 1.28);
      tl.fromTo("#g-ch2", { scale: 0.6, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.5)" }, 1.92);
      tl.fromTo("#g-caja", { scaleX: 0 }, { scaleX: 1, duration: 0.4, ease: "expo.out" }, 2.72);
      tl.fromTo("#g-l2", { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.35, ease }, 2.85);
      tl.to("#gancho", { y: -30, opacity: 0, duration: 0.25, ease: "power2.in" }, 4.05);

      // 2. Datos del recorrido
      tl.fromTo("#salle svg", { y: -60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.45, ease: "bounce.out" }, {{C2_SALLE}});
      tl.fromTo("#salle div", { x: -30, opacity: 0 }, { x: 0, opacity: 1, duration: 0.4, ease }, {{C2_SALLE}} + 0.15);
      tl.fromTo("#m2-num", { y: 40, opacity: 0, scale: 0.9 }, { y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "expo.out" }, {{C2_M2}});
      tl.fromTo("#m2-raya", { scaleX: 0 }, { scaleX: 1, duration: 0.4, ease: "expo.out" }, {{C2_M2}} + 0.25);
      tl.fromTo("#cort-kicker", { y: 24, opacity: 0 }, { y: 0, opacity: 1, duration: 0.35, ease }, {{C2_CORT}});
      tl.fromTo("#cort", { scale: 0.7, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)" }, {{C2_CORT}} + 0.7);

      // Etiquetas de ambiente: punto, línea que crece, ícono y texto.
      function ambiente(sel, t) {
        tl.fromTo(sel + " .amb-punto", { scale: 0 }, { scale: 1, duration: 0.25, ease: "back.out(3)" }, t);
        tl.fromTo(sel + " .amb-linea", { scaleY: 0 }, { scaleY: 1, duration: 0.25, ease }, t + 0.1);
        tl.fromTo(sel + " svg", { x: -30, opacity: 0 }, { x: 0, opacity: 1, duration: 0.35, ease }, t + 0.15);
        tl.fromTo(sel + " .amb-txt", { x: -30, opacity: 0 }, { x: 0, opacity: 1, duration: 0.35, ease }, t + 0.22);
      }
{{AMB_JS}}

      // Listas
{{LISTAS_JS}}

      // Subtítulos: cada palabra entra cuando se dice y su bloque rojo se enciende mientras dura.
      function subtitulo(sel, tiempos) {
        gsap.utils.toArray(sel + " .w").forEach((w, k) => {
          const [a, b] = tiempos[k];
          tl.fromTo(w, { y: 22, opacity: 0, scale: 0.9 }, { y: 0, opacity: 1, scale: 1, duration: 0.15, ease: "back.out(2)" }, a);
          const bg = w.querySelector("i");
          tl.fromTo(bg, { scaleX: 0, opacity: 1 }, { scaleX: 1, duration: 0.1, ease: "power2.out" }, a);
          tl.to(bg, { opacity: 0, duration: 0.08 }, Math.max(a + 0.12, b));
        });
      }
{{SUBS_JS}}

      // Cierre: fondo rojo que barre de abajo hacia arriba, logo y llamado a la acción.
      tl.fromTo("#cierre", { clipPath: "inset(100% 0 0 0)" }, { clipPath: "inset(0% 0 0 0)", duration: 0.45, ease: "expo.inOut" }, {{FIN_CLIPS}});
      tl.fromTo("#c-logo", { scale: 0.85, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.5, ease }, {{FIN_CLIPS}} + 0.25);
      tl.fromTo("#c-cta", { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease }, {{FIN_CLIPS}} + 0.4);
      tl.fromTo("#c-dato", { y: 20, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease }, {{FIN_CLIPS}} + 0.5);

      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
