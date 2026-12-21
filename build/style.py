"""The stylesheet and the script of saminabano.com.
Rule of colour: on black the accent is gold, on paper the accent is rani pink. No amber, no orange, no red.
"""
CSS = r"""
:root{--black:#141213;--paper:#f8f5ef;--tintc:#ede8df;--ink:#211f1c;--text:#46443f;--line:#c9c4ba;--gold:#d4c5a2;--pale:#f3e7c6;--rani:#ee4d92;--ranid:#bd1a66;
--sans:"Inter","Helvetica Neue",Arial,sans-serif;--serif:"Newsreader","Baskerville","Iowan Old Style","Times New Roman",serif;
--pad:clamp(22px,6.25vw,124px);--measure:1470px;--space:clamp(64px,7.1vw,124px);--ease:cubic-bezier(.2,.75,.2,1)}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:74px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--black);color:var(--ink);font:400 clamp(16px,1.16vw,19px)/1.55 var(--sans);-webkit-font-smoothing:antialiased;overflow-x:hidden}
img,svg{display:block;max-width:100%}
a{color:inherit}
button{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer;text-align:inherit}
p{margin:0 0 .85em}
:focus-visible{outline:2px solid var(--rani);outline-offset:3px}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;z-index:99;background:#fff;color:#000;padding:8px 12px}
.wrap{max-width:var(--measure);margin:0 auto;padding-inline:var(--pad)}
.sec{padding-block:var(--space);background:var(--bg);color:var(--fg)}
.dark{--bg:var(--black);--fg:#d3cec5;--hd:#fffdf9;--acc:var(--gold);--rule:#3a363b;--mut:#a09b92;--soft:#1e1b1e}
.paper{--bg:var(--paper);--fg:var(--text);--hd:var(--ink);--acc:var(--ranid);--rule:var(--line);--mut:#6f6b63;--soft:#efeae1}
.tint{--bg:var(--tintc);--fg:var(--text);--hd:var(--ink);--acc:var(--ranid);--rule:#c3bdb1;--mut:#6f6b63;--soft:#e4ded3}
h1,h2,h3{font-family:var(--sans);font-weight:500;color:var(--hd);margin:0;text-wrap:balance}
h2{font-size:clamp(38px,4.7vw,78px);line-height:1;letter-spacing:-.05em}
h1 em,h2 em{font-family:var(--serif);font-style:italic;font-weight:400;color:var(--acc);letter-spacing:-.03em;font-size:1.12em;line-height:.9}
h3{font-size:clamp(23px,2.15vw,35px);line-height:1.08;letter-spacing:-.035em}
.k{font-size:11px;line-height:1.5;letter-spacing:.14em;text-transform:uppercase;color:var(--acc);font-weight:500;margin:0 0 14px}
.k i{font-style:normal;opacity:.55;margin-inline:.7em}
.txl{color:var(--acc);text-decoration:none;font-size:.84em;font-weight:500;display:inline-flex;align-items:center;gap:.5em}
.txl:hover{text-decoration:underline;text-underline-offset:3px}
.ic{width:1em;height:1em;flex:none;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.pill{display:inline-flex;align-items:center;gap:14px;min-height:48px;padding:0 22px;border-radius:60px;background:var(--gold);color:#1c1814;font-size:14px;font-weight:500;text-decoration:none;white-space:nowrap}
.pill:hover{background:var(--pale)}
.paper .pill,.tint .pill,dialog .pill{background:var(--ink);color:#fffdf9}.paper .pill:hover,.tint .pill:hover,dialog .pill:hover{background:#000}
.pill.line{background:none;border:1px solid currentColor;color:inherit;min-height:40px;padding:0 16px;font-size:13px}.pill.line:hover{background:none;color:var(--gold)}
.rb{width:38px;height:38px;border-radius:50%;border:1px solid var(--rule);display:grid;place-items:center;color:var(--hd);flex:none}
.rb:hover{border-color:var(--acc);color:var(--acc)}.rb .ic{width:17px;height:17px}
.cnt{font-size:11px;letter-spacing:.1em;font-variant-numeric:tabular-nums;white-space:nowrap}
figure{margin:0}
.ph img{width:100%;object-fit:cover}
.ph figcaption{font-size:12.5px;line-height:1.45;color:var(--mut);margin-top:10px;max-width:46em}
/* header */
.top{position:sticky;top:0;z-index:30;background:rgba(20,18,19,.95);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid #2e2a2f;color:#e9e5dc}
.top .wrap{display:flex;align-items:center;gap:clamp(12px,1.5vw,24px);height:62px}
.wm{font:400 clamp(22px,1.75vw,28px)/1 var(--serif);letter-spacing:-.025em;color:#fffdf9;text-decoration:none;white-space:nowrap}
.wm em{font-style:italic}.wm i{font-style:normal;color:var(--rani)}
.top nav{display:flex;gap:clamp(11px,1.35vw,22px);margin-right:auto;margin-left:clamp(4px,1vw,16px)}
.top nav a{font-size:13px;text-decoration:none;color:#cdc8bf;padding:5px 0;border-bottom:1px solid transparent;white-space:nowrap}
.top nav a:hover{color:#fff}.top nav a.on{color:var(--gold);border-color:var(--gold)}
.wr{font-size:13px;display:inline-flex;gap:8px;align-items:center;white-space:nowrap}.wr .ic{width:17px;height:17px;color:var(--gold)}.wr:hover{color:var(--gold)}
.mb{display:none;width:34px;height:34px;place-items:center}.mb i{display:block;width:20px;height:1.5px;background:currentColor;box-shadow:0 6px 0 currentColor;margin-top:-6px}
.prog{position:absolute;left:0;bottom:-1px;height:2px;width:calc(var(--p,0)*100%);background:var(--rani)}
/* first screen */
.hero{position:relative;isolation:isolate;overflow:hidden;background:#121112;--hd:#fffdf9;--acc:var(--pale);--rule:rgba(255,255,255,.42)}
.hero .wrap{position:relative;z-index:2;min-height:clamp(540px,calc(100svh - 172px),800px);display:flex;align-items:center;padding-block:44px 70px;pointer-events:none}
.hero-in{width:min(54%,760px);pointer-events:auto}
.lead{display:flex;align-items:center;gap:14px;color:#e9e5dc;font-size:clamp(15px,1.2vw,19px);margin:0}
.lead::before{content:"";width:30px;height:1px;background:var(--rani)}
h1{font-size:clamp(40px,4.95vw,76px);line-height:.98;letter-spacing:-.058em;text-wrap:pretty;margin:clamp(16px,1.7vw,28px) 0 clamp(18px,1.9vw,30px)}
.who{color:#e3dfd6;max-width:34em;font-size:clamp(15px,1.1vw,17.5px);margin:0 0 .65em}.who b{color:#fff;font-weight:600}
.acts{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px;margin-top:24px}
.acts .txl{color:#fffdf9;font-size:14px}
.sl{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:12.5px}.sl a{text-decoration:none;color:#bdb8af}.sl a:hover{color:var(--gold)}
.acts .sl{padding-left:20px;border-left:1px solid #4a454b}
.reel{position:absolute;inset:0 0 0 37%;z-index:1}
.fr{position:absolute;inset:0;opacity:0;transition:opacity .9s var(--ease)}.fr.on{opacity:1}
.fr img{width:100%;height:100%;object-fit:cover}
.js .fr.on img{animation:cam 11s linear both}
@keyframes cam{from{transform:scale(1)}to{transform:scale(1.035)}}
.reel::after{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;background:linear-gradient(90deg,#121112 0,rgba(18,17,18,.9) 12%,rgba(18,17,18,.34) 36%,rgba(18,17,18,0) 56%),linear-gradient(0deg,rgba(18,17,18,.82),rgba(18,17,18,0) 24%)}
.ctl{position:absolute;right:var(--pad);bottom:22px;z-index:2;display:flex;align-items:center;gap:13px;color:#e9e5dc}
.ctl .cap{font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;display:grid;gap:7px;min-width:170px;max-width:330px;line-height:1.35}
.ticks{display:flex;gap:5px}.ticks i{flex:1;height:2px;background:rgba(255,255,255,.28)}.ticks i.on{background:var(--gold)}
.strip{background:var(--black);border-top:1px solid #2e2a2f;color:#a8a39a}
.strip .wrap{display:grid;grid-template-columns:repeat(5,minmax(0,1fr)) auto;gap:clamp(14px,2vw,34px);padding-block:22px 24px;align-items:start}
.strip b{display:block;font:400 clamp(15px,1.25vw,19px)/1.2 var(--serif);color:#fffdf9}.strip span{font-size:12.5px;line-height:1.35;display:block;margin-top:3px}
.strip .txl{color:var(--gold);align-self:center}
/* section heads */
.hd{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:20px clamp(24px,4vw,70px);align-items:end;margin-bottom:clamp(30px,3.6vw,58px)}
.hd.one{grid-template-columns:minmax(0,1fr) auto}
.side{font:italic 400 clamp(19px,1.65vw,25px)/1.3 var(--serif);color:var(--hd);margin:0;max-width:25em}
.side.big{font-size:clamp(22px,2.1vw,32px);line-height:1.22}
.fnav{display:flex;align-items:center;gap:12px;color:var(--hd)}
/* films */
.film{display:flex;gap:clamp(12px,1.5vw,24px);overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:thin;scrollbar-color:var(--rule) transparent;padding:4px 3px 14px;margin-inline:-3px;overscroll-behavior-x:contain}
.film>*{flex:none;scroll-snap-align:start}
.jc{width:calc((100% - 3*clamp(12px,1.5vw,24px))/4.25)}
.jc figure{position:relative;aspect-ratio:4/4.7;overflow:hidden;background:var(--soft);margin-bottom:15px}
.jc figure img,.jc figure svg{width:100%;height:100%;object-fit:cover}
.jc figure small{position:absolute;left:10px;bottom:8px;font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:#8d887f}
.jc .k{margin-bottom:6px}.jc h3{font-size:clamp(19px,1.5vw,24px)}.jc p{font-size:.86em;line-height:1.5;margin:.45em 0 0}
.js .draw .ln{stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.5s var(--ease);transition-delay:calc(var(--i,0)*.11s)}
.js .draw .fl{opacity:0;transition:opacity .8s ease 1.3s}.js .draw.in .ln{stroke-dashoffset:0}.js .draw.in .fl{opacity:1}
/* policy */
.tabs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--rule);margin-bottom:clamp(10px,1.4vw,22px);padding-bottom:16px}
.tab{display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-start;padding:17px 22px 4px 0;border-top:2px solid transparent;margin-top:-1px;color:var(--mut)}
.tab b{display:block;font-weight:500;font-size:clamp(16px,1.3vw,20px);letter-spacing:-.02em;color:var(--hd)}
.tab span{display:block;font-size:13px;line-height:1.4;margin-top:5px;max-width:23em}
.tab{text-decoration:none}.tab:hover{border-color:var(--acc)}.tab[aria-selected=true]{border-color:var(--acc)}.tab[aria-selected=true] b{color:var(--acc)}.tab:hover b{color:var(--acc)}
.pan{display:grid;grid-template-columns:minmax(0,.88fr) minmax(0,1.12fr);gap:clamp(26px,4.4vw,84px);align-items:start;padding-block:clamp(30px,3.6vw,56px);border-top:1px solid var(--rule)}.pan:nth-of-type(even)>div:first-child{order:2}
.pan h3{margin-bottom:16px}
.rows{margin:0}.rows div{display:grid;grid-template-columns:8.4em minmax(0,1fr);gap:4px 18px;padding:13px 0;border-top:1px solid var(--rule)}
.rows dt{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--acc);padding-top:.4em;font-weight:500}.rows dd{margin:0}
.law{display:block;font-size:.8em;color:var(--mut);margin-bottom:3px}
.fig{display:flex;align-items:baseline;gap:6px 16px;flex-wrap:wrap;padding:16px 0;border-top:1px solid var(--rule)}
.fig b{font:400 clamp(34px,3.5vw,56px)/1 var(--serif);color:var(--hd);letter-spacing:-.025em}.fig span{font-size:.88em;max-width:20em}
.ask{font:italic 400 clamp(19px,1.6vw,25px)/1.3 var(--serif);color:var(--hd)}
.srcs{display:flex;flex-wrap:wrap;gap:8px 22px;margin-top:6px}
.pull{font:italic 400 clamp(24px,2.3vw,36px)/1.1 var(--serif);color:var(--hd);margin:22px 0 4px}
.chat{display:grid;gap:8px;margin:14px 0 8px;max-width:430px}
.chat p{margin:0;padding:9px 13px;border-radius:14px;font-size:13.5px;line-height:1.4;max-width:86%}
.chat .c{background:var(--soft);color:var(--hd);justify-self:start;border-bottom-left-radius:3px}.chat .u{background:var(--ink);color:#fffdf9;justify-self:end;border-bottom-right-radius:3px}
.fine{font-size:12.5px;line-height:1.5;color:var(--mut)}
/* the case, how I work */
.split{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(26px,4.4vw,84px);align-items:start}
.bq{font:italic 400 clamp(23px,2.3vw,36px)/1.16 var(--serif);color:var(--hd);margin:26px 0 8px}
.dk{list-style:none;margin:26px 0 12px;padding:0}.dk li{display:grid;grid-template-columns:8em minmax(0,1fr);gap:16px;padding:10px 0;border-top:1px solid var(--rule);font-size:.9em}
.dk b{color:var(--acc);font-weight:500}
.prose p{max-width:36em}.prose strong{color:var(--hd);font-weight:600}
.lede{font-size:1.16em;line-height:1.45;color:var(--hd)}
.moves{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(16px,2vw,34px);margin-top:26px;padding-top:22px;border-top:1px solid var(--rule)}
.moves h3{font:italic 400 clamp(26px,2.3vw,36px)/1 var(--serif);color:var(--acc);letter-spacing:-.02em;margin-bottom:8px}.moves p{font-size:.88em;margin:0}
.why{margin-top:clamp(40px,5vw,84px);padding-top:clamp(28px,3vw,46px);border-top:1px solid var(--rule)}
.duo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(12px,1.5vw,24px)}.duo img{aspect-ratio:4/3}
/* record */
.nums{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(26px,3.2vw,54px) clamp(22px,3.4vw,64px);border-top:1px solid var(--rule);padding-top:clamp(24px,3vw,44px)}
.nm b{display:block;font:400 clamp(40px,4.5vw,74px)/1 var(--serif);color:var(--hd);letter-spacing:-.03em;white-space:nowrap}
.nm b em{font-style:italic;color:var(--acc);font-size:.6em;letter-spacing:-.01em}
.nm p{margin:12px 0 8px;max-width:20em;font-size:.9em;line-height:1.45}
.chart{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(26px,4.4vw,84px);align-items:start;margin-top:clamp(40px,5vw,84px);padding-top:clamp(28px,3vw,46px);border-top:1px solid var(--rule)}
.keys{display:flex;gap:18px;font-size:12.5px;margin:14px 0}.keys span::before{content:"";display:inline-block;width:14px;height:6px;background:var(--gold);margin-right:7px}.keys .gj::before{background:var(--rani)}
.brow{display:grid;grid-template-columns:3em minmax(0,1fr) 9.6em;gap:12px;align-items:center;padding:5px 0;font-size:13.5px;font-variant-numeric:tabular-nums}
.bar{height:6px;background:#2a262b;display:flex}.bar i{display:block;height:100%;background:var(--gold);width:var(--w)}.bar i.gj{background:var(--rani)}
.brow em{font-style:normal;color:var(--hd);text-align:right;line-height:1.25}.brow em small{display:block;font-size:11px;color:var(--mut)}
.js .bar i{transform:scaleX(0);transform-origin:left;transition:transform .9s var(--ease);transition-delay:calc(var(--n,0)*35ms)}.js .chart.in .bar i{transform:none}
.said{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(26px,3.4vw,60px) clamp(26px,4vw,70px);margin-top:clamp(40px,5vw,84px);padding-top:clamp(28px,3vw,46px);border-top:1px solid var(--rule)}
.said blockquote{margin:0}.said p{font:italic 400 clamp(22px,2.05vw,32px)/1.2 var(--serif);color:var(--hd);margin:0 0 12px}.said cite{font-style:normal;font-size:12.5px;line-height:1.45;color:var(--acc);display:block;max-width:34em}
.inscr{display:grid;grid-template-columns:minmax(0,.62fr) minmax(0,.42fr) minmax(0,1fr);gap:clamp(18px,2.8vw,50px);align-items:center;margin-top:clamp(40px,5vw,84px);padding-top:clamp(28px,3vw,46px);border-top:1px solid var(--rule)}
.inscr .note{transform:rotate(-2deg);box-shadow:0 14px 34px rgba(0,0,0,.5)}
.press{display:flex;flex-wrap:wrap;gap:10px 30px;align-items:baseline;margin-top:clamp(36px,4.4vw,70px);padding-top:22px;border-top:1px solid var(--rule)}
.press .k{margin:0 12px 0 0}.press a{font:400 clamp(17px,1.4vw,21px)/1.2 var(--serif);color:var(--hd);text-decoration:none}.press a:hover{color:var(--acc)}.press small{font:400 11px var(--sans);color:var(--mut);margin-left:6px}
details.src{margin-top:clamp(30px,3.4vw,50px);border-block:1px solid var(--rule)}
details.src summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;padding:16px 0;color:var(--hd);font-weight:500}
details.src summary::-webkit-details-marker{display:none}details.src summary::after{content:"+";color:var(--acc);font-weight:400}details.src[open] summary::after{content:"\2212"}
.src3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(18px,3vw,50px);padding:6px 0 24px}.src3 h3{font-size:17px;letter-spacing:-.01em;margin-bottom:8px}.src3 p{font-size:.86em}
/* stories */
.mo{width:calc((100% - 5*clamp(12px,1.5vw,24px))/5.6);padding-bottom:14px;border-bottom:2px solid var(--rule);display:flex;flex-direction:column}
.mo img{width:100%;aspect-ratio:4/3.1;object-fit:cover;filter:grayscale(1);opacity:.86;transition:filter .4s,opacity .4s;margin-bottom:12px}
.mo small{font-size:11px;color:var(--acc);display:block;margin-bottom:3px}.mo b{font-weight:400;font-size:clamp(15px,1.2vw,18.5px);letter-spacing:-.02em;color:var(--hd);line-height:1.2}
.mo[aria-selected=true]{border-color:var(--acc)}.mo[aria-selected=true] img,.mo:hover img{filter:none;opacity:1}.mo[aria-selected=true] b{color:var(--acc)}
.st{display:grid;grid-template-columns:minmax(0,.78fr) minmax(0,1.22fr);gap:clamp(26px,4.4vw,84px);align-items:start;margin-top:clamp(28px,3.2vw,48px)}.js .st:not(.on){display:none}
.st h3{font:italic 400 clamp(30px,2.9vw,46px)/1.05 var(--serif);letter-spacing:-.02em;margin-bottom:8px}
.st .dek{color:var(--hd);font-size:1.1em;line-height:1.4;margin-bottom:1em}.st .q{font:italic 400 clamp(21px,1.9vw,29px)/1.22 var(--serif);color:var(--hd);margin:0 0 .8em}
.st img{max-height:560px}
/* ideas, lists */
.subs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(20px,3.4vw,60px);border-top:1px solid var(--rule);padding-top:clamp(22px,2.6vw,38px)}
.subs h3{margin-bottom:10px}.subs p{max-width:30em}
.feat{background:var(--ink);color:#d3cec5;padding:clamp(22px,2.6vw,40px);--hd:#fffdf9;--acc:var(--gold)}.feat h3{margin-bottom:12px}
.lib{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(26px,4.4vw,84px);align-items:start;margin-top:clamp(38px,4.6vw,76px)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:8px}
.chip{font-size:12.5px;padding:7px 14px;border:1px solid var(--rule);border-radius:40px;color:var(--fg)}.chip sup{font-size:9px;margin-left:4px;opacity:.7}
.chip[aria-pressed=true]{background:var(--ink);color:#fffdf9;border-color:var(--ink)}
.list>*{display:grid;grid-template-columns:minmax(0,1fr) auto 18px;gap:3px 18px;padding:15px 0;border-top:1px solid var(--rule);text-decoration:none;align-items:baseline}
.list>*:last-child{border-bottom:1px solid var(--rule)}
.list b{font-weight:500;color:var(--hd);font-size:1.04em;letter-spacing:-.02em;line-height:1.25}.list span{grid-column:1;font-size:.8em;line-height:1.45;color:var(--mut)}
.list small{grid-column:1/-1;font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--acc)}
.list time{grid-column:2;font-size:12px;color:var(--mut);white-space:nowrap}.list i{grid-column:3;font-style:normal;color:var(--acc);font-size:15px}
.list a:hover b{color:var(--acc)}.list [hidden]{display:none}
.speak{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(26px,4.4vw,84px);align-items:center;margin-top:clamp(40px,5vw,84px);padding-top:clamp(28px,3vw,46px);border-top:1px solid var(--rule)}
.cols2{display:grid;grid-template-columns:minmax(0,.82fr) minmax(0,1.18fr);gap:clamp(26px,4.4vw,84px);align-items:start}
.cols2 h2{font-size:clamp(34px,3.7vw,60px)}.lh{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--acc);font-weight:500;margin:30px 0 10px}.lh:first-child{margin-top:0}
/* connect */
.doors{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(20px,3vw,54px);border-top:1px solid var(--rule);padding-top:clamp(24px,3vw,44px);margin-top:clamp(30px,3.6vw,58px)}
.doors h3{font-size:clamp(21px,1.8vw,28px);margin-bottom:10px}.doors p{font-size:.9em}
.fol{display:flex;gap:8px;margin:14px 0 10px;flex-wrap:wrap}.fol input{flex:1 1 180px;min-width:0}
input,textarea{font:inherit;color:inherit;background:transparent;border:1px solid var(--rule);border-radius:3px;padding:11px 13px;width:100%}
input:focus,textarea:focus{outline:2px solid var(--rani);outline-offset:1px}
.bio{display:grid;grid-template-columns:minmax(0,.5fr) minmax(0,1.5fr);gap:clamp(20px,3vw,54px);border-top:1px solid var(--rule);padding-top:clamp(24px,3vw,44px);margin-top:clamp(30px,3.6vw,58px);align-items:start}
.bio p{max-width:46em}
.foot{display:flex;flex-wrap:wrap;gap:12px 30px;justify-content:space-between;align-items:center;border-top:1px solid var(--rule);margin-top:clamp(36px,4.4vw,70px);padding-top:22px;font-size:12.5px;color:var(--mut)}
/* dialogs */
dialog{border:0;padding:0;background:var(--paper);color:var(--text);width:min(700px,calc(100vw - 24px));max-height:calc(100svh - 24px);border-radius:4px;--hd:var(--ink);--acc:var(--ranid);--rule:var(--line);--mut:#6f6b63;--fg:var(--text)}
dialog::backdrop{background:rgba(10,9,10,.74)}
.dlg{padding:clamp(22px,3.4vw,44px);position:relative}
.dlg h2{font-size:clamp(34px,4.2vw,52px);margin-bottom:10px}
.x{position:absolute;right:14px;top:14px;width:36px;height:36px;display:grid;place-items:center;color:var(--ink)}.x .ic{width:20px;height:20px}
dialog label{display:block;font-size:12.5px;font-weight:500;color:var(--ink);margin-top:14px}dialog label input,dialog label textarea{margin-top:6px;font-size:16px;font-weight:400;background:#fffdf9}
dialog label small{font-weight:400;color:var(--mut)}
.topics{border:0;padding:0;margin:18px 0 2px;display:flex;flex-wrap:wrap;gap:8px}.topics legend{font-size:12.5px;font-weight:500;color:var(--ink);padding:0;margin-bottom:8px}
.topics label{margin:0}.topics input{position:absolute;opacity:0;width:1px;height:1px}
.topics span{display:block;font-size:13px;font-weight:400;padding:8px 15px;border:1px solid var(--line);border-radius:40px;cursor:pointer}
.topics input:checked+span{background:var(--ink);color:#fffdf9;border-color:var(--ink)}.topics input:focus-visible+span{outline:2px solid var(--rani);outline-offset:2px}
.f2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 14px}
.trap{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.err{color:#8a1046;font-size:13.5px;margin:14px 0 0;font-weight:500}
.sendrow{display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px;margin-top:20px}
.pill[disabled]{opacity:.6;cursor:progress}
#menu{width:100vw;max-width:none;height:100svh;max-height:none;margin:0;background:var(--black);color:#e9e5dc;border-radius:0}
#menu .dlg{display:flex;flex-direction:column;gap:6px;min-height:100%}#menu .x{color:#e9e5dc}#menu .pill{background:var(--gold);color:#1c1814}
#menu nav{display:grid;margin-top:26px}#menu nav a{font-size:26px;letter-spacing:-.03em;text-decoration:none;padding:11px 0;border-bottom:1px solid #2e2a2f}
/* arriving */
.js .rv{opacity:0;transform:translateY(14px);transition:opacity .7s var(--ease),transform .7s var(--ease)}.js .rv.in{opacity:1;transform:none}
@media (max-width:1180px){.top nav,.wr span{display:none}.mb{display:grid}.wr{margin-left:auto}.hero-in{width:min(56%,620px)}.reel{left:30%}
.strip .wrap{grid-template-columns:repeat(3,minmax(0,1fr))}.jc{width:30%}.mo{width:23%}.nums{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:780px){.hd,.hd.one,.pan,.pan.on,.split,.chart,.said,.lib,.speak,.cols2,.bio,.st,.st.on,.subs,.src3,.doors,.inscr,.moves{grid-template-columns:minmax(0,1fr)}
.hero .wrap{display:block;min-height:0;padding-block:22px 34px}h1{font-size:clamp(34px,10.3vw,46px)}.hero-in{width:auto}.reel{position:relative;inset:auto;height:min(96vw,56svh)}
.reel::after{background:linear-gradient(0deg,#121112 0,rgba(18,17,18,.55) 22%,rgba(18,17,18,0) 46%)}
.ctl{left:var(--pad);right:var(--pad);bottom:8px;gap:10px}.ctl .cap{flex:1;min-width:0}.acts .sl{padding-left:0;border-left:0;flex-basis:100%}
.strip .wrap{grid-template-columns:repeat(2,minmax(0,1fr))}.jc{width:68%}.mo{width:42%}
.tabs{display:flex;overflow-x:auto;scrollbar-width:none;margin-inline:calc(var(--pad)*-1);padding-inline:var(--pad)}.tabs::-webkit-scrollbar{display:none}.tab{flex:none;width:62%;padding-right:18px}
.rows div{grid-template-columns:minmax(0,1fr)}.rows dt{padding-top:0}.dk li{grid-template-columns:7.7em minmax(0,1fr);gap:10px}
.nums{gap:24px 18px}.nm b{font-size:clamp(34px,10.4vw,48px)}.brow{grid-template-columns:2.8em minmax(0,1fr) 7.4em;gap:8px;font-size:12.5px}
.inscr .note{max-width:230px}.f2{grid-template-columns:minmax(0,1fr)}.fnav .cnt{display:none}.hd.one{grid-template-columns:minmax(0,1fr) auto}.hd.one h2{font-size:clamp(32px,9.4vw,40px)}}
@media (max-width:420px){.top .pill.line{display:none}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
"""

