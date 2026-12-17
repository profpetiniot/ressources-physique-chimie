/* Cartes mentales : flèches courbes du thème central vers chaque carte, version A4 imprimable,
   boutons « Télécharger (PDF) » et « Imprimer ».
   La page définit PDF_CARTE (le PDF A4 en base64) et NOM_PDF avant de charger ce script.
   © 2026 Claude PETINIOT – Tous droits réservés */
(function(){
  const carte=document.getElementById("carte");
  if(!carte)return;
  /* Boutons — activés en premier : une erreur dans le dessin des flèches ne peut pas les bloquer */
  const sur=()=>{try{dessiner();}catch(e){}};
  const bi=document.getElementById("btn-imprimer"),bp=document.getElementById("btn-pdf");
  if(bi)bi.onclick=()=>{sur();window.print();};
  /* Téléchargement : vrai lien <a download> vers le PDF, préparé dès l'ouverture. Sur iPhone/iPad, le PDF
     s'ouvre dans un nouvel onglet (Partager > Enregistrer dans Fichiers). Une ligne toujours visible
     propose aussi d'ouvrir le PDF dans un onglet (utile quand un poste géré bloque les téléchargements). */
  if(bp){
    if(typeof PDF_CARTE==="string"&&PDF_CARTE){
      const bin=atob(PDF_CARTE),oct=new Uint8Array(bin.length);
      for(let i=0;i<bin.length;i++)oct[i]=bin.charCodeAt(i);
      const nom=(typeof NOM_PDF==="string"&&NOM_PDF)||"carte-mentale.pdf";
      const url=URL.createObjectURL(new Blob([oct],{type:"application/pdf"}));
      const ios=/iPad|iPhone|iPod/.test(navigator.userAgent)||(navigator.platform==="MacIntel"&&navigator.maxTouchPoints>1);
      const lien=document.createElement("a");
      lien.className=bp.className;lien.id=bp.id;lien.innerHTML=bp.innerHTML;lien.href=url;lien.download=nom;
      lien.style.textDecoration="none";
      if(ios){lien.target="_blank";lien.rel="noopener";}
      bp.parentNode.replaceChild(lien,bp);
      const aide=document.createElement("p");
      aide.className="aide-pdf";
      aide.innerHTML='Le PDF arrive dans le dossier <strong>Téléchargements</strong>. Le téléchargement ne démarre pas ? '+
        '<a href="'+url+'" target="_blank" rel="noopener">Ouvrir le PDF dans un nouvel onglet</a>, puis l’enregistrer ou l’imprimer depuis cet onglet.';
      const barre=lien.parentNode;barre.parentNode.insertBefore(aide,barre.nextSibling);
    }else{
      bp.onclick=()=>{sur();window.print();};
    }
  }

  const zone=document.getElementById("imp-zone"),impr=document.getElementById("impression");

  /* Version A4 : copie de la carte (thème + cartes) dans le bloc d'impression */
  const copie=carte.cloneNode(true);
  copie.id="imp-carte";
  copie.querySelector("svg.liens").id="imp-liens";
  zone.appendChild(copie);

  /* Taille du texte de la version A4 : la plus grande qui tient sur la page */
  function ajuster(){
    let fs=10;
    impr.style.setProperty("--fs",fs+"pt");
    while(fs>6&&copie.scrollHeight>zone.clientHeight){fs-=.25;impr.style.setProperty("--fs",fs+"pt");}
  }

  function trace(boite,etroit,pre){
    const svg=boite.querySelector("svg.liens"),hub=boite.querySelector(".mindmap-hub");
    const R=boite.getBoundingClientRect(),h=hub.getBoundingClientRect();
    if(!R.width)return;
    svg.setAttribute("viewBox","0 0 "+R.width+" "+R.height);
    const hx=h.left+h.width/2-R.left,hy=h.top+h.height/2-R.top,rayon=h.width/2;
    let defs="<defs>",dernier=0;const chemins=[];
    boite.querySelectorAll(".branch").forEach((b,k)=>{
      const c=getComputedStyle(b).getPropertyValue("--branch-c").trim()||"#c89b3c";
      defs+='<marker id="pointe'+pre+k+'" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="'+c+'"/></marker>';
      const r=b.getBoundingClientRect(),bx=r.left-R.left,by=r.top-R.top,bw=r.width,bh=r.height;
      let d;
      if(etroit){
        /* téléphone : courbe depuis la tige de gauche vers le bord gauche de la carte */
        const gx=14,ty=by+28;
        d="M"+gx+","+(ty-34)+" L"+gx+","+(ty-20)+" Q"+gx+","+ty+" "+(bx-6)+","+ty;
        dernier=ty;
      }else{
        /* arrivée : milieu du bord de la carte tourné vers le thème */
        const cx=bx+bw/2,cy=by+bh/2;let tx,ty;
        if(Math.abs(cx-hx)<bw/3){tx=cx;ty=cy<hy?by+bh+6:by-6;}
        else{tx=cx<hx?bx+bw+6:bx-6;ty=Math.min(Math.max(hy,by+30),by+bh-30);}
        /* arc doux : points de contrôle décalés perpendiculairement, même sens pour toutes les flèches */
        const ang=Math.atan2(ty-hy,tx-hx)-0.18,sx=hx+Math.cos(ang)*(rayon+4),sy=hy+Math.sin(ang)*(rayon+4);
        const dx=tx-sx,dy=ty-sy,L=Math.hypot(dx,dy)||1,nx=-dy/L,ny=dx/L,kk=L*0.22;
        d="M"+sx+","+sy+" C"+(sx+dx/3+nx*kk)+","+(sy+dy/3+ny*kk)+" "+(sx+2*dx/3+nx*kk*.7)+","+(sy+2*dy/3+ny*kk*.7)+" "+tx+","+ty;
      }
      chemins.push('<path class="lien" d="'+d+'" stroke="'+c+'" marker-end="url(#pointe'+pre+k+')"/>');
    });
    if(etroit){ /* tige grise commune, du thème jusqu'à la dernière carte */
      const y0=hy+rayon*0.5;
      chemins.unshift('<path class="lien" stroke="#9fbdc0" d="M'+(hx-rayon*0.6)+","+y0+" C14,"+(y0+10)+" 14,"+(y0+30)+" 14,"+(y0+60)+" L14,"+(dernier-20)+'"/>');
    }
    svg.innerHTML=defs+"</defs>"+chemins.join("");
  }

  function dessiner(){
    trace(carte,window.matchMedia("screen and (max-width:900px)").matches,"e");
    ajuster();
    trace(copie,false,"i");
  }
  window.addEventListener("resize",sur);
  window.addEventListener("load",sur);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(sur);
  sur();

})();
