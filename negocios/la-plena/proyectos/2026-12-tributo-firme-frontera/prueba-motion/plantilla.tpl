<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- ARCHIVO GENERADO por generar.py desde plantilla.tpl -->
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* La Plena (marca/estilo.json): rojo #920A06, vino #4E1428, fondo #220C16, crema #FFF2D0, dorado #F8BD66 */
      @font-face { font-family: "Barlow Condensed"; font-weight: 800; src: url(assets/fuentes/BarlowCondensed-ExtraBold.ttf); }
      :root { --rojo: #920a06; --vino: #4e1428; --fondo: #220c16; --crema: #fff2d0; --oro: #f8bd66; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--fondo); }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; color: var(--crema); font-family: "Montserrat"; }
      .capa { position: absolute; inset: 0; }
      .cond { font-family: "Barlow Condensed"; font-weight: 800; text-transform: uppercase; line-height: 0.9; }
      .serif { font-family: "Playfair Display"; font-style: italic; font-weight: 500; color: var(--oro); }
      .esp { font-weight: 700; letter-spacing: 0.32em; text-transform: uppercase; }
      .centro { position: absolute; left: 120px; right: 192px; text-align: center; }

      /* Escena A: telón y reflectores */
      #esc-a { background: radial-gradient(ellipse at 50% 30%, #5a1630 0%, var(--fondo) 70%); }
      .haz { position: absolute; top: -200px; width: 520px; height: 1700px; transform-origin: 50% 0%;
        background: linear-gradient(180deg, rgba(248,189,102,0.38) 0%, rgba(248,189,102,0.08) 60%, rgba(248,189,102,0) 100%);
        clip-path: polygon(45% 0, 55% 0, 100% 100%, 0 100%); }
      #haz1 { left: 40px; transform: rotate(-16deg); }
      #haz2 { right: 40px; transform: rotate(16deg); }
      #a1 { top: 600px; font-size: 128px; }
      #a2 { top: 720px; font-size: 128px; }
      #a3 { top: 850px; font-size: 100px; }

      /* Jinete que cruza y arrastra la cortina roja */
      #jinete { position: absolute; left: 0; top: 980px; width: 820px; }
      #polvo i { position: absolute; width: 40px; height: 40px; border-radius: 50%; background: rgba(209,168,129,0.55); }
      #cortina { background: radial-gradient(ellipse at 50% 45%, #b1150e 0%, var(--rojo) 50%, #5e0a08 100%); }

      /* Escena B: fecha */
      #b1 { top: 560px; font-size: 60px; }
      #b2 { top: 630px; font-size: 480px; }
      #b3 { top: 1060px; font-size: 92px; }
      #herradura { position: absolute; left: 409px; top: 300px; width: 190px; transform-origin: 50% 50%; }

      /* Escena C: logo y tributo */
      #esc-c { background: radial-gradient(ellipse at 50% 35%, var(--vino) 0%, var(--fondo) 75%); }
      #logo { position: absolute; left: 364px; top: 300px; width: 280px; }
      #c1 { top: 730px; font-size: 46px; color: var(--oro); }
      #c2 { top: 800px; font-size: 92px; }
      #c3 { top: 905px; font-size: 60px; }
      #c4 { top: 985px; font-size: 92px; left: 150px; right: 270px; white-space: nowrap; }
      #sombrero { position: absolute; left: 0; top: 0; width: 420px; }
      .linea { position: absolute; height: 4px; background: var(--oro); top: 942px; width: 230px; }
      #l1 { left: 220px; transform-origin: 100% 50%; } #l2 { right: 292px; transform-origin: 0% 50%; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="8" data-width="1080" data-height="1920">
      <div id="esc-a" class="capa clip" data-start="0" data-duration="3.2" data-track-index="0">
        <div class="haz" id="haz1"></div><div class="haz" id="haz2"></div>
        <div class="centro cond" id="a1">¿Con quién</div>
        <div class="centro cond" id="a2">la vas</div>
        <div class="centro serif" id="a3">a cantar?</div>
      </div>

      <div id="esc-b" class="capa clip" data-start="1.9" data-duration="2.8" data-track-index="1">
        <div id="cortina" class="capa"></div>
        <div class="centro esp" id="b1">Sábado</div>
        <div class="centro cond" id="b2">19</div>
        <div class="centro serif" id="b3">de diciembre</div>
        <svg id="herradura" viewBox="{{HERRADURA_VB}}" style="--c:#F8BD66">{{HERRADURA}}</svg>
      </div>

      <div id="paso" class="capa clip" data-start="1.7" data-duration="1.5" data-track-index="2">
        <div id="polvo"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
        <svg id="jinete" viewBox="{{JINETE_VB}}" fill="#FFF2D0">{{JINETE}}</svg>
      </div>

      <div id="esc-c" class="capa clip" data-start="4.45" data-duration="3.55" data-track-index="3">
        <img id="logo" src="assets/logo-blanco.png" alt="La Plena" />
        <div class="centro esp" id="c1">Tributo a</div>
        <div class="centro cond" id="c2">Grupo Firme</div>
        <div class="linea" id="l1"></div><div class="linea" id="l2"></div>
        <div class="centro serif" id="c3">y</div>
        <div class="centro cond" id="c4">Grupo Frontera</div>
        <svg id="sombrero" viewBox="{{SOMBRERO_VB}}" fill="#FFF2D0">{{SOMBRERO}}</svg>
      </div>

{{AUDIOS}}
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true });
      const P = "back.out(2.2)", E = "expo.out";

      // A · palabras que golpean bajo los reflectores
      tl.fromTo(".haz", { opacity: 0 }, { opacity: 1, duration: 0.5, ease: "power2.out" }, 0);
      tl.to("#haz1", { rotation: -8, duration: 2.4, ease: "sine.inOut" }, 0);
      tl.to("#haz2", { rotation: 8, duration: 2.4, ease: "sine.inOut" }, 0);
      tl.fromTo("#a1", { scale: 2.4, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.35, ease: E }, 0.2);
      tl.fromTo("#a2", { scale: 2.4, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.35, ease: E }, 0.55);
      tl.fromTo("#a3", { y: 60, opacity: 0, rotation: -6 }, { y: 0, opacity: 1, rotation: -3, duration: 0.6, ease: P }, 0.9);
      tl.to("#esc-a", { x: 18, duration: 0.05, repeat: 3, yoyo: true, ease: "none" }, 0.55);

      // Jinete cruza al galope; la cortina roja entra pegada a su cola
      tl.fromTo("#jinete", { x: -900 }, { x: 1200, duration: 1.3, ease: "power1.in" }, 1.75);
      tl.fromTo("#jinete", { y: 0 }, { y: -26, duration: 0.11, repeat: 11, yoyo: true, ease: "sine.inOut" }, 1.75);
      tl.fromTo("#cortina", { clipPath: "inset(0% 100% 0% 0%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: 1.15, ease: "power1.in" }, 1.95);
      gsap.utils.toArray("#polvo i").forEach((el, i) => {
        const t = 1.95 + i * 0.12, x = -120 + i * 170;
        tl.fromTo(el, { x, y: 1440, scale: 0.4, opacity: 0.9 }, { x: x - 160, y: 1300 - (i % 3) * 40, scale: 3 + (i % 3), opacity: 0, duration: 0.7, ease: "power2.out" }, t);
      });

      // B · fecha con herradura que cae
      tl.fromTo("#b1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 2.85);
      tl.fromTo("#b2", { scale: 3, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.4, ease: E }, 3.0);
      tl.fromTo("#herradura", { y: -700, rotation: -40 }, { y: 0, rotation: 0, duration: 0.68, ease: "bounce.out" }, 3.0);
      tl.fromTo("#herradura", { scale: 1 }, { scale: 1.12, duration: 0.12, yoyo: true, repeat: 1, ease: "power1.out" }, 3.68);
      tl.fromTo("#b3", { opacity: 0, x: -80 }, { opacity: 1, x: 0, duration: 0.5, ease: E }, 3.95);
      tl.to("#esc-b", { x: -16, duration: 0.05, repeat: 3, yoyo: true, ease: "none" }, 3.0);

      // C · logo, tributo y sombrero al aire
      tl.fromTo("#esc-c", { clipPath: "circle(0% at 50% 40%)" }, { clipPath: "circle(80% at 50% 40%)", duration: 0.55, ease: "expo.inOut" }, 4.45);
      tl.fromTo("#logo", { scale: 1.6, opacity: 0, rotation: -8 }, { scale: 1, opacity: 1, rotation: 0, duration: 0.5, ease: P }, 4.8);
      tl.fromTo("#c1", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 5.25);
      tl.fromTo("#c2", { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: 0.35, ease: E }, 5.45);
      tl.fromTo(".linea", { scaleX: 0 }, { scaleX: 1, duration: 0.5, ease: E }, 5.6);
      tl.fromTo("#c3", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 5.6);
      tl.fromTo("#c4", { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: 0.35, ease: E }, 5.7);
      tl.fromTo("#sombrero", { x: -500, y: 1500, rotation: -60 }, { x: 300, y: 1150, rotation: 8, duration: 0.6, ease: "power3.out" }, 5.95);
      tl.to("#sombrero", { rotation: -4, duration: 0.5, ease: "sine.inOut" }, 6.55);
      tl.to("#logo", { scale: 1.06, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 6.25);

      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