JS = r"""
(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],still=matchMedia('(prefers-reduced-motion: reduce)').matches;
// headlines rise word by word
$$('[data-split]').forEach(h=>{let i=0;const wrap=node=>{[...node.childNodes].forEach(n=>{if(n.nodeType===3){const f=document.createDocumentFragment();n.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.append(' ');return}const w=document.createElement('span'),x=document.createElement('span');w.className='w';x.textContent=t;x.style.setProperty('--i',i++);w.append(x);f.append(w)});n.replaceWith(f)}else if(n.nodeType===1)wrap(n)})};wrap(h);h.classList.add('sp')});
// reading progress and the current section
const top=$('.top'),links=$$('.top nav a');
const prog=()=>top.style.setProperty('--p',Math.min(1,scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight)));
addEventListener('scroll',prog,{passive:true});prog();
const spy=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>a.classList.toggle('on',a.dataset.k===e.target.id))}),{rootMargin:'-40% 0px -55% 0px'});
$$('[data-spy]').forEach(s=>spy.observe(s));
// things arrive once, quietly
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -6% 0px',threshold:.06});
const late=$$('.rv,.chart,.draw,[data-split],.ph');late.forEach(x=>io.observe(x));
setTimeout(()=>late.forEach(x=>{const r=x.getBoundingClientRect();if(r.top<innerHeight&&r.bottom>0)x.classList.add('in')}),3500);
addEventListener('scroll',()=>{if(scrollY+innerHeight>=document.documentElement.scrollHeight-6)late.forEach(x=>{if(x.offsetParent)x.classList.add('in')})},{passive:true});
// the pictures on the first screen
(()=>{if(!$('.reel'))return;const fr=$$('.fr'),tk=$$('.ticks i'),cap=$('#rcap'),cnt=$('#rcnt'),pb=$('#rpause');let i=0,paused=still,t;
const pad=n=>String(n).padStart(2,'0');
const show=n=>{i=(n+fr.length)%fr.length;fr.forEach((f,k)=>f.classList.toggle('on',k===i));tk.forEach((x,k)=>x.classList.toggle('on',k===i));cap.textContent=fr[i].dataset.cap;cnt.textContent=pad(i+1)+' / '+pad(fr.length)};
const run=()=>{clearInterval(t);if(!paused)t=setInterval(()=>{if(!document.hidden)show(i+1)},6500)};
const mark=()=>{pb.setAttribute('aria-pressed',paused);pb.setAttribute('aria-label',paused?'Play the pictures':'Pause the pictures');pb.classList.toggle('off',paused);pb.parentNode.classList.toggle('off',paused)};
pb.onclick=()=>{paused=!paused;mark();run()};$('#rprev').onclick=()=>{show(i-1);run()};$('#rnext').onclick=()=>{show(i+1);run()};mark();run()})();
// sliders: arrows, a counter, and plain sideways scrolling
$$('[data-film]').forEach(box=>{const film=$('.film',box),items=[...film.children],cnt=$('.cnt',box),pad=n=>String(n).padStart(2,'0'),sel=box.hasAttribute('data-select');let cur=0;
const step=()=>items.length>1?items[1].offsetLeft-items[0].offsetLeft:film.clientWidth;
const say=n=>{if(cnt)cnt.textContent=pad(n+1)+' / '+pad(items.length);if(sel)box.style.setProperty('--fp',n/Math.max(1,items.length-1))};
const pick=(n,move)=>{cur=Math.max(0,Math.min(items.length-1,n));say(cur);
 if(sel){items.forEach((b,k)=>{b.setAttribute('aria-selected',k===cur);b.tabIndex=k===cur?0:-1});$$('.st',box).forEach((a,k)=>a.classList.toggle('on',k===cur))}
 if(move){const b=items[cur],l=b.offsetLeft-items[0].offsetLeft;if(l<film.scrollLeft||l+b.offsetWidth>film.scrollLeft+film.clientWidth||!sel)film.scrollTo({left:l,behavior:still?'auto':'smooth'})}};
$('[data-prev]',box).onclick=()=>pick(cur-1,true);$('[data-next]',box).onclick=()=>pick(cur+1,true);
if(sel){items.forEach((b,k)=>{b.onclick=()=>pick(k,true);b.onkeydown=e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();pick(cur+(e.key==='ArrowRight'?1:-1),true);items[cur].focus()}}})}
else{let raf;film.addEventListener('scroll',()=>{cancelAnimationFrame(raf);raf=requestAnimationFrame(()=>{const end=film.scrollLeft+film.clientWidth>=film.scrollWidth-4;cur=end?items.length-1:Math.round(film.scrollLeft/step());box.style.setProperty('--fp',film.scrollLeft/Math.max(1,film.scrollWidth-film.clientWidth));say(cur)})},{passive:true})}
say(0)});
// the fields of work
$$('.tabs').forEach(list=>{const tabs=$$('[role=tab]',list);const go=n=>{tabs.forEach((t,k)=>{const on=k===n;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;document.getElementById(t.getAttribute('aria-controls')).classList.toggle('on',on)})};
tabs.forEach((t,k)=>{t.onclick=()=>go(k);t.onkeydown=e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();const n=(k+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length;go(n);tabs[n].focus()}}})});
// the library filter
const chips=$$('.chip');chips.forEach(c=>c.onclick=()=>{chips.forEach(x=>x.setAttribute('aria-pressed',x===c));$$('#lib>*').forEach(r=>r.hidden=c.dataset.k!=='all'&&r.dataset.k!==c.dataset.k)});
// copy the short bio
const cb=$('#copybio');if(cb)cb.onclick=async()=>{try{await navigator.clipboard.writeText($('#biotext').textContent.trim());cb.firstChild.textContent='Copied'}catch(e){cb.firstChild.textContent='Select the text and copy'}setTimeout(()=>cb.firstChild.textContent='Copy bio',2600)};
// menu on small screens
const menu=$('#menu');$('.mb').onclick=()=>menu.showModal();$$('#menu a,#menu [data-close]').forEach(a=>a.addEventListener('click',()=>menu.close()));
// writing to Samina. No address is in this page: a small mail service receives the message and sends it on.
const EP="@@EP@@",FAIL="I could not confirm that your message was delivered. It is still here. Please try again in a minute.",
ERR={invalid:"Please check your name, your email address and your message.",limited:"There are too many messages at the moment. Please try again later.",busy:"Your message may still be on its way. Please wait a minute before trying again.",unavailable:"Email is not available right now. Please try again later."};
let last={k:'',id:''};
const rid=()=>Array.from(crypto.getRandomValues(new Uint8Array(16)),b=>b.toString(16).padStart(2,'0')).join('');
async function deliver(d){const k=JSON.stringify(d);if(last.k!==k)last={k,id:rid()};const body=Object.assign({},d,{id:last.id}),c=new AbortController(),t=setTimeout(()=>c.abort(),22000);
 try{const r=await fetch(EP,{method:'POST',credentials:'omit',referrerPolicy:'no-referrer',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(body),signal:c.signal});
  if(!r.ok)throw 0;const j=await r.json();if(j.status==='sent'&&j.id===body.id){last={k:'',id:''};return''}return ERR[j.status]||FAIL}catch(e){return FAIL}finally{clearTimeout(t)}}
const mailish=v=>/^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$/.test(v);
const dlg=$('#enq'),form=$('#enqf'),ok=$('#ok'),er=$('#er'),sb=$('#es'),f={n:$('#en'),e:$('#ee'),o:$('#eo'),t:$('#et'),w:$('#ew')};
const SUBJ={Speaking:'Speaking enquiry',Media:'Media enquiry',Partnership:'Partnership enquiry',Other:'Message'},TOPIC={Speaking:'speaking',Media:'speaking',Partnership:'collaboration',Other:'general'},
HINT={Speaking:'For keynotes, panels and interviews, send the date, the topic and the audience.',Media:'Tell me your publication or programme, the subject and your deadline.',
Partnership:'Working on a public policy question? Tell me what you have tried, and what you are still trying to understand.',Other:'A question, a story from your work, or a different view on something I have written. I would like to hear it.'};
const topic=()=>($('input[name=topic]:checked',form)||{}).value||'Other';
const hint=()=>$('#eh').textContent=HINT[topic()];
$$('input[name=topic]',form).forEach(r=>r.onchange=hint);
const fresh=()=>{form.hidden=false;ok.hidden=true;er.hidden=true;$('#eh').hidden=false;sb.disabled=false;sb.firstChild.textContent='Send message'};
$$('[data-enq]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();if(menu.open)menu.close();const v=b.dataset.enq,r=v&&$('input[name=topic][value="'+v+'"]',form);if(r)r.checked=true;if(!ok.hidden)fresh();hint();dlg.showModal();f.n.focus()}));
$$('#enq [data-close]').forEach(b=>b.onclick=()=>dlg.close());
dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});
const fail=(m,el)=>{er.textContent=m;er.hidden=false;if(el){el.setAttribute('aria-invalid','true');el.focus()}};
form.addEventListener('input',e=>{e.target.removeAttribute('aria-invalid');er.hidden=true});
form.addEventListener('submit',async e=>{e.preventDefault();if(sb.disabled)return;const n=f.n.value.trim(),m=f.e.value.trim(),o=f.o.value.trim(),t=f.t.value.trim();
 if(!n)return fail('Enter your name.',f.n);if(!mailish(m))return fail('That does not look like an email address.',f.e);if(!t)return fail('Write your message.',f.t);
 const subject=('[saminabano.com] '+SUBJ[topic()]+' from '+n).slice(0,120);
 sb.disabled=true;sb.firstChild.textContent='Sending';er.hidden=true;
 const bad=await deliver({name:n,email:m,subject,message:(o?'Organisation: '+o+'\n\n':'')+t,website:f.w.value,topic:TOPIC[topic()]});
 sb.disabled=false;sb.firstChild.textContent='Send message';
 if(bad)return fail(bad);
 form.reset();form.hidden=true;$('#eh').hidden=true;ok.hidden=false;$('#oks').textContent='Sent with the subject line: '+subject;$('#okh').focus()});
// follow my work: sent through the same mail service
const fol=$('#fol');if(fol)fol.addEventListener('submit',async e=>{e.preventDefault();const i=$('#fe'),s=$('#fs'),b=$('button',fol),m=i.value.trim();s.hidden=false;
 if(!mailish(m)){s.textContent='That does not look like an email address.';i.focus();return}
 b.disabled=true;s.textContent='Sending';
 const bad=await deliver({name:'A reader',email:m,subject:'[saminabano.com] Follow my work',message:'Please add me to your list. I would like to hear when you publish something new.',website:'',topic:'general'});
 b.disabled=false;s.textContent=bad||'Thank you. I will write to you when I publish something new.';if(!bad)fol.reset()});
// the figures count up once
const cu=new IntersectionObserver(es=>es.forEach(en=>{if(!en.isIntersecting)return;cu.unobserve(en.target);$$('[data-val]',en.target).forEach((el,k)=>{const v=+el.dataset.val,d=+el.dataset.dec||0,f=x=>x.toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
 if(still){el.textContent=f(v);return}const t0=performance.now()+k*150,T=1500;el.textContent=f(0);const step=t=>{const q=Math.min(1,Math.max(0,(t-t0)/T));el.textContent=f(v*(1-Math.pow(1-q,3)));if(q<1)requestAnimationFrame(step);else el.textContent=f(v)};requestAnimationFrame(step)})}),{threshold:.3});
$$('.nums').forEach(n=>cu.observe(n));
// the statement lights up as it is read
const lit=$('.lit');if(lit){const ws=$$('.lw',lit),upd=()=>{const r=lit.getBoundingClientRect(),vh=innerHeight,q=Math.min(1,Math.max(0,(vh*.92-r.top)/(r.height+vh*.42))),n=Math.round(q*ws.length*1.1);ws.forEach((w,k)=>w.classList.toggle('on',k<n))};
addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd()}
// Chatur: a conversation to try. An illustration, in English or Hindi. Nothing leaves the page.
(()=>{const box=$('#demo');if(!box)return;const chat=$('#dchat'),rep=$('#drep'),T={
en:{b:['Hello. What would you like to do?','Send me a photo of your ID card. I will fill in your profile.','Your profile is ready. Which trade, and which district?','I found openings that match. Shall I apply for you?','Applied. Ask me any time to see your applications.'],
u:['Find an apprenticeship','Photo sent','Electrician, Latur district','Yes, apply','Start again']},
hi:{b:['नमस्ते! आप क्या करना चाहेंगे?','अपने पहचान पत्र की फ़ोटो भेजिए। उसी से आपकी प्रोफ़ाइल भर जाएगी।','आपकी प्रोफ़ाइल तैयार है। किस काम में और किस ज़िले में रुचि है?','आपसे मेल खाती जगहें मिली हैं। क्या आपकी ओर से आवेदन कर दूँ?','आवेदन हो गया। अपने आवेदन देखने के लिए कभी भी पूछिए।'],
u:['अप्रेंटिसशिप ढूँढनी है','फ़ोटो भेज दी','इलेक्ट्रीशियन, लातूर ज़िला','हाँ, आवेदन कर दीजिए','फिर से शुरू करें']}};
let step=0,lang='en',timer;
const bub=(t,me)=>{const p=document.createElement('p');p.className=me?'u':'c';p.textContent=t;chat.append(p);chat.scrollTop=chat.scrollHeight};
const bot=()=>{rep.replaceChildren();const d=document.createElement('p');d.className='c typing';d.innerHTML='<i></i><i></i><i></i>';chat.append(d);chat.scrollTop=chat.scrollHeight;
 timer=setTimeout(()=>{d.remove();bub(T[lang].b[step]);const b=document.createElement('button');b.type='button';b.className='chip2';b.textContent=T[lang].u[step];
  b.onclick=()=>{if(step===T[lang].b.length-1)return start();bub(T[lang].u[step],true);step++;bot()};rep.append(b)},still?0:800)};
const start=()=>{clearTimeout(timer);step=0;chat.replaceChildren();chat.lang=rep.lang=lang;bot()};
$$('[data-lang]',box).forEach(b=>b.onclick=()=>{lang=b.dataset.lang;$$('[data-lang]',box).forEach(x=>x.setAttribute('aria-pressed',x===b));start()});
new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){o.disconnect();start()}},{threshold:.3}).observe(box)})();
// the paintings: a wall of frames, and one painting at a time when a frame is opened
(()=>{const g=$('#gal');if(!g)return;const items=$$('.pt',g),v=$('#view'),img=$('#vimg'),cnt=$('#vcnt'),pad=n=>String(n).padStart(2,'0');let k=0;
const show=n=>{k=(n+items.length)%items.length;const t=$('img',items[k]);img.src=t.src;img.alt=t.alt;cnt.textContent=pad(k+1)+' / '+pad(items.length);$('#vmed').textContent=items[k].dataset.m};
items.forEach((b,i)=>b.onclick=()=>{show(i);v.showModal()});
$('#vprev').onclick=()=>show(k-1);$('#vnext').onclick=()=>show(k+1);$('#vx').onclick=()=>v.close();
v.addEventListener('click',e=>{if(e.target===v||e.target.classList.contains('vw'))v.close()});
v.addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(k+1);if(e.key==='ArrowLeft')show(k-1)});
let x0=null;v.addEventListener('touchstart',e=>{x0=e.touches[0].clientX},{passive:true});v.addEventListener('touchend',e=>{if(x0===null)return;const dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>50)show(k+(dx<0?1:-1))},{passive:true});
const more=$('#galmore');if(more)more.onclick=()=>{$$('.pt[hidden]',g).forEach(b=>b.hidden=false);more.parentNode.hidden=true}})();
})();
"""

