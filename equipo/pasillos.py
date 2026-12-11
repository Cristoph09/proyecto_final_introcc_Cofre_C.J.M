"""Adapta la película de Cofre nivel 2 a los saltos por el hilo de la búsqueda."""
from pathlib import Path
import re


def aplicar_pasillos(archivo):
    ruta = Path(archivo)
    source = ruta.read_text(encoding="utf8")
    def replace(old,new):
        nonlocal source
        if source.count(old) != 1:
            raise ValueError("No se reconoce la plantilla del visor al buscar " + repr(old[:60]))
        source=source.replace(old,new)

    source=re.sub(r'<title>(.*?)</title>',r'<title>\1 · Recorrido por los pasillos</title>',source,count=1)
    start=source.index('function muestra(instantaneo)')
    end=source.index('function ir(n,',start)
    source=source[:start]+'''// Cada hilo conserva la secuencia real de casillas, incluso si pasa dos veces por una.
    const inicioCofre = D.cuadros[CAPS[1].ev.find(e => e[0] === 4 && e[2] === 0)[1]];
    const decisionesDeshechas = CAPS.map(p => {
      const pila = [];
      return p.ev.map(e => {
        if (e[0] === 0) pila.push(e[3]);
        if (e[0] === 4) return pila.pop();
        return "";
      });
    });
    function cuadroCofre(capitulo, numero) {
      if (numero === 0) return inicioCofre;
      const eventos = CAPS[capitulo].ev;
      // G2 registra el estado que acaba de rechazar. Pixie sigue en el último estado aceptado.
      while (capitulo === 1 && numero > 0 && eventos[numero - 1][0] === 1) numero--;
      return numero ? D.cuadros[eventos[numero - 1][1]] : inicioCofre;
    }
    function hiloCofre(cuadro) { return cuadro.c.find(pieza => pieza[0] === "i")[1]; }
    function tramoCofre(antes, despues) {
      let comunes = 0;
      while (comunes < Math.min(antes.length, despues.length) &&
             antes[comunes][0] === despues[comunes][0] && antes[comunes][1] === despues[comunes][1]) comunes++;
      return antes.slice(comunes - 1).reverse().concat(despues.slice(comunes));
    }
    function caminando() { return protagonista && protagonista.ruta && protagonista.t < 1; }
    function muestra(instantaneo) {
      const ev = eventoActual(), destino = cuadroCofre(cap, i);
      const tramo = instantaneo ? [] : tramoCofre(hiloCofre(cuadroCofre(cap, Math.max(0,i-1))), hiloCofre(destino));
      ponCuadro(destino, ev ? ev[0] : -1, true);
      const a = protagonista;
      a.ruta = tramo.length > 1 ? tramo : null;
      a.t = a.ruta ? 0 : 1;
      a.modo = a.ruta ? "camina" : "quieto";
      a.grupo.position.copy(a.hasta);
      if (a.ruta) a.grupo.position.set(tramo[0][1]+0.5, 0.05, tramo[0][0]+0.5);
    }
    '''+source[end:]
    replace('a.t = Math.min(1, a.t + dt / (a.cayendo', '''if (a.ruta) {
          const velocidad = Math.max(1.6, Math.min(4.5, Math.sqrt(porSegundo)));
          a.t = Math.min(1, a.t + dt * velocidad / (a.ruta.length - 1));
        } else a.t = Math.min(1, a.t + dt / (a.cayendo''')
    replace('if (a.modo === "nace") { G.position', '''if (a.ruta) {
          const pasos = a.ruta.length - 1, avance = t * pasos;
          const j = Math.min(pasos - 1, Math.floor(avance)), fraccion = avance - j;
          const [f,c] = a.ruta[j], [f2,c2] = a.ruta[j+1];
          // Las patas permanecen en su casilla durante el impulso y al aterrizar.
          const vuelo = Math.max(0, Math.min(1, (fraccion - 0.15) / 0.69));
          const arco = 4 * vuelo * (1 - vuelo);
          const impulso = fraccion < 0.15 ? Math.sin(Math.PI * fraccion / 0.15) : 0;
          const apoyo = fraccion > 0.84 ? Math.sin(Math.PI * (fraccion - 0.84) / 0.16) : 0;
          G.position.set(0.5+c+(c2-c)*vuelo, 0.05+0.34*arco, 0.5+f+(f2-f)*vuelo);
          a.estiramiento = arco * 0.65 - (impulso + apoyo) * 0.65;
          a.giroMeta = Math.atan2(c2-c, f2-f);
          G.scale.setScalar(G.userData.talla);
        } else if (a.modo === "nace") { G.position''')
    replace('function ir(n, instantaneo) { callaNarrador();','function ir(n, instantaneo) { if (instantaneo === false && caminando()) return; callaNarrador();')
    replace('else if (espera > 0) espera -= dt;', 'else if (espera > 0 || caminando()) espera = Math.max(0, espera - dt);')
    replace('while (deuda >= 1 && i < p.ev.length) { deuda -= 1; i++; muestra(porSegundo > 25);','if (deuda >= 1 && i < p.ev.length) { deuda = 0; i++; muestra(false);')
    replace('const habla = dispara(); if (habla) { espera = habla; deuda = 0; break; }','const habla = dispara(); if (habla) espera = habla;')
    replace('if (p.ev[i - 1][0] === 5) { espera = 2.4; deuda = 0; break; }','else if (p.ev[i - 1][0] === 5) espera = 2.4;')
    replace('if (p.ev[i - 1][0] === 1 && porSegundo <= 12) { espera = 0.9; deuda = 0; break; } }','else if ([1,4].includes(p.ev[i - 1][0]) && porSegundo <= 12) espera = 0.9; }')
    replace('if (i >= p.ev.length && espera <= 0)', 'if (i >= p.ev.length && espera <= 0 && !caminando())')
    replace('// arriba a la derecha: los numeros que importan','''if (ev && ev[0] === 4) {
        const anterior = decisionesDeshechas[cap][i-1];
        const frase = anterior.startsWith("abre la puerta ") ? "Se deshace la apertura de " + anterior.slice(15) :
          "Volvemos al momento anterior a recoger el cofre";
        tarjeta(30, 86, 445, 66, 12, "rgba(18,31,47,0.94)");
        letra("RETROCESO", 46, 110, 15, "#ffd372", 800);
        letra(frase, 46, 137, 17, "#ffffff", 600);
      }
      // arriba a la derecha: los numeros que importan''')
    replace('const aire = (a.modo === "camina"', 'const aire = a.ruta ? a.estiramiento : (a.modo === "camina"')
    replace('const decisionesDeshechas =', '''const recorridoInicial = hiloCofre(inicioCofre);
    const entrada = recorridoInicial[0], primeraLlave = recorridoInicial.at(-1);
    const escenaEntrada = {...inicioCofre, m: [...inicioCofre.m], c: inicioCofre.c.map(pieza => {
      if (pieza[0] === "j") return ["j", pieza[1], ...entrada];
      if (pieza[0] === "i") return ["i", [entrada]];
      return pieza;
    })};
    escenaEntrada.m[1] = 0;
    escenaEntrada.c.push(["o", "llave " + primeraLlave.join(","), ...primeraLlave, "#f2c230"]);
    let entradaPendiente = true;
    function salirDeLasRayas() {
      entradaPendiente = false;
      const a = protagonista;
      a.ruta = recorridoInicial;
      a.t = 0;
      a.modo = "camina";
      a.hasta.set(primeraLlave[1]+0.5, 0.05, primeraLlave[0]+0.5);
    }
    const decisionesDeshechas =''')
    replace('const ev = eventoActual(), destino = cuadroCofre(cap, i);','const ev = eventoActual(), destino = i === 0 && entradaPendiente ? escenaEntrada : cuadroCofre(cap, i);')
    replace('cuadro = ev ? D.cuadros[ev[1]] : null;', 'cuadro = ev ? D.cuadros[ev[1]] : (entradaPendiente || caminando() ? escenaEntrada : inicioCofre);')
    replace('const velocidad = Math.max(1.6,', 'const velocidad = i === 0 ? 2.4 : Math.max(1.6,')
    replace('a.estiramiento = arco', '''if (i === 0 && t === 1) {
            a.ruta = null;
            a.modo = "quieto";
            ponCuadro(inicioCofre, -1, true);
          }
          a.estiramiento = arco''')
    replace('instantaneo === false && caminando()) return; callaNarrador();', '''instantaneo === false && caminando()) return;
      if (instantaneo === false && i === 0 && entradaPendiente) { cartel = null; salirDeLasRayas(); return; }
      entradaPendiente = n <= 0;
      callaNarrador();''')
    replace('function irCap(k) { callaNarrador();','function irCap(k) { entradaPendiente = true; callaNarrador();')
    replace('else if (espera > 0 || caminando())', 'else if (!cartel && i === 0 && entradaPendiente) salirDeLasRayas();\n    else if (espera > 0 || caminando())')

    temporal = ruta.with_suffix(".pasillos.tmp")
    temporal.write_text(source, encoding="utf8")
    temporal.replace(ruta)
