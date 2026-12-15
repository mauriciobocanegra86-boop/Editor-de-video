<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- ARCHIVO GENERADO por generar.py desde plantilla.tpl: editar esos dos y volver a generar. -->
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face { font-family: "Barlow Condensed"; font-weight: 800; src: url(assets/fuentes/BarlowCondensed-ExtraBold.ttf); }
      /* La Plena (marca/estilo.json): rojo #920A06, vino #4E1428, fondo #220C16, crema #FFF2D0, dorado #F8BD66 */
      :root { --rojo: #920a06; --rojo-vivo: #b1150e; --vino: #4e1428; --fondo: #220c16; --crema: #fff2d0; --oro: #f8bd66; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--fondo); }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; color: var(--crema); font-family: "Montserrat"; }
      .capa { position: absolute; inset: 0; }
      .marco { position: absolute; inset: 0; overflow: hidden; transform-origin: 50% 40%; }
      .toma { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 35%; }
      #velo { z-index: 10; pointer-events: none;
        background: radial-gradient(ellipse at 50% 42%, rgba(34,12,22,0) 45%, rgba(34,12,22,0.55) 100%),
          linear-gradient(180deg, rgba(34,12,22,0.35) 0%, rgba(34,12,22,0) 22%, rgba(34,12,22,0) 55%, rgba(34,12,22,0.55) 80%, rgba(34,12,22,0.7) 100%); }

      /* Palabras clave */
      .frase { position: absolute; left: 120px; right: 192px; z-index: 30; display: flex; flex-direction: column; align-items: center; gap: 6px; text-align: center; }
      .frase.abajo { bottom: 730px; }
      .frase.arriba { top: 330px; }
      .kw { white-space: nowrap; text-shadow: 0 4px 10px rgba(0,0,0,0.6), 0 8px 30px rgba(0,0,0,0.5); }
      .kw.peq { font-weight: 700; font-size: 40px; letter-spacing: 0.28em; text-transform: uppercase; }
      .kw.golpe, .kw.golpe-m, .kw.caja span { font-family: "Barlow Condensed"; font-weight: 800; text-transform: uppercase; line-height: 0.92; }
      .kw.golpe { font-size: 130px; }
      .kw.golpe-m { font-size: 100px; }
      .kw.caja { transform-origin: 0% 50%; }
      .kw.caja span { display: inline-block; font-size: 90px; background: var(--rojo-vivo); padding: 6px 28px 12px; transform: rotate(-3deg); box-shadow: 0 10px 30px rgba(0,0,0,0.4); text-shadow: none; }
      .kw.serif { font-family: "Playfair Display"; font-style: italic; font-weight: 600; font-size: 96px; color: var(--oro); line-height: 1.05; }
      .figura { position: absolute; z-index: 35; overflow: visible; }
      .broll { z-index: 1; transform-origin: 50% 50%; }
      .tinte { z-index: 3; background: linear-gradient(180deg, rgba(34,12,22,0.75) 0%, rgba(34,12,22,0.35) 45%, rgba(34,12,22,0.7) 100%); }
      .tarjeta { position: absolute; z-index: 25; left: 160px; top: 860px; width: 700px; padding: 14px 14px 60px; background: var(--crema);
        box-shadow: 0 30px 60px rgba(0,0,0,0.55); }
      .tarjeta img { display: block; width: 100%; height: 470px; object-fit: cover; object-position: 50% 30%; }

      /* Transiciones */
      #flash { background: #fff; z-index: 50; opacity: 0; }
      #luz { z-index: 50; opacity: 0; background: radial-gradient(circle at 60% 40%, rgba(255,226,160,0.95) 0%, rgba(248,189,102,0.75) 30%, rgba(177,21,14,0.35) 60%, rgba(177,21,14,0) 80%); }
      #cortina { z-index: 45; clip-path: inset(0% 100% 0% 0%); background: radial-gradient(ellipse at 50% 45%, #b1150e 0%, var(--rojo) 50%, #5e0a08 100%); }
      #paso { z-index: 48; }
      #jinete { position: absolute; left: 0; top: 820px; width: 820px; }

      /* Cierre */
      #cierre { z-index: 60; overflow: hidden; }
      #k-video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: 59; }
      #k-velo { background: radial-gradient(ellipse at 50% 35%, rgba(78,20,40,0.78) 0%, rgba(34,12,22,0.9) 75%); }
      .k-haz { position: absolute; top: -200px; width: 520px; height: 1700px; transform-origin: 50% 0%;
        background: linear-gradient(180deg, rgba(248,189,102,0.32) 0%, rgba(248,189,102,0.07) 60%, rgba(248,189,102,0) 100%);
        clip-path: polygon(45% 0, 55% 0, 100% 100%, 0 100%); }
      #k-haz1 { left: 20px; } #k-haz2 { right: 20px; }
      .kc { position: absolute; left: 120px; right: 192px; text-align: center; white-space: nowrap; }
      .cond { font-family: "Barlow Condensed"; font-weight: 800; text-transform: uppercase; line-height: 0.92; }
      .esp { font-weight: 700; letter-spacing: 0.3em; text-transform: uppercase; }
      #k-logo { position: absolute; left: 409px; top: 250px; width: 190px; }
      #k-trib { top: 548px; font-size: 34px; color: var(--oro); }
      #k-firme { top: 595px; font-size: 84px; }
      #k-y { top: 672px; font-family: "Playfair Display"; font-style: italic; font-size: 52px; color: var(--oro); }
      .k-linea { position: absolute; top: 704px; height: 4px; width: 230px; background: var(--oro); }
      #k-l1 { left: 150px; transform-origin: 100% 50%; } #k-l2 { right: 222px; transform-origin: 0% 50%; }
      #k-front { top: 735px; font-size: 84px; left: 150px; right: 222px; }
      #k-fecha { top: 850px; font-size: 120px; }
      #k-dic { top: 960px; font-family: "Playfair Display"; font-style: italic; font-weight: 600; font-size: 64px; color: var(--oro); }
      #k-herr { position: absolute; left: 160px; top: 850px; width: 100px; overflow: visible; }
      #k-lugar { top: 1050px; font-size: 28px; line-height: 1.5; letter-spacing: 0.16em; left: 140px; right: 212px; }
      #k-res { top: 1150px; left: 180px; right: 252px; }
      #k-res span { display: inline-block; background: var(--rojo-vivo); border-radius: 60px; padding: 10px 36px 14px; font-family: "Barlow Condensed"; font-weight: 800; font-size: 52px; text-transform: uppercase; box-shadow: 0 10px 30px rgba(0,0,0,0.45); }
      #k-somb { position: absolute; left: 0; top: 0; width: 230px; overflow: visible; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{TOTAL}}" data-width="1080" data-height="1920">
      {{ELEMENTOS}}
      <div id="velo" class="capa clip" data-start="0" data-duration="{{FIN_TOMAS}}" data-track-index="2"></div>
      <div id="flash" class="capa clip" data-start="3.9" data-duration="0.6" data-track-index="7"></div>
      <div id="luz" class="capa clip" data-start="19.4" data-duration="0.8" data-track-index="7"></div>
      <div id="cortina" class="capa clip" data-start="12.2" data-duration="1.2" data-track-index="8"></div>
      <div id="paso" class="capa clip" data-start="{{T2A}}" data-duration="1.15" data-track-index="9">
        <svg id="jinete" viewBox="{{JINETE_VB}}" fill="#FFF2D0">{{JINETE}}</svg>
      </div>
      <video id="k-video" src="assets/broll/b3_atardecer.mp4" muted playsinline data-start="{{FIN_TOMAS}}" data-duration="{{CIERRE}}" data-media-start="12" data-track-index="11"></video>
      <div id="cierre" class="capa clip" data-start="{{FIN_TOMAS}}" data-duration="{{CIERRE}}" data-track-index="10">
        <div id="k-velo" class="capa"></div>
        <div class="k-haz" id="k-haz1"></div><div class="k-haz" id="k-haz2"></div>
        <img id="k-logo" src="assets/logo-blanco.png" alt="La Plena" />
        <div class="kc esp" id="k-trib">Tributo a</div>
        <div class="kc cond" id="k-firme">Grupo Firme</div>
        <div class="k-linea" id="k-l1"></div><div class="k-linea" id="k-l2"></div>
        <div class="kc" id="k-y">y</div>
        <div class="kc cond" id="k-front">Grupo Frontera</div>
        <div class="kc cond" id="k-fecha">Sábado 19</div>
        <div class="kc" id="k-dic">de diciembre</div>
        <svg id="k-herr" viewBox="{{HERR_VB}}">{{HERR}}</svg>
        <div class="kc esp" id="k-lugar">La Plena · Fontibón, Bogotá<br />Cra. 99 #20-53</div>
        <div class="kc" id="k-res"><span>Reservas 310 496 5065</span></div>
        <svg id="k-somb" viewBox="{{SOMB_VB}}" fill="#FFF2D0">{{SOMB}}</svg>
      </div>
      {{AUDIOS}}
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true });
      {{ANIMACIONES}}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