MOTION = r"""
/* movement. Everything arrives; nothing takes over the scroll. */
.js .rv{transition-delay:var(--d,0s)}
.js [data-split]:not(.sp){visibility:hidden}
.js [data-split] .w{display:inline-block;clip-path:inset(-.16em -.14em -.24em -.06em)}
.js [data-split] .w>span{display:inline-block;transform:translateY(140%);transition:transform .85s var(--ease);transition-delay:calc(var(--i,0)*60ms + var(--d,0s))}
.js [data-split].in .w>span{transform:none}
.js .ph img{clip-path:inset(0 100% 0 0);transition:clip-path 1.15s var(--ease)}.js .ph.in img{clip-path:inset(0)}
.ticks i{position:relative;overflow:hidden}.ticks i.on{background:rgba(255,255,255,.28)}
.ticks i::after{content:"";position:absolute;inset:0;background:var(--gold);transform:scaleX(0);transform-origin:left}.ticks i.on::after{transform:none}
.js .ticks i.on::after{animation:tick 6.5s linear both}.js .ctl.off .ticks i.on::after{animation:none}
@keyframes tick{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.js .fr.on img{animation-duration:9s}@keyframes cam{from{transform:scale(1)}to{transform:scale(1.06)}}
.mq{overflow:hidden;background:var(--black);border-top:1px solid #2e2a2f;padding:16px 0}
.mq-t{display:flex;width:max-content;white-space:nowrap;animation:mq 62s linear infinite}.mq:hover .mq-t{animation-play-state:paused}
.mq-g{display:flex;align-items:center;gap:32px;padding-right:32px}
.mq-g span{font:400 clamp(17px,1.5vw,22px)/1 var(--serif);color:#cfcac1}.mq-g .ld{font:500 11px/1 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
.mq-g b{width:5px;height:5px;border-radius:50%;background:var(--rani);flex:none}
@keyframes mq{to{transform:translateX(-50%)}}
.state{background:var(--black);padding-block:clamp(64px,8.6vw,150px);border-top:1px solid #2e2a2f}
.lit{font:400 clamp(30px,4.5vw,74px)/1.1 var(--serif);letter-spacing:-.028em;color:#fffdf9;max-width:19em;margin:0}
.lit .g{color:var(--gold);font-style:italic}
.js .lit .lw{opacity:.18;transition:opacity .4s ease}.js .lit .lw.on{opacity:1}
.fprog{height:1px;background:var(--rule);margin-top:8px;position:relative}.fprog i{position:absolute;left:0;top:-1px;height:3px;background:var(--acc);width:calc(7% + var(--fp,0)*93%);transition:width .35s var(--ease)}
.txl .ic,.pill .ic,.list i{transition:transform .25s var(--ease)}.txl:hover .ic,.pill:hover .ic{transform:translateX(3px)}.list a:hover i{transform:translate(2px,-2px)}
.jc figure img{transition:transform .9s var(--ease)}.jc:hover figure img{transform:scale(1.05)}
.js .pan.on,.js .st.on{animation:rise .6s var(--ease) both}@keyframes rise{from{opacity:0;transform:translateY(14px)}}
.sig{overflow:hidden;margin-top:clamp(36px,4.4vw,70px);border-top:1px solid var(--rule);padding-top:20px}
.sig div{display:flex;width:max-content;white-space:nowrap;animation:mq 80s linear infinite}
.sig span{font:400 clamp(64px,10vw,160px)/1.05 var(--serif);letter-spacing:-.03em;color:transparent;-webkit-text-stroke:1px #5a555d;padding-right:.4em}
.sig em{font-style:italic}.sig i{font-style:normal;-webkit-text-stroke:0;color:var(--rani)}
.sig+.foot{margin-top:20px}
@media (prefers-reduced-motion:reduce){.mq-t,.sig div{animation:none!important}.js .lit .lw{opacity:1}}
.demo{background:#17151a;color:#e9e5dc;border-radius:26px;padding:18px;width:min(100%,450px);margin-left:auto;box-shadow:0 34px 60px -34px rgba(0,0,0,.5)}
.dtop{display:flex;align-items:center;gap:12px;padding-bottom:14px;border-bottom:1px solid #2e2a2f}
.dav{width:38px;height:38px;border-radius:50%;background:var(--gold);color:#1c1814;display:grid;place-items:center;font:500 19px/1 var(--serif);flex:none}
.dtop b{display:block;font-weight:500;color:#fffdf9}.dtop small{display:block;font-size:11.5px;line-height:1.35;color:#a09b92}
.dlang{margin-left:auto;display:flex;border:1px solid #3a363b;border-radius:30px;overflow:hidden;flex:none}
.dlang button{font-size:12px;padding:7px 12px;color:#cfcac1}.dlang button[aria-pressed=true]{background:var(--gold);color:#1c1814}
.dchat{display:grid;align-content:start;gap:8px;height:310px;overflow-y:auto;padding:16px 2px;scrollbar-width:none}.dchat::-webkit-scrollbar{display:none}
.dchat p{margin:0;padding:9px 13px;border-radius:15px;font-size:14px;line-height:1.42;max-width:84%}
.dchat .c{background:#262227;justify-self:start;border-bottom-left-radius:4px}.dchat .u{background:var(--gold);color:#1c1814;justify-self:end;border-bottom-right-radius:4px}
.js .dchat p{animation:rise .35s var(--ease) both}
.dchat .typing{display:flex;gap:4px;padding:14px}.typing i{width:6px;height:6px;border-radius:50%;background:#8d887f;animation:dot 1s infinite}.typing i:nth-child(2){animation-delay:.15s}.typing i:nth-child(3){animation-delay:.3s}
@keyframes dot{0%,60%,100%{opacity:.3;transform:none}30%{opacity:1;transform:translateY(-3px)}}
.drep{min-height:48px;display:flex;justify-content:flex-end;align-items:center;padding-top:6px}
.chip2{font-size:13.5px;padding:10px 17px;border-radius:30px;border:1px solid var(--gold);color:var(--gold)}.chip2:hover{background:var(--gold);color:#1c1814}
.demo .fine{margin:10px 2px 0;font-size:11.5px;color:#a09b92}
@media (max-width:780px){.demo{margin-inline:auto}.pan:nth-of-type(even)>div:first-child{order:0}.tabs{padding-bottom:6px}}
.gal{columns:4;column-gap:clamp(10px,1.2vw,18px)}
.pt{display:block;width:100%;margin:0 0 clamp(10px,1.2vw,18px);break-inside:avoid;overflow:hidden;background:#1e1b1e;outline:1px solid rgba(255,255,255,.12);outline-offset:-1px;cursor:zoom-in}
.pt{position:relative}.pt[hidden]{display:none}.pt small{position:absolute;left:8px;bottom:8px;font-size:10px;letter-spacing:.12em;text-transform:uppercase;background:rgba(20,18,19,.8);color:#fffdf9;padding:4px 8px}#vmed{color:var(--gold)}.pt img{width:100%;transition:transform .7s var(--ease)}.pt:hover img,.pt:focus-visible img{transform:scale(1.04)}
.pt:focus-visible{outline:2px solid var(--rani);outline-offset:2px}
#view{background:transparent;width:100vw;max-width:none;height:100svh;max-height:none;margin:0;border-radius:0;color:#e9e5dc;--rule:rgba(255,255,255,.45);--hd:#fffdf9;--acc:var(--gold)}
#view::backdrop{background:rgba(8,7,8,.95)}
.vw{height:100%;display:grid;grid-template-rows:minmax(0,1fr) auto;place-items:center;padding:56px 14px 20px;gap:14px}
#vimg{max-width:min(94vw,1300px);max-height:100%;width:auto;height:auto;object-fit:contain;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.vctl{display:flex;align-items:center;gap:16px}#view .x{color:#fffdf9;right:16px;top:12px}
@media (max-width:1180px){.gal{columns:3}}@media (max-width:780px){.gal{columns:2}}
"""
