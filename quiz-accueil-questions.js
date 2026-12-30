/* © 2026 Claude PETINIOT – Tous droits réservés
   QUESTIONS DU QUIZ DE L'ACCUEIL (section « S'entraîner »)
   Chaque question : Q(niveau, code du chapitre, énoncé, [bonne réponse, explication],
                       [mauvaise réponse, remédiation], [mauvaise réponse, remédiation], …)
   La bonne réponse est TOUJOURS donnée en premier : l'ordre est mélangé à l'affichage.
   Pas de guillemet droit " dans les textes (utiliser « » ou l'apostrophe). */
var QUIZ_ACCUEIL = [];
function Q(niv, code, q, bonne) {
  QUIZ_ACCUEIL.push({ niv: niv, code: code, q: q, bonne: bonne, fausses: Array.prototype.slice.call(arguments, 4) });
}

/* ===================================================================== 6e */
/* ---------- A1 · Les matériaux et leurs utilisations ---------- */
Q("6e","A1","Qu'est-ce qu'un matériau ?",
 ["Toute matière qui entre dans la fabrication d'un objet","Le bois, le verre ou l'acier sont des matériaux : on s'en sert pour fabriquer des objets."],
 ["Un objet fabriqué par l'Homme","Un objet est défini par sa forme, sa couleur et sa fonction ; le matériau, c'est la matière dont il est fait."],
 ["Un outil qui sert à fabriquer","Un outil est un objet. Le matériau est la matière qui le compose (par exemple l'acier d'un marteau)."],
 ["Une matière qui ne se trouve que dans la nature","Les matières plastiques sont fabriquées à partir du pétrole et ce sont pourtant des matériaux."]);
Q("6e","A1","Lequel de ces mots désigne un objet et non un matériau ?",
 ["Une chaise","La chaise est un objet : elle a une forme et une fonction. Elle peut être en bois, en métal ou en plastique."],
 ["Le bois","Le bois est un matériau : c'est la matière qui sert à fabriquer des objets comme une chaise."],
 ["Le verre","Le verre est un matériau (famille des céramiques/minérales), utilisé pour fabriquer des verres, des vitres…"],
 ["Le cuivre","Le cuivre est un matériau métallique, utilisé par exemple pour fabriquer des fils électriques."]);
Q("6e","A1","Un même objet, une cuillère par exemple, peut-il être fabriqué avec des matériaux différents ?",
 ["Oui : en métal, en bois ou en plastique","Un même objet peut être fabriqué dans plusieurs matériaux différents, selon l'usage et le prix."],
 ["Non, chaque objet a un seul matériau possible","Pense aux cuillères en bois, en inox ou en plastique : elles ont la même fonction mais pas le même matériau."],
 ["Seulement s'il est cassé","La fabrication ne dépend pas d'une casse : on choisit le matériau selon les propriétés recherchées."],
 ["Non, sauf pour les objets en verre","Le verre n'a rien de particulier ici : presque tous les objets peuvent être fabriqués dans des matériaux variés."]);
Q("6e","A1","De quelle famille de matériaux le PVC fait-il partie ?",
 ["Les matières plastiques","Le PVC, comme le polyéthylène ou le polystyrène, est une matière plastique fabriquée à partir du pétrole."],
 ["Les matériaux métalliques","Les métaux (fer, cuivre, aluminium…) proviennent des minerais. Le PVC n'est pas un métal."],
 ["Les matériaux organiques","Les matériaux organiques viennent des végétaux ou des animaux (bois, coton, cuir). Le PVC vient du pétrole."],
 ["Les céramiques ou minérales","Les céramiques (verre, porcelaine, brique) sont issues de roches, d'argile ou de sable, pas du pétrole."]);
Q("6e","A1","D'où proviennent les matériaux organiques ?",
 ["Des végétaux ou des animaux","Le bois, le coton, la laine, le cuir ou le papier proviennent d'êtres vivants : ce sont des matériaux organiques."],
 ["Du pétrole","Le pétrole donne les matières plastiques, une autre famille de matériaux."],
 ["Des minerais","Les minerais donnent les métaux (fer, cuivre, aluminium…)."],
 ["Du sable et de l'argile","Le sable et l'argile donnent les céramiques et les matériaux minéraux (verre, brique, porcelaine)."]);
Q("6e","A1","Dans quelle famille range-t-on le verre ?",
 ["Les céramiques ou matières minérales","Le verre est fabriqué à partir de sable : il appartient à la famille des céramiques/minérales, comme la porcelaine et la brique."],
 ["Les matières plastiques","Certains objets transparents sont en plastique, mais le verre, lui, vient du sable."],
 ["Les matériaux métalliques","Le verre n'est pas un métal : il ne conduit pas le courant et n'est pas issu d'un minerai métallique."],
 ["Les matériaux organiques","Le verre ne provient ni d'un végétal ni d'un animal."]);
Q("6e","A1","Lequel de ces matériaux est métallique ?",
 ["L'aluminium","L'aluminium est un métal, obtenu à partir d'un minerai (la bauxite)."],
 ["Le polystyrène","Le polystyrène est une matière plastique, issue du pétrole."],
 ["Le cuir","Le cuir est un matériau organique, d'origine animale."],
 ["La porcelaine","La porcelaine est une céramique, fabriquée à partir d'argile."]);
Q("6e","A1","Garder un objet et l'utiliser à nouveau pour la même fonction (revendre un vélo d'occasion, par exemple), c'est…",
 ["Le réemploi","Réemployer, c'est utiliser de nouveau un objet pour sa fonction initiale."],
 ["Le recyclage","Recycler, c'est transformer la matière pour fabriquer un nouveau produit : le vélo serait fondu, pas revendu."],
 ["La valorisation énergétique","La valorisation énergétique récupère l'énergie d'un déchet, souvent en le brûlant."],
 ["La réutilisation","Réutiliser, c'est donner un nouvel usage à l'objet (par exemple un pneu transformé en balançoire)."]);
Q("6e","A1","Transformer des bouteilles en plastique usagées en fibres pour fabriquer des polaires, c'est…",
 ["Le recyclage","La matière des bouteilles est transformée pour fabriquer un nouveau produit : c'est du recyclage."],
 ["Le réemploi","Le réemploi garde l'objet tel quel pour la même fonction. Ici, la bouteille n'existe plus en tant que bouteille."],
 ["La valorisation énergétique","On ne brûle pas les bouteilles pour récupérer de l'énergie : on réutilise leur matière."],
 ["Le gaspillage","C'est au contraire une façon d'éviter le gaspillage des ressources."]);
Q("6e","A1","Pourquoi ne faut-il jamais jeter un matériau dans la nature ?",
 ["Certains mettent des centaines, voire des milliers d'années à disparaître","Le temps de décomposition varie énormément selon le matériau : un papier disparaît en quelques mois, une bouteille en verre en plusieurs milliers d'années."],
 ["Parce que tous disparaissent en quelques jours","C'est faux : seuls certains déchets (papier, trognon de pomme) disparaissent assez vite, en quelques semaines ou quelques mois."],
 ["Parce que la nature les transforme tous en plastique","La nature ne fabrique pas de plastique : le problème est la durée de décomposition et la pollution."],
 ["Seulement parce que c'est interdit","C'est interdit, mais surtout parce que les déchets polluent longtemps : certains matériaux restent des siècles."]);
Q("6e","A1","Parmi ces déchets, lequel met le plus de temps à se décomposer dans la nature ?",
 ["Une bouteille en verre","Une bouteille en verre met plusieurs milliers d'années à disparaître (de l'ordre de 4 000 ans)."],
 ["Un journal","Le papier se décompose en quelques mois."],
 ["Un trognon de pomme","Un trognon de pomme se décompose en quelques mois au plus."],
 ["Un mouchoir en papier","Le papier se décompose en quelques mois."]);
Q("6e","A1","Que fait l'Homme quand il prélève trop de ressources naturelles pour fabriquer des matériaux ?",
 ["Il épuise les sols, détruit les forêts et fait disparaître des espèces","La surexploitation des ressources a un fort impact sur l'environnement."],
 ["Rien de grave, les ressources sont illimitées","Les ressources ne sont pas illimitées : les minerais et le pétrole, par exemple, existent en quantité limitée."],
 ["Il augmente la quantité de minerai sur Terre","Extraire du minerai en diminue la quantité disponible ; on ne peut pas en créer."],
 ["Il rend l'air plus pur","La transformation des matériaux pollue très souvent l'air, l'eau et les sols."]);

/* ---------- A2 · Comment trier les matériaux ---------- */
Q("6e","A2","Que faut-il approcher d'un matériau pour savoir s'il est attiré par un aimant ?",
 ["Un aimant","On approche simplement un aimant et on observe s'il y a attraction."],
 ["Une pile","La pile sert à tester si un matériau conduit le courant, pas à tester le magnétisme."],
 ["Une lampe","La lampe sert de témoin dans le test de conduction électrique."],
 ["Un thermomètre","Le thermomètre mesure une température : il ne dit rien du magnétisme."]);
Q("6e","A2","Quels métaux sont attirés par un aimant ?",
 ["Le fer, le nickel, le cobalt et la plupart des aciers","Ces métaux sont attirés par un aimant. Les autres métaux courants (cuivre, aluminium, or, argent, zinc) ne le sont pas."],
 ["Tous les métaux","Une canette en aluminium ou un fil de cuivre ne sont pas attirés par un aimant : tous les métaux ne le sont pas."],
 ["Uniquement l'or et l'argent","L'or et l'argent ne sont pas attirés par un aimant."],
 ["Aucun métal","Un clou en fer est attiré par un aimant : c'est même ainsi qu'on trie le fer des autres déchets."]);
Q("6e","A2","Au centre de tri, on veut séparer les canettes en acier des canettes en aluminium. Que peut-on utiliser ?",
 ["Un aimant (ou un électroaimant)","L'acier, alliage à base de fer, est attiré par l'aimant ; l'aluminium ne l'est pas."],
 ["Une lampe et une pile","Les deux métaux conduisent le courant : la lampe brillerait dans les deux cas."],
 ["De l'eau salée","L'eau salée ne permet pas de distinguer ces deux métaux."],
 ["Une balance","Deux canettes peuvent avoir des masses proches : la balance ne permet pas un tri fiable."]);
Q("6e","A2","Une canette en aluminium est-elle attirée par un aimant ?",
 ["Non","L'aluminium est un métal, mais il n'est pas attiré par un aimant."],
 ["Oui, comme tous les métaux","Attention : tous les métaux ne sont pas attirés. Seuls le fer, le nickel, le cobalt et la plupart des aciers le sont."],
 ["Oui, si elle est vide","Le fait d'être vide ou pleine ne change rien : l'aluminium n'est pas attiré par un aimant."],
 ["Seulement si l'aimant est chaud","La température de l'aimant ne rend pas l'aluminium attirable."]);
Q("6e","A2","Pour tester si un matériau conduit le courant, on réalise un circuit avec…",
 ["Une pile, une lampe et le matériau à tester","Si la lampe brille, le matériau laisse passer le courant : il est conducteur."],
 ["Un aimant et le matériau","L'aimant sert à tester le magnétisme, pas la conduction électrique."],
 ["Un élastique et des masses","Les masses accrochées à un élastique servent à étudier l'élasticité."],
 ["Une éprouvette graduée","L'éprouvette sert à mesurer des volumes de liquide."]);
Q("6e","A2","Dans le test de conduction, la lampe brille. Que peut-on dire du matériau ?",
 ["Il est conducteur","Il laisse passer le courant électrique, donc la lampe brille."],
 ["Il est isolant","Un isolant ne laisse pas passer le courant : la lampe resterait éteinte."],
 ["Il est attiré par un aimant","Ce test ne dit rien du magnétisme : le cuivre conduit le courant sans être attiré par un aimant."],
 ["Il est élastique","L'élasticité se teste avec des masses suspendues, pas avec une lampe."]);
Q("6e","A2","Lequel de ces matériaux est isolant ?",
 ["Le plastique","Le plastique ne laisse pas passer le courant : c'est pour cela qu'il entoure les fils électriques."],
 ["Le cuivre","Le cuivre est un très bon conducteur : on l'utilise dans les fils électriques."],
 ["L'aluminium","L'aluminium est un métal, et les métaux conduisent le courant."],
 ["L'eau salée","L'eau salée conduit le courant électrique."]);
Q("6e","A2","L'eau pure conduit-elle le courant électrique ?",
 ["Très peu : on la considère comme isolante","L'eau pure conduit très mal le courant. En revanche, l'eau salée ou l'eau du robinet le conduisent."],
 ["Oui, très bien","C'est l'eau salée (ou l'eau du robinet, qui contient des substances dissoutes) qui conduit le courant, pas l'eau pure."],
 ["Oui, seulement si elle est chaude","La température ne transforme pas l'eau pure en bon conducteur."],
 ["Non, et l'eau salée non plus","L'eau salée, elle, conduit le courant : c'est ce qui la distingue de l'eau pure."]);
Q("6e","A2","Parmi l'or, l'argent et le cuivre, que peut-on dire ?",
 ["Ce sont de très bons conducteurs électriques","Ces métaux conduisent très bien le courant ; le cuivre est utilisé dans les fils électriques."],
 ["Ce sont des isolants","Les métaux conduisent le courant : ils ne sont pas isolants."],
 ["Ils sont attirés par un aimant","L'or, l'argent et le cuivre ne sont pas attirés par un aimant."],
 ["Ils ne sont pas des métaux","Ce sont bien des métaux, et de très bons conducteurs."]);
Q("6e","A2","Quand on accroche des masses de plus en plus grandes à un élastique, il…",
 ["S'allonge de plus en plus","Plus la masse accrochée est grande, plus l'élastique s'allonge."],
 ["Se raccourcit","Un élastique tiré par une masse s'étire : il ne se raccourcit pas."],
 ["Garde la même longueur","On observe un allongement qui augmente avec la masse."],
 ["Devient conducteur","L'allongement ne change pas la conduction électrique du matériau."]);
Q("6e","A2","Deux élastiques de même taille, avec les mêmes masses, ne s'allongent pas de la même façon. Qu'en déduit-on ?",
 ["Ils ne sont probablement pas faits du même matériau","Deux élastiques identiques devraient avoir les mêmes allongements : une différence indique sans doute des matériaux différents."],
 ["Ils sont faits du même matériau","Si le matériau était le même (et les dimensions aussi), les allongements seraient les mêmes."],
 ["L'un des deux est attiré par un aimant","Le magnétisme n'a rien à voir avec l'allongement d'un élastique."],
 ["Les masses ont changé de valeur","On a utilisé les mêmes masses : c'est le matériau qui fait la différence."]);
Q("6e","A2","Pourquoi les fils électriques sont-ils entourés d'une gaine en plastique ?",
 ["Parce que le plastique est isolant et protège des chocs électriques","Le cuivre conduit le courant, la gaine en plastique isolante empêche de le toucher."],
 ["Parce que le plastique conduit mieux que le cuivre","C'est l'inverse : le plastique est isolant, le cuivre est conducteur."],
 ["Parce que le plastique est attiré par les aimants","Le plastique n'est pas attiré par un aimant, et ce n'est pas le rôle de la gaine."],
 ["Pour que le courant aille plus vite","La gaine ne change pas le courant : elle sert à isoler et à protéger."]);

/* ---------- A3 · États physiques et changement d'état ---------- */
Q("6e","A3","Quels sont les trois états physiques de la matière ?",
 ["Solide, liquide et gazeux","La matière peut se trouver à l'état solide, liquide ou gazeux."],
 ["Chaud, tiède et froid","Ce sont des températures, pas des états physiques."],
 ["Glace, eau et nuage","Ce sont des formes de l'eau. Attention : un nuage est fait de gouttelettes, pas de gaz."],
 ["Dur, mou et transparent","Ce sont des propriétés, pas les états physiques."]);
Q("6e","A3","Quel état a une forme propre et peut se saisir à la main ?",
 ["L'état solide","Un solide garde sa forme, quel que soit le récipient."],
 ["L'état liquide","Un liquide coule et prend la forme du récipient : il n'a pas de forme propre."],
 ["L'état gazeux","Un gaz occupe tout le volume disponible : il n'a pas de forme propre."],
 ["Les trois états","Seul le solide a une forme propre."]);
Q("6e","A3","Comment est la surface libre d'un liquide au repos ?",
 ["Plane et horizontale","La surface libre d'un liquide au repos est plane et horizontale, même si on incline le récipient."],
 ["Inclinée comme le récipient","Même quand le récipient est penché, la surface libre reste horizontale."],
 ["Bombée vers le haut","La surface libre est plane (on observe seulement un petit ménisque contre les parois)."],
 ["Un liquide n'a pas de surface libre","Un liquide a une surface libre : c'est la partie en contact avec l'air."]);
Q("6e","A3","Quelle est la particularité d'un gaz ?",
 ["Il occupe tout le volume disponible","Un gaz n'a ni forme propre ni volume propre : il remplit tout le récipient."],
 ["Il a une forme propre","C'est le solide qui a une forme propre."],
 ["Il a une surface libre plane et horizontale","C'est le liquide qui a une surface libre."],
 ["Il est toujours visible","La vapeur d'eau, par exemple, est invisible."]);
Q("6e","A3","La vapeur d'eau est-elle visible ?",
 ["Non, elle est invisible","La vapeur d'eau est un gaz invisible. La « fumée » blanche au-dessus d'une casserole est faite de fines gouttelettes d'eau liquide."],
 ["Oui, c'est la fumée blanche au-dessus de l'eau qui bout","Cette fumée blanche est formée de gouttelettes d'eau liquide : la vapeur, elle, ne se voit pas."],
 ["Oui, ce sont les nuages","Les nuages sont faits de gouttelettes d'eau liquide ou de cristaux de glace, pas de vapeur."],
 ["Seulement la nuit","La vapeur d'eau est invisible, de jour comme de nuit."]);
Q("6e","A3","Comment appelle-t-on le passage de l'état solide à l'état liquide ?",
 ["La fusion","La glace qui fond devient de l'eau liquide : c'est la fusion."],
 ["La solidification","La solidification est le passage inverse, du liquide au solide."],
 ["La vaporisation","La vaporisation est le passage du liquide au gaz."],
 ["La liquéfaction","La liquéfaction est le passage du gaz au liquide."]);
Q("6e","A3","Comment appelle-t-on le passage de l'état liquide à l'état gazeux ?",
 ["La vaporisation","La vaporisation peut se faire par évaporation ou par ébullition."],
 ["La liquéfaction","La liquéfaction est le passage inverse, du gaz au liquide."],
 ["La fusion","La fusion est le passage du solide au liquide."],
 ["La sublimation","La sublimation est le passage direct du solide au gaz."]);
Q("6e","A3","De la buée se forme sur un miroir froid de la salle de bain. Quel changement d'état est-ce ?",
 ["La liquéfaction (gaz → liquide)","La vapeur d'eau invisible de l'air se transforme en gouttelettes liquides au contact du miroir froid."],
 ["La vaporisation","La vaporisation est le passage du liquide au gaz : ici, c'est l'inverse qui se produit."],
 ["La fusion","La fusion concerne un solide qui devient liquide : il n'y a pas de solide ici."],
 ["La solidification","On n'obtient pas de glace sur le miroir mais de l'eau liquide."]);
Q("6e","A3","Le linge sèche sur un étendoir à température ambiante. Que se passe-t-il ?",
 ["L'eau s'évapore : c'est une vaporisation lente","L'évaporation se produit à la surface du liquide, à température ambiante."],
 ["L'eau bout","L'ébullition de l'eau se produit à 100 °C (à pression normale), pas sur un étendoir."],
 ["L'eau se solidifie","La solidification donnerait de la glace, pas du linge sec."],
 ["L'eau disparaît complètement de la Terre","L'eau ne disparaît pas : elle passe dans l'air sous forme de vapeur d'eau."]);
Q("6e","A3","À pression normale, à quelle température l'eau pure bout-elle ?",
 ["100 °C","À pression normale, l'eau pure bout à 100 °C."],
 ["0 °C","À 0 °C, l'eau pure se solidifie (ou la glace fond) : c'est la température de fusion."],
 ["37 °C","37 °C est la température du corps humain, pas celle de l'ébullition de l'eau."],
 ["50 °C","L'eau n'est pas encore en ébullition à 50 °C (à pression normale)."]);
Q("6e","A3","Que se passe-t-il pour la température de l'eau pure pendant qu'elle se solidifie ?",
 ["Elle reste constante : c'est le palier","Pour un corps pur, la température reste constante pendant le changement d'état (0 °C pour l'eau)."],
 ["Elle continue de baisser régulièrement","Pendant la solidification d'un corps pur, la température ne baisse plus : elle forme un palier."],
 ["Elle augmente","On refroidit l'eau : la température ne monte pas, elle reste stable pendant le changement d'état."],
 ["Elle devient négative tout de suite","La température reste à 0 °C tant que toute l'eau n'est pas solidifiée."]);
Q("6e","A3","On refroidit de l'eau salée. Que montre la courbe de température ?",
 ["Pas de palier : la température continue de baisser pendant la solidification","L'eau salée est un mélange : elle n'a pas de palier net comme l'eau pure."],
 ["Un palier à 0 °C, comme l'eau pure","Le palier à 0 °C caractérise l'eau pure. Le sel change ce comportement."],
 ["Un palier à 100 °C","100 °C concerne l'ébullition de l'eau pure, pas sa solidification."],
 ["Une température qui remonte","On refroidit : la température ne remonte pas."]);
Q("6e","A3","Quel est le contraire d'un corps pur ?",
 ["Un mélange","Un corps pur ne contient qu'une seule substance ; un mélange en contient plusieurs (l'eau salée, par exemple)."],
 ["Un corps sale","« Pur » ne veut pas dire « propre » ici : il s'agit d'une seule substance."],
 ["Un solide","Un corps pur peut être solide, liquide ou gazeux."],
 ["Un gaz","Un gaz peut être un corps pur (le dioxygène) ou un mélange (l'air)."]);

/* ---------- B1 · Masse et volume ---------- */
Q("6e","B1","Avec quel instrument mesure-t-on une masse ?",
 ["Une balance","La balance mesure la masse d'un objet ou d'un liquide."],
 ["Une éprouvette graduée","L'éprouvette graduée mesure des volumes de liquide."],
 ["Un thermomètre","Le thermomètre mesure une température."],
 ["Une règle","La règle mesure des longueurs."]);
Q("6e","B1","Quelle est l'unité de masse du système international ?",
 ["Le kilogramme (kg)","Le kilogramme est l'unité internationale de masse ; le gramme en est un sous-multiple pratique (1 kg = 1 000 g)."],
 ["Le litre (L)","Le litre est une unité de volume."],
 ["Le mètre cube (m³)","Le mètre cube est l'unité internationale de volume, pas de masse."],
 ["Le degré (°C)","Le degré Celsius sert à exprimer une température."]);
Q("6e","B1","Combien de grammes y a-t-il dans 1 kg ?",
 ["1 000 g","« Kilo » signifie mille : 1 kg = 1 000 g."],
 ["100 g","100 g = 1 hg (hectogramme), soit 0,1 kg."],
 ["10 g","10 g = 1 dag (décagramme), soit 0,01 kg."],
 ["10 000 g","10 000 g = 10 kg."]);
Q("6e","B1","On veut mesurer la masse de 70 g d'eau dans un bécher. Que faut-il faire après avoir posé le bécher vide sur la balance ?",
 ["Faire la tare (remettre la balance à zéro), puis verser l'eau","La tare retire la masse du bécher : la balance n'affiche ensuite que la masse de l'eau."],
 ["Verser l'eau directement et lire la valeur","La balance afficherait alors la masse du bécher ET de l'eau."],
 ["Retirer le bécher et verser l'eau sur le plateau","On ne verse jamais un liquide directement sur le plateau de la balance."],
 ["Éteindre la balance","Une balance éteinte ne mesure rien : il faut faire la tare."]);
Q("6e","B1","Avant de peser, que faut-il repérer sur une balance ?",
 ["Sa masse maximale et sa précision","On ne doit pas dépasser la masse maximale, et la précision indique le plus petit écart qu'elle peut mesurer."],
 ["Sa couleur","La couleur ne change rien à la mesure."],
 ["Sa température","On ne cherche pas la température de la balance."],
 ["Son volume","Le volume de la balance n'a pas d'importance pour la mesure."]);
Q("6e","B1","Qu'est-ce que le volume d'un objet ?",
 ["La place qu'il occupe dans l'espace","Le volume mesure la place occupée par un objet, un liquide ou un gaz."],
 ["Sa masse","La masse et le volume sont deux grandeurs différentes : un ballon gonflé a un grand volume mais une petite masse."],
 ["Sa température","La température est une autre grandeur."],
 ["Son poids","Le poids est une force, pas un volume."]);
Q("6e","B1","Combien vaut 1 L en cm³ ?",
 ["1 000 cm³","1 L = 1 dm³ = 1 000 cm³, et 1 cm³ = 1 mL."],
 ["100 cm³","100 cm³ = 100 mL = 0,1 L."],
 ["10 cm³","10 cm³ = 10 mL = 0,01 L."],
 ["1 cm³","1 cm³ = 1 mL seulement."]);
Q("6e","B1","Quelle égalité est correcte ?",
 ["1 cm³ = 1 mL","Un centimètre cube et un millilitre représentent le même volume."],
 ["1 m³ = 1 L","1 m³ = 1 000 L : un mètre cube est bien plus grand qu'un litre."],
 ["1 dm³ = 1 mL","1 dm³ = 1 L = 1 000 mL."],
 ["1 L = 100 mL","1 L = 1 000 mL."]);
Q("6e","B1","Comment lit-on correctement un volume dans une éprouvette graduée ?",
 ["L'œil à l'horizontale de la surface libre, en lisant le bas du ménisque","Regarder de haut ou de bas fausse la lecture : l'œil doit être au niveau du liquide."],
 ["En regardant l'éprouvette d'en haut","Vue d'en haut, on lit une valeur fausse (erreur de parallaxe)."],
 ["En lisant le haut du ménisque","On lit le bas du ménisque, la partie courbée du liquide."],
 ["En tenant l'éprouvette penchée","L'éprouvette doit être posée sur un support stable et horizontal."]);
Q("6e","B1","Le niveau de l'eau passe de 70 mL à 90 mL quand on plonge un caillou. Quel est son volume ?",
 ["20 mL, soit 20 cm³","V(solide) = V₂ − V₁ = 90 − 70 = 20 mL = 20 cm³."],
 ["90 mL","90 mL est le volume de l'eau ET du caillou ensemble."],
 ["160 mL","On ne fait pas la somme : on calcule la différence V₂ − V₁."],
 ["70 mL","70 mL est le volume d'eau avant d'introduire le caillou."]);
Q("6e","B1","La méthode de l'éprouvette (V₂ − V₁) ne convient pas pour…",
 ["Un objet qui flotte, se dissout ou est trop gros","Un bouchon qui flotte ou un morceau de sucre qui se dissout ne permettent pas une mesure correcte."],
 ["Un petit caillou","Un petit caillou qui coule convient très bien à cette méthode."],
 ["Une bille en métal","Une bille qui coule et ne se dissout pas convient bien."],
 ["Une clé","Une petite clé qui tient dans l'éprouvette convient."]);
Q("6e","B1","Pour un même matériau, comment varient la masse et le volume ?",
 ["Ils sont proportionnels","Si le volume double, la masse double : le coefficient de proportionnalité est la masse volumique."],
 ["Ils n'ont aucun lien","Pour une même matière, ils sont liés : la masse augmente avec le volume, dans les mêmes proportions."],
 ["Quand le volume augmente, la masse diminue","Plus il y a de matière, plus la masse est grande."],
 ["La masse reste toujours la même","Un gros morceau de cuivre est plus lourd qu'un petit."]);
Q("6e","B1","La masse volumique du fer est 7,8 g/cm³. Que signifie ce nombre ?",
 ["1 cm³ de fer a une masse de 7,8 g","La masse volumique est la masse de 1 cm³ de matière."],
 ["1 g de fer occupe 7,8 cm³","C'est l'inverse : 7,8 g de fer occupent 1 cm³."],
 ["Le fer fond à 7,8 °C","La masse volumique n'est pas une température."],
 ["Un objet en fer pèse toujours 7,8 g","Cela dépend de son volume : 10 cm³ de fer ont une masse de 78 g."]);
Q("6e","B1","Le cuivre a une masse volumique de 8,9 g/cm³. Quelle est la masse de 10 cm³ de cuivre ?",
 ["89 g","masse = masse volumique × volume = 8,9 × 10 = 89 g."],
 ["8,9 g","8,9 g est la masse d'un seul cm³ de cuivre."],
 ["18,9 g","On ne fait pas une addition : on multiplie la masse volumique par le volume."],
 ["0,89 g","On a divisé au lieu de multiplier : 8,9 × 10 = 89 g."]);
Q("6e","B1","À volume égal, lequel de ces métaux est le plus lourd : or (19,3 g/cm³), fer (7,8), aluminium (2,7) ?",
 ["L'or","Il a la plus grande masse volumique : à volume égal, c'est le plus lourd."],
 ["Le fer","Le fer (7,8 g/cm³) est moins dense que l'or (19,3 g/cm³)."],
 ["L'aluminium","L'aluminium est le moins dense des trois : c'est le plus léger à volume égal."],
 ["Ils ont tous la même masse","À volume égal, la masse dépend de la masse volumique du matériau."]);

/* ---------- C1 · Les mélanges ---------- */
Q("6e","C1","Qu'est-ce qu'un mélange ?",
 ["Au moins deux substances différentes réunies","Un mélange contient au moins deux substances. Un corps pur n'en contient qu'une seule."],
 ["Une seule substance","Une seule substance, c'est un corps pur : c'est le contraire d'un mélange."],
 ["Forcément un liquide","Un mélange peut aussi être solide (l'acier) ou gazeux (l'air)."],
 ["Forcément une substance colorée","L'eau salée est incolore et c'est pourtant un mélange d'eau et de sel."]);
Q("6e","C1","Qu'est-ce qu'un mélange aqueux ?",
 ["Un mélange qui contient de l'eau","L'eau salée, le café et le jus d'orange contiennent de l'eau : ce sont des mélanges aqueux."],
 ["Un mélange transparent","L'eau boueuse n'est pas transparente, mais elle contient de l'eau : c'est un mélange aqueux."],
 ["Un mélange sans eau","C'est l'inverse : « aqueux » veut dire « qui contient de l'eau »."],
 ["De l'eau pure","L'eau pure est un corps pur : elle ne contient qu'une seule substance."]);
Q("6e","C1","Quand dit-on qu'un mélange est homogène ?",
 ["Quand on ne peut pas distinguer ses constituants à l'œil nu","C'est le cas de la menthe à l'eau, du café ou de l'eau salée."],
 ["Quand on distingue au moins un de ses constituants à l'œil nu","C'est la définition d'un mélange hétérogène."],
 ["Quand il est incolore","La couleur ne compte pas : la menthe à l'eau est verte et homogène."],
 ["Quand il contient une seule substance","Une seule substance, c'est un corps pur, pas un mélange."]);
Q("6e","C1","Lequel de ces mélanges est hétérogène ?",
 ["Le jus d'orange avec pulpe","On distingue les morceaux de pulpe à l'œil nu : le mélange est hétérogène."],
 ["L'eau salée","Le sel est dissous, on ne le voit pas : l'eau salée est homogène."],
 ["La menthe à l'eau","On ne distingue pas le sirop de l'eau : la menthe à l'eau est homogène."],
 ["Le café","On ne distingue pas ses constituants à l'œil nu : le café est homogène."]);
Q("6e","C1","Pourquoi un soda qui pétille est-il un mélange hétérogène ?",
 ["Parce qu'on voit les bulles de gaz","On distingue au moins un des constituants à l'œil nu : le gaz, sous forme de bulles."],
 ["Parce qu'il est sucré","Le sucre est dissous : on ne le voit pas. Ce sont les bulles que l'on distingue."],
 ["Parce qu'il est coloré","La couleur est la même partout. Ce sont les bulles que l'on distingue."],
 ["Parce qu'il contient de l'eau","Un mélange qui contient de l'eau est aqueux ; il peut être homogène ou hétérogène."]);
Q("6e","C1","L'eau et l'huile sont non miscibles. Qu'est-ce que cela signifie ?",
 ["Elles forment un mélange hétérogène","Elles ne se mélangent pas : on distingue l'huile au-dessus de l'eau."],
 ["Elles forment un mélange homogène","Ce sont les liquides miscibles, comme l'eau et l'alcool, qui forment un mélange homogène."],
 ["Elles forment un corps pur","Il y a deux substances : c'est un mélange, pas un corps pur."],
 ["Elles disparaissent quand on les mélange","Rien ne disparaît : l'eau et l'huile restent toutes les deux visibles."]);
Q("6e","C1","En quoi consiste la décantation ?",
 ["À laisser reposer un mélange hétérogène","Les constituants les plus denses tombent au fond, les moins denses montent à la surface."],
 ["À faire passer un mélange dans un filtre","Cela, c'est la filtration."],
 ["À chauffer un mélange pour le vaporiser","On chauffe le mélange lors d'une distillation."],
 ["À agiter un mélange","C'est l'inverse : pour décanter, on ne touche plus au mélange."]);
Q("6e","C1","Dans une ampoule à décanter, on a mis de l'eau et de l'huile. Quel liquide sort en premier par le robinet du bas ?",
 ["L'eau, car elle est plus dense","Le liquide le plus dense se trouve en bas, près du robinet : il sort en premier."],
 ["L'huile, car elle est plus dense","L'huile est moins dense que l'eau : elle se place au-dessus."],
 ["Les deux en même temps","Après repos, les deux liquides sont séparés : celui du bas sort en premier."],
 ["Aucun, il faut les filtrer","Un filtre laisse passer les deux liquides. L'ampoule à décanter suffit pour les séparer."]);
Q("6e","C1","Pendant une filtration, qu'est-ce qui reste dans le filtre ?",
 ["Les particules solides plus grosses que les trous","Le liquide passe par les trous du filtre, les grosses particules sont retenues."],
 ["Le liquide","Le liquide traverse le filtre : c'est le filtrat que l'on recueille en dessous."],
 ["Le sel dissous","Un solide dissous traverse le filtre avec l'eau."],
 ["Tout le mélange","Le liquide traverse le filtre ; seules les grosses particules restent."]);
Q("6e","C1","Comment appelle-t-on le liquide recueilli après une filtration ?",
 ["Le filtrat","Avec un filtre assez fin, le filtrat est homogène."],
 ["Le distillat","Le distillat est le liquide recueilli après une distillation."],
 ["Le réfrigérant","Le réfrigérant est la partie du montage de distillation où la vapeur se liquéfie."],
 ["Le constituant","Un constituant est une des substances du mélange."]);
Q("6e","C1","On remplace un filtre par un autre dont les trous sont plus petits. La filtration est alors…",
 ["Plus efficace, mais plus lente","Les petits trous retiennent plus de particules, mais le liquide passe plus lentement."],
 ["Plus efficace et plus rapide","Plus les trous sont petits, plus le liquide met de temps à passer."],
 ["Moins efficace, mais plus rapide","C'est ce qui se passe avec des trous plus gros."],
 ["Identique","La taille des trous change à la fois l'efficacité et la durée."]);
Q("6e","C1","Quelle méthode permet de séparer l'eau et le sel de l'eau salée ?",
 ["La distillation","L'eau salée est homogène : on vaporise l'eau, puis on la liquéfie. Le sel reste dans le ballon."],
 ["La filtration","Le sel est dissous : il traverse le filtre avec l'eau."],
 ["La décantation","Le sel dissous ne retombe pas au fond, même si on attend longtemps."],
 ["Aucune, c'est impossible","La distillation permet de séparer les constituants d'un mélange homogène."]);
Q("6e","C1","Lors d'une distillation, que se passe-t-il dans le réfrigérant ?",
 ["La vapeur se liquéfie","Refroidie, la vapeur redevient liquide et coule dans l'erlenmeyer : c'est le distillat."],
 ["Le liquide se vaporise","La vaporisation a lieu dans le ballon, que l'on chauffe."],
 ["Le liquide gèle","La vapeur est refroidie, mais elle devient seulement liquide."],
 ["Le sel se dissout","Le sel ne passe pas dans le réfrigérant : il reste dans le ballon."]);
Q("6e","C1","L'alcool bout à 78 °C et l'eau à 100 °C. Si on distille un mélange d'eau et d'alcool, lequel se vaporise en premier ?",
 ["L'alcool, car il est plus volatil","La substance qui a la température d'ébullition la plus basse est la plus volatile."],
 ["L'eau, car elle bout à 100 °C","100 °C est plus haut que 78 °C : l'eau est moins volatile que l'alcool."],
 ["L'eau, car elle est plus dense","Ce n'est pas la masse volumique qui compte ici, mais la température d'ébullition."],
 ["Aucun des deux","En chauffant assez, le mélange bout et l'alcool se vaporise en premier."]);

/* ===================================================================== 4e */
/* ---------- E1 · Rappels d'électricité ---------- */
Q("4e","E1","Qu'est-ce qu'un dipôle ?",
 ["Un composant électrique qui a deux bornes","Une lampe, une pile, un moteur ou un interrupteur ont deux bornes : ce sont des dipôles."],
 ["Un circuit qui a deux boucles","Un circuit à deux boucles est un circuit en dérivation, pas un dipôle."],
 ["Un générateur uniquement","Le générateur est un dipôle, mais les récepteurs (lampe, moteur…) aussi."],
 ["Un composant qui a trois bornes","« Di » signifie deux : un dipôle a deux bornes."]);
Q("4e","E1","Parmi ces dipôles, lequel est un récepteur ?",
 ["Un moteur","Le moteur utilise l'énergie électrique pour produire un mouvement : c'est un récepteur."],
 ["Une pile","La pile fournit l'énergie électrique : c'est un générateur."],
 ["Une batterie","La batterie fournit l'énergie électrique : c'est un générateur."],
 ["Une dynamo","La dynamo produit de l'électricité : c'est un générateur."]);
Q("4e","E1","Quel est le rôle d'un générateur dans un circuit ?",
 ["Fournir l'énergie électrique au circuit","Pile, batterie ou dynamo fournissent l'énergie aux récepteurs."],
 ["Utiliser l'énergie électrique","C'est le rôle des récepteurs (lampe, moteur…)."],
 ["Ouvrir et fermer le circuit","C'est le rôle de l'interrupteur."],
 ["Mesurer l'intensité","C'est le rôle de l'ampèremètre."]);
Q("4e","E1","Qu'est-ce qu'un court-circuit ?",
 ["Les bornes d'un générateur reliées directement par des fils, sans récepteur","Le courant devient très important : les fils chauffent, c'est dangereux."],
 ["Un circuit sans interrupteur","Un circuit peut fonctionner sans interrupteur : ce n'est pas un court-circuit."],
 ["Un circuit trop long","La longueur du circuit ne crée pas de court-circuit."],
 ["Un circuit en dérivation","Un circuit en dérivation fonctionne normalement s'il y a des récepteurs dans chaque branche."]);
Q("4e","E1","Pourquoi un court-circuit est-il dangereux ?",
 ["Le courant devient très intense : les fils s'échauffent et peuvent provoquer un incendie","Sans récepteur, rien ne limite le courant."],
 ["Parce que le courant s'arrête","Au contraire, le courant devient très intense."],
 ["Parce que les lampes brillent trop fort","Dans un court-circuit, les lampes court-circuitées ne brillent pas : le courant passe par le fil."],
 ["Parce que le générateur se recharge","Un court-circuit vide et abîme le générateur, il ne le recharge pas."]);
Q("4e","E1","Comment reconnaît-on un circuit en série ?",
 ["Il n'a qu'une seule boucle : un seul chemin pour le courant","Tous les dipôles sont les uns à la suite des autres."],
 ["Il a plusieurs boucles","Plusieurs boucles caractérisent un circuit en dérivation."],
 ["Il n'a pas de générateur","Tout circuit qui fonctionne a un générateur."],
 ["Il ne contient qu'une seule lampe","Un circuit en série peut contenir plusieurs lampes, les unes après les autres."]);
Q("4e","E1","Dans un circuit en série avec deux lampes, une lampe grille. Que fait l'autre ?",
 ["Elle s'éteint aussi","Il n'y a qu'un seul chemin : le circuit est ouvert, le courant ne circule plus."],
 ["Elle continue de briller normalement","Ce serait le cas en dérivation, pas en série."],
 ["Elle brille plus fort","Le courant ne circule plus du tout : elle ne peut pas briller."],
 ["Elle clignote","Le circuit est ouvert : la lampe s'éteint."]);
Q("4e","E1","Dans un circuit en dérivation, une lampe grille. Les autres lampes…",
 ["Continuent de fonctionner","Il y a plusieurs chemins : le courant passe encore dans les autres branches."],
 ["S'éteignent toutes","C'est ce qui arrive dans un circuit en série, avec un seul chemin."],
 ["Grillent à leur tour","Une lampe grillée n'entraîne pas les autres en dérivation."],
 ["S'éteignent puis se rallument","Elles restent allumées sans interruption."]);
Q("4e","E1","Pourquoi l'installation électrique d'une maison est-elle en dérivation ?",
 ["Pour que chaque appareil fonctionne indépendamment des autres","Éteindre ou débrancher un appareil n'empêche pas les autres de fonctionner."],
 ["Pour que tout s'éteigne en même temps","Ce serait le cas en série, ce qui serait très peu pratique."],
 ["Pour économiser des fils","Ce n'est pas la raison : c'est l'indépendance des appareils qui compte."],
 ["Parce que la série est interdite","On choisit la dérivation pour l'indépendance des appareils."]);
Q("4e","E1","Quelles sont les trois conditions pour qu'un circuit fonctionne ?",
 ["Être fermé, relié à un générateur et comporter au moins un récepteur","Si l'une de ces conditions manque, le récepteur ne fonctionne pas."],
 ["Être ouvert, avec une pile et un fil","Un circuit ouvert ne laisse pas circuler le courant."],
 ["Être en série, avec une lampe et un moteur","Un circuit en dérivation fonctionne aussi."],
 ["Être fermé, sans générateur, avec deux lampes","Sans générateur, il n'y a pas d'énergie pour faire fonctionner les lampes."]);
Q("4e","E1","Sur un schéma électrique, comment dessine-t-on les fils ?",
 ["Avec des traits horizontaux et verticaux, en évitant de placer un symbole dans un coin","Le schéma doit être lisible et utiliser les symboles normalisés."],
 ["En traits courbes, comme les vrais fils","Le schéma n'est pas un dessin réaliste : on utilise des traits droits."],
 ["En pointillés","Les fils sont représentés par des traits pleins."],
 ["On ne les dessine pas","Les fils doivent apparaître : ils relient les dipôles."]);
Q("4e","E1","Un interrupteur ouvert dans un circuit en série…",
 ["Empêche le courant de circuler dans tout le circuit","Le circuit est ouvert : aucun récepteur ne fonctionne."],
 ["Laisse passer le courant","C'est l'interrupteur fermé qui laisse passer le courant."],
 ["Fait briller les lampes plus fort","Un circuit ouvert ne laisse pas circuler le courant."],
 ["Provoque un court-circuit","Un interrupteur ouvert ne relie pas les bornes du générateur."]);

/* ---------- E2 · L'intensité du courant ---------- */
Q("4e","E2","Quelle est l'unité de l'intensité du courant électrique ?",
 ["L'ampère (A)","On utilise aussi le milliampère : 1 A = 1 000 mA."],
 ["Le volt (V)","Le volt est l'unité de la tension électrique."],
 ["L'ohm (Ω)","L'ohm est l'unité de la résistance."],
 ["Le watt (W)","Le watt est l'unité de la puissance."]);
Q("4e","E2","Avec quel appareil mesure-t-on l'intensité du courant ?",
 ["Un ampèremètre","Son symbole est un cercle contenant la lettre A."],
 ["Un voltmètre","Le voltmètre mesure la tension."],
 ["Un ohmmètre","L'ohmmètre mesure la résistance."],
 ["Un thermomètre","Le thermomètre mesure la température."]);
Q("4e","E2","Comment branche-t-on un ampèremètre ?",
 ["En série, à l'endroit où l'on veut mesurer l'intensité","Le courant doit traverser l'ampèremètre."],
 ["En dérivation aux bornes d'une lampe","C'est ainsi qu'on branche un voltmètre, pas un ampèremètre."],
 ["Aux bornes du générateur seulement","On le place dans le circuit, à l'endroit choisi, en série."],
 ["Il n'a pas besoin d'être branché","L'ampèremètre doit faire partie du circuit pour mesurer."]);
Q("4e","E2","Combien de milliampères font 0,25 A ?",
 ["250 mA","1 A = 1 000 mA, donc 0,25 A = 0,25 × 1 000 = 250 mA."],
 ["25 mA","25 mA = 0,025 A."],
 ["2,5 mA","2,5 mA = 0,0025 A."],
 ["2 500 mA","2 500 mA = 2,5 A."]);
Q("4e","E2","Dans un circuit en série, l'ampèremètre indique 125 mA avant la lampe. Qu'indique-t-il après la lampe ?",
 ["125 mA","Loi d'unicité : dans un circuit en série, l'intensité est la même en tout point."],
 ["Moins de 125 mA, car la lampe consomme du courant","La lampe utilise de l'énergie, mais l'intensité du courant est la même partout en série."],
 ["Plus de 125 mA","L'intensité ne change pas d'un point à l'autre d'un circuit en série."],
 ["0 mA","Le courant traverse la lampe : il circule aussi après elle."]);
Q("4e","E2","Que dit la loi d'additivité des intensités dans un circuit en dérivation ?",
 ["L'intensité dans la branche principale est égale à la somme des intensités des branches dérivées","Par exemple I = I₁ + I₂."],
 ["L'intensité est la même partout","C'est la loi d'unicité, valable en série."],
 ["L'intensité est nulle dans les branches","Le courant circule dans chaque branche fermée."],
 ["L'intensité de la branche principale est la plus petite","C'est l'inverse : elle est égale à la somme des autres."]);
Q("4e","E2","Dérivation : la branche principale est parcourue par 180 mA et la branche du moteur par 120 mA. Quelle est l'intensité dans l'autre branche ?",
 ["60 mA","Loi d'additivité : 180 = 120 + I, donc I = 180 − 120 = 60 mA."],
 ["300 mA","On ne doit pas additionner ici : la branche principale contient déjà la somme des deux branches."],
 ["180 mA","180 mA est l'intensité de la branche principale."],
 ["120 mA","120 mA est l'intensité de la branche du moteur."]);
Q("4e","E2","Quelle est l'intensité du courant dans un circuit ouvert ?",
 ["0 A","Le circuit est ouvert : le courant ne circule pas."],
 ["Celle du générateur","Sans circuit fermé, aucun courant ne circule."],
 ["Elle est maximale","Un circuit ouvert empêche le courant de circuler."],
 ["Elle dépend de la couleur des fils","Les fils n'ont aucune influence : il n'y a pas de courant."]);
Q("4e","E2","Pour mesurer une intensité d'environ 125 mA, quel calibre choisir (bornes mA et COM) parmi 2 mA, 20 mA, 200 mA ?",
 ["200 mA","Il faut le plus petit calibre supérieur à la valeur mesurée : 125 mA < 200 mA."],
 ["20 mA","20 mA est inférieur à 125 mA : la mesure dépasserait le calibre."],
 ["2 mA","2 mA est bien trop petit pour 125 mA."],
 ["N'importe lequel","Un calibre trop petit ne permet pas la mesure et peut abîmer l'appareil."]);
Q("4e","E2","On ne connaît pas l'ordre de grandeur de l'intensité. Quel calibre choisit-on pour commencer ?",
 ["Le plus grand calibre, puis on diminue si possible","Cela protège l'ampèremètre et permet de trouver ensuite le calibre adapté."],
 ["Le plus petit calibre","Un calibre trop petit risque d'être dépassé et d'endommager l'appareil."],
 ["Un calibre au hasard","On commence toujours par le plus grand calibre."],
 ["On ne choisit pas de calibre","Le choix du calibre est indispensable pour une mesure correcte."]);
Q("4e","E2","L'ampèremètre affiche −0,10 A. Que signifie le signe « − » ?",
 ["Le courant entre par la borne COM : on inverse les branchements pour lire une valeur positive","Le signe indique le sens du courant par rapport aux bornes ; la valeur, elle, est 0,10 A."],
 ["Le courant ne circule pas","S'il ne circulait pas, l'appareil afficherait 0."],
 ["L'ampèremètre est cassé","Ce signe est normal quand les bornes sont inversées."],
 ["Il faut changer de calibre","Le calibre n'est pas en cause : c'est le sens de branchement."]);
Q("4e","E2","Dans un circuit en série, la place de l'ampèremètre a-t-elle une importance ?",
 ["Non, il mesure la même intensité partout","Loi d'unicité : l'intensité est la même en tout point d'un circuit en série."],
 ["Oui, il faut le mettre juste après le générateur","En série, on obtient la même valeur où qu'on le place."],
 ["Oui, l'intensité est plus forte près des lampes","L'intensité ne dépend pas de la position dans un circuit en série."],
 ["Oui, il faut le mettre entre deux lampes","N'importe quelle position donne la même valeur en série."]);

/* ---------- E3 · La tension électrique ---------- */
Q("4e","E3","Quelle est l'unité de la tension électrique ?",
 ["Le volt (V)","On utilise aussi le millivolt : 1 V = 1 000 mV."],
 ["L'ampère (A)","L'ampère est l'unité de l'intensité du courant."],
 ["L'ohm (Ω)","L'ohm est l'unité de la résistance."],
 ["Le joule (J)","Le joule est l'unité de l'énergie."]);
Q("4e","E3","Comment branche-t-on un voltmètre ?",
 ["En dérivation, aux bornes du dipôle étudié","Contrairement à l'ampèremètre, le voltmètre se branche en dérivation."],
 ["En série, dans le circuit","C'est ainsi qu'on branche un ampèremètre."],
 ["Dans la branche principale","Le voltmètre se branche aux bornes d'un dipôle, en dérivation."],
 ["Entre deux fils sans dipôle","Il faut mesurer aux bornes d'un dipôle."]);
Q("4e","E3","Quelles bornes du multimètre utilise-t-on pour mesurer une tension ?",
 ["« V » (ou VΩ) et « COM »","La borne V se place du côté de la borne + du générateur."],
 ["« 10A » et « COM »","Ces bornes servent à mesurer une intensité en ampères."],
 ["« mA » et « COM »","Ces bornes servent à mesurer une intensité en milliampères."],
 ["« 10A » et « mA »","Ces deux bornes servent à l'intensité, et on n'utilise jamais les deux ensemble."]);
Q("4e","E3","Combien de volts font 1 500 mV ?",
 ["1,5 V","1 V = 1 000 mV, donc 1 500 mV = 1 500 ÷ 1 000 = 1,5 V."],
 ["15 V","15 V = 15 000 mV."],
 ["150 V","150 V = 150 000 mV."],
 ["0,15 V","0,15 V = 150 mV."]);
Q("4e","E3","Circuit en série : générateur 6 V, deux lampes. U₁ = 4 V. Que vaut U₂ ?",
 ["2 V","Loi d'additivité des tensions en série : U(géné) = U₁ + U₂, donc U₂ = 6 − 4 = 2 V."],
 ["4 V","Les tensions ne sont égales que si les lampes sont identiques."],
 ["6 V","6 V est la tension du générateur, partagée entre les deux lampes."],
 ["10 V","On ne fait pas la somme 6 + 4 : la tension du générateur est égale à la somme des tensions des lampes."]);
Q("4e","E3","Quelle est la tension aux bornes d'un fil de connexion ?",
 ["0 V","La tension aux bornes d'un fil est nulle."],
 ["La tension du générateur","Un fil ne prend pas de tension : elle est nulle."],
 ["La moitié de la tension du générateur","Un fil a une tension nulle, quelle que soit sa position."],
 ["1,5 V","Un fil n'a pas de tension à ses bornes."]);
Q("4e","E3","Quelle est la tension aux bornes d'un interrupteur fermé ?",
 ["0 V","Un interrupteur fermé se comporte comme un fil."],
 ["La tension du générateur","C'est le cas de l'interrupteur OUVERT dans un circuit en série."],
 ["La moitié de la tension du générateur","Un interrupteur fermé est comme un fil : la tension est nulle."],
 ["Elle est négative","La tension est nulle, pas négative."]);
Q("4e","E3","Dans un circuit en série ouvert, quelle tension trouve-t-on aux bornes de l'interrupteur ouvert ?",
 ["La tension du générateur","Les récepteurs ont une tension nulle : toute la tension se retrouve aux bornes de l'interrupteur ouvert."],
 ["0 V","0 V se mesure aux bornes des récepteurs quand le circuit est ouvert, pas aux bornes de l'interrupteur."],
 ["La moitié de la tension du générateur","Il n'y a pas de partage : toute la tension est aux bornes de l'interrupteur."],
 ["Celle des lampes","Les lampes ont une tension nulle quand le circuit est ouvert."]);
Q("4e","E3","Dans un circuit en dérivation, comment sont les tensions aux bornes des différentes branches ?",
 ["Elles sont égales","Loi d'unicité des tensions : en dérivation, chaque branche a la même tension à ses bornes."],
 ["Elles s'additionnent","L'additivité des tensions concerne les dipôles en série dans une même boucle."],
 ["La plus longue branche a la plus grande tension","La longueur de la branche ne change pas la tension : elle est la même partout en dérivation."],
 ["Elles sont toutes nulles","Les branches fermées qui contiennent un récepteur ont une tension non nulle, la même pour toutes."]);
Q("4e","E3","Une lampe « 6 V ; 100 mA » est branchée sur une pile de 4,5 V. Elle brille…",
 ["Moins fort que la normale","La tension est inférieure à sa tension nominale de 6 V : elle est sous-alimentée."],
 ["Plus fort que la normale","Il faudrait une tension supérieure à 6 V pour qu'elle brille plus fort (et risque de griller)."],
 ["Normalement","Elle brille normalement sous sa tension nominale, 6 V."],
 ["Elle grille","Elle grillerait plutôt avec une tension très supérieure à 6 V."]);
Q("4e","E3","Deux lampes identiques « 6 V » sont branchées en série sur un générateur de 6 V. Elles brillent…",
 ["Peu : chacune n'a que 3 V","Les 6 V se partagent entre deux lampes identiques : 3 V chacune, moins que leur tension nominale."],
 ["Normalement, avec 6 V chacune","En série, la tension du générateur se partage entre les lampes."],
 ["Très fort","Elles reçoivent moins que leur tension nominale : elles brillent peu."],
 ["Pas du tout","Elles brillent, mais faiblement, avec 3 V chacune."]);
Q("4e","E3","Que signifie « adapter » un générateur à un récepteur ?",
 ["Choisir un générateur qui donne au récepteur sa tension nominale","Le récepteur fonctionne alors normalement, sans être sous-alimenté ni surchargé."],
 ["Prendre le générateur le plus puissant possible","Une tension trop forte peut détruire le récepteur."],
 ["Prendre le générateur le moins cher","Le prix ne garantit pas la bonne tension."],
 ["Mettre toujours deux générateurs","Ce n'est pas nécessaire : il faut la bonne tension."]);

/* ---------- E4 · La résistance ---------- */
Q("4e","E4","Quand on ajoute un résistor en série dans un circuit, l'intensité du courant…",
 ["Diminue","Le résistor s'oppose au passage du courant : l'intensité diminue."],
 ["Augmente","C'est l'inverse : un résistor réduit l'intensité."],
 ["Reste identique","Un résistor modifie l'intensité du circuit : elle diminue."],
 ["Devient nulle","Le courant continue de circuler, mais avec une intensité plus faible."]);
Q("4e","E4","Plus la résistance d'un résistor est grande, plus l'intensité du courant…",
 ["Diminue","Une grande résistance s'oppose davantage au passage du courant."],
 ["Augmente","C'est l'inverse : la résistance s'oppose au courant."],
 ["Reste la même","L'intensité dépend de la résistance du circuit."],
 ["Change de sens","Le sens du courant ne dépend pas de la résistance."]);
Q("4e","E4","Quelle est la différence entre « résistor » et « résistance » ?",
 ["Le résistor est l'objet ; la résistance est la grandeur, en ohms","On mesure la résistance R d'un résistor."],
 ["Ce sont deux unités différentes","Le résistor n'est pas une unité : c'est un composant."],
 ["Il n'y a aucune différence","En physique, on distingue l'objet (résistor) et la grandeur (résistance)."],
 ["La résistance est un générateur","La résistance n'est pas un dipôle : c'est une grandeur."]);
Q("4e","E4","Quelle est l'unité de la résistance électrique ?",
 ["L'ohm (Ω)","On utilise aussi le kilo-ohm : 1 kΩ = 1 000 Ω."],
 ["Le volt (V)","Le volt est l'unité de la tension."],
 ["L'ampère (A)","L'ampère est l'unité de l'intensité."],
 ["Le watt (W)","Le watt est l'unité de la puissance."]);
Q("4e","E4","Combien d'ohms font 12 kΩ ?",
 ["12 000 Ω","1 kΩ = 1 000 Ω, donc 12 kΩ = 12 000 Ω."],
 ["1 200 Ω","1 200 Ω = 1,2 kΩ."],
 ["120 Ω","120 Ω = 0,12 kΩ."],
 ["0,012 Ω","On a divisé au lieu de multiplier par 1 000."]);
Q("4e","E4","Code des couleurs : marron (1) – rouge (2) – orange (×1 000) – or (± 5 %). Quelle est la valeur ?",
 ["12 kΩ ± 5 %","Les deux premiers anneaux donnent 12, le troisième multiplie par 1 000 : 12 000 Ω = 12 kΩ, à 5 % près."],
 ["123 Ω","Le troisième anneau est un multiplicateur, pas un chiffre."],
 ["1,2 kΩ","Le multiplicateur orange vaut × 1 000 : 12 × 1 000 = 12 000 Ω."],
 ["120 Ω","12 × 1 000 donne 12 000 Ω, pas 120 Ω."]);
Q("4e","E4","Que donne un ohmmètre ?",
 ["La valeur réelle de la résistance","Le code des couleurs donne la valeur annoncée par le fabricant, à la tolérance près."],
 ["La valeur théorique du fabricant","C'est le code des couleurs qui donne cette valeur."],
 ["La tension du résistor","La tension se mesure avec un voltmètre."],
 ["L'intensité dans le résistor","L'intensité se mesure avec un ampèremètre."]);
Q("4e","E4","Comment mesure-t-on une résistance avec un ohmmètre ?",
 ["Le résistor est retiré du circuit et l'ohmmètre est branché à ses bornes","On mesure la résistance d'un résistor isolé, hors du circuit alimenté."],
 ["Le résistor reste dans le circuit allumé","On mesure la résistance hors du circuit, sans générateur."],
 ["L'ohmmètre est branché en série avec le générateur","L'ohmmètre se branche aux bornes du résistor isolé."],
 ["On le branche sur une prise de courant","Jamais : l'ohmmètre se branche aux bornes du résistor isolé."]);
Q("4e","E4","Quelle relation, appelée loi d'Ohm, relie U, R et I pour un résistor ?",
 ["U = R × I","U en volts, R en ohms, I en ampères."],
 ["U = R + I","On multiplie R par I, on ne les additionne pas."],
 ["R = U × I","R = U ÷ I ; le produit U × I donne une puissance."],
 ["I = U × R","I = U ÷ R."]);
Q("4e","E4","R = 100 Ω et I = 50 mA. Que vaut la tension U aux bornes du résistor ?",
 ["5 V","On convertit d'abord : 50 mA = 0,050 A. U = R × I = 100 × 0,050 = 5 V."],
 ["5 000 V","On a oublié de convertir les milliampères en ampères."],
 ["2 V","Il faut multiplier R par I, pas diviser."],
 ["150 V","On ne doit pas additionner R et I."]);
Q("4e","E4","U = 3,45 V et R = 33 Ω. Quelle est l'intensité du courant ?",
 ["Environ 0,105 A, soit 105 mA","I = U ÷ R = 3,45 ÷ 33 ≈ 0,1045 A, arrondi à 0,105 A = 105 mA."],
 ["Environ 114 A","On a multiplié au lieu de diviser : I = U ÷ R."],
 ["Environ 9,6 A","On a divisé R par U : il faut diviser U par R."],
 ["36,45 A","On ne doit pas additionner U et R."]);
Q("4e","E4","Quelle est la forme de la caractéristique U = f(I) d'un résistor ?",
 ["Une droite qui passe par l'origine","U et I sont proportionnelles : c'est un conducteur ohmique."],
 ["Une droite horizontale","Une droite horizontale voudrait dire que U ne change pas quand I change."],
 ["Une courbe qui monte de plus en plus vite","Pour un résistor, la tension augmente proportionnellement à l'intensité."],
 ["Un cercle","La caractéristique d'un résistor est une droite."]);
Q("4e","E4","Une lampe « 3,5 V ; 150 mA » doit fonctionner sur un générateur de 12 V. Quelle tension doit avoir le résistor de protection ?",
 ["8,5 V","U(résistor) = U(géné) − U(lampe) = 12 − 3,5 = 8,5 V."],
 ["12 V","Le générateur fournit 12 V au total, partagés entre la lampe et le résistor."],
 ["3,5 V","3,5 V est la tension nominale de la lampe, pas celle du résistor."],
 ["15,5 V","On ne fait pas la somme : on soustrait la tension de la lampe."]);

/* ---------- C1 · Les molécules (4e) ---------- */
Q("4e","C1","De quoi est constituée la matière, à très petite échelle ?",
 ["De particules extrêmement petites, comme les molécules","La matière est discontinue : elle n'est pas une pâte continue."],
 ["D'une seule pâte continue","La matière est discontinue : elle est faite de particules séparées par du vide."],
 ["De gouttes d'eau","Les gouttes d'eau sont bien trop grosses, et toute la matière n'est pas de l'eau."],
 ["De cellules","Les cellules constituent les êtres vivants, pas toute la matière (une roche, un métal…)."]);
Q("4e","C1","Quelle est la taille approximative d'une molécule d'eau ?",
 ["Environ 0,4 nm","0,4 nm = 0,000 000 4 mm : on ne peut pas la voir, même au microscope optique."],
 ["Environ 0,4 mm","0,4 mm se verrait à l'œil nu : une molécule est un million de fois plus petite."],
 ["Environ 4 cm","Ce serait la taille d'un objet de tous les jours."],
 ["Environ 4 µm","4 µm est la taille de certaines cellules ; la molécule d'eau est environ 10 000 fois plus petite."]);
Q("4e","C1","Combien de micromètres (µm) y a-t-il dans 1 mm ?",
 ["1 000 µm","1 mm = 1 000 µm et 1 µm = 1 000 nm."],
 ["10 µm","Il y a 1 000 µm dans 1 mm."],
 ["100 µm","100 µm = 0,1 mm."],
 ["1 000 000 µm","1 000 000 µm = 1 m."]);
Q("4e","C1","Que peut-on dire des molécules d'eau pure ?",
 ["Elles sont toutes identiques","Même forme, même masse, mêmes dimensions : c'est ce qui définit un corps pur moléculaire."],
 ["Elles sont toutes différentes","Dans un corps pur, toutes les molécules sont identiques."],
 ["Elles changent de forme selon l'état","L'état change l'organisation des molécules, pas les molécules elles-mêmes."],
 ["Elles sont visibles au microscope ordinaire","Elles sont bien trop petites pour un microscope optique."]);
Q("4e","C1","Comment sont les molécules dans un solide ?",
 ["Compactes et ordonnées, très liées entre elles","Elles vibrent sur place, ce qui explique que le solide garde sa forme."],
 ["Dispersées et désordonnées","C'est l'organisation d'un gaz."],
 ["Compactes mais désordonnées","C'est l'organisation d'un liquide."],
 ["Immobiles et sans aucun lien","Dans un solide, les molécules sont très liées entre elles et vibrent sur place."]);
Q("4e","C1","Comment sont les molécules dans un liquide ?",
 ["Compactes mais désordonnées, peu liées","Elles glissent les unes sur les autres : le liquide coule et prend la forme du récipient."],
 ["Compactes et ordonnées","C'est l'organisation d'un solide."],
 ["Dispersées et désordonnées","C'est l'organisation d'un gaz."],
 ["Toujours immobiles","Dans un liquide, les molécules bougent et glissent les unes sur les autres."]);
Q("4e","C1","Comment sont les molécules dans un gaz ?",
 ["Dispersées et désordonnées, avec beaucoup de vide entre elles","C'est pourquoi un gaz occupe tout le volume disponible et peut se comprimer."],
 ["Compactes et ordonnées","C'est l'organisation d'un solide."],
 ["Compactes mais désordonnées","C'est l'organisation d'un liquide."],
 ["Collées les unes aux autres","Dans un gaz, les molécules sont très éloignées les unes des autres."]);
Q("4e","C1","Qu'est-ce qu'un corps pur, à l'échelle des molécules ?",
 ["Un corps formé d'une seule sorte de molécule","Exemples : l'eau pure, le sucre, l'éthanol, le dioxygène, le dioxyde de carbone."],
 ["Un corps propre, sans poussière","« Pur » signifie « une seule substance », pas « propre »."],
 ["Un corps formé de plusieurs sortes de molécules","C'est la définition d'un mélange."],
 ["Un corps qui ne contient pas de molécules","Un corps pur moléculaire est fait de molécules, toutes identiques."]);
Q("4e","C1","L'eau sucrée est…",
 ["Un mélange de molécules d'eau et de molécules de sucre","Elle contient deux sortes de molécules."],
 ["Un corps pur formé de molécules d'eau sucrée","La « molécule d'eau sucrée » n'existe pas : il y a des molécules d'eau ET des molécules de sucre."],
 ["Un corps pur, car elle est transparente","Être transparent ne veut pas dire être pur : l'eau sucrée contient deux sortes de molécules."],
 ["Uniquement de l'eau","Le sucre est toujours là, dispersé entre les molécules d'eau."]);
Q("4e","C1","Lequel de ces corps est un mélange ?",
 ["L'air","L'air contient du diazote, du dioxygène et d'autres gaz : c'est un mélange."],
 ["L'eau distillée","L'eau distillée ne contient que des molécules d'eau : c'est un corps pur."],
 ["Le dioxygène","Le dioxygène est formé d'une seule sorte de molécule : c'est un corps pur."],
 ["L'éthanol (alcool pur)","L'éthanol pur ne contient qu'une sorte de molécule."]);
Q("4e","C1","On dissout 10 g de sucre dans 100 g d'eau. Quelle est la masse de l'eau sucrée ?",
 ["110 g","Lors d'une dissolution, le nombre de molécules ne change pas : la masse se conserve (100 + 10 = 110 g)."],
 ["100 g, car le sucre a disparu","Le sucre n'a pas disparu : ses molécules sont dispersées entre celles de l'eau."],
 ["Moins de 100 g","Aucune molécule ne disparaît : la masse ne peut pas diminuer."],
 ["10 g","La masse de l'eau s'ajoute à celle du sucre."]);
Q("4e","C1","On fait fondre 50 g de glace. Quelle masse d'eau liquide obtient-on ?",
 ["50 g","Lors d'un changement d'état, le nombre de molécules ne change pas : la masse se conserve."],
 ["Moins de 50 g","Aucune molécule ne disparaît pendant la fusion."],
 ["Plus de 50 g","Aucune molécule n'apparaît pendant la fusion."],
 ["0 g","La glace se transforme en eau liquide : la matière est toujours là."]);
Q("4e","C1","Lors d'un changement d'état, qu'est-ce qui change à l'échelle des molécules ?",
 ["Leur organisation (rapprochement, ordre, mouvement)","Les molécules restent les mêmes et en même nombre ; seule leur disposition change."],
 ["La nature des molécules","Les molécules d'eau restent des molécules d'eau, qu'elles soient dans la glace ou la vapeur."],
 ["Le nombre de molécules","Le nombre de molécules ne change pas : c'est pour cela que la masse se conserve."],
 ["La taille des molécules","Les molécules gardent les mêmes dimensions."]);

/* ---------- C2 · L'air, un mélange de molécules ---------- */
Q("4e","C2","Qu'est-ce que l'air ?",
 ["Un mélange de plusieurs gaz","L'air contient du diazote, du dioxygène, de l'argon, du dioxyde de carbone…"],
 ["Un corps pur","Un corps pur ne contient qu'une seule sorte de molécule ; l'air en contient plusieurs."],
 ["Un seul gaz : le dioxygène","Le dioxygène ne représente qu'environ 1/5 de l'air."],
 ["Du vide","L'air est de la matière : il est formé de molécules et il a une masse."]);
Q("4e","C2","Quel est le gaz le plus abondant dans l'air ?",
 ["Le diazote","Il représente environ 78 % du volume de l'air."],
 ["Le dioxygène","Il est indispensable pour respirer, mais il ne représente qu'environ 21 % de l'air."],
 ["Le dioxyde de carbone","Il n'y en a qu'environ 0,04 % dans l'air."],
 ["L'argon","L'argon représente moins de 1 % de l'air."]);
Q("4e","C2","Quelle est la composition simplifiée de l'air, en volume ?",
 ["80 % de diazote et 20 % de dioxygène","C'est 4/5 de diazote et 1/5 de dioxygène."],
 ["20 % de diazote et 80 % de dioxygène","C'est l'inverse : le diazote est le plus abondant."],
 ["50 % de diazote et 50 % de dioxygène","Il y a 4 fois plus de diazote que de dioxygène, pas autant."],
 ["100 % de dioxygène","L'air est un mélange, surtout formé de diazote."]);
Q("4e","C2","Quel volume de dioxygène y a-t-il dans 100 L d'air (composition simplifiée) ?",
 ["20 L","Le dioxygène représente 20 % de l'air : 100 × 20/100 = 20 L."],
 ["80 L","80 L est le volume de diazote."],
 ["100 L","L'air n'est pas formé que de dioxygène."],
 ["5 L","Le dioxygène représente 1/5 de l'air : 100 ÷ 5 = 20 L."]);
Q("4e","C2","Un récipient contient 12 molécules de diazote. Combien de molécules de dioxygène faut-il ajouter pour obtenir de l'air ?",
 ["3","Il y a 4 fois plus de diazote que de dioxygène dans l'air : 12 = 4 × 3."],
 ["12","Il n'y a pas autant de dioxygène que de diazote dans l'air."],
 ["48","C'est le diazote qui est 4 fois plus abondant, pas le dioxygène."],
 ["4","4 × 4 = 16 : il faudrait 16 molécules de diazote."]);
Q("4e","C2","Comment s'appelle la couche de gaz qui entoure la Terre ?",
 ["L'atmosphère","Elle est retenue autour de la Terre par l'attraction terrestre."],
 ["La couche d'ozone","La couche d'ozone n'est qu'une petite partie de l'atmosphère."],
 ["La troposphère","La troposphère est seulement la couche la plus basse de l'atmosphère."],
 ["L'espace","L'espace commence là où il n'y a presque plus d'air."]);
Q("4e","C2","L'air a-t-il une masse ?",
 ["Oui : 1 L d'air a une masse d'environ 1,3 g","Valeur à 0 °C et à la pression atmosphérique normale."],
 ["Non, il est invisible","Invisible ne veut pas dire sans masse : l'air est formé de molécules."],
 ["Non, puisqu'on ne le sent pas","Pèse un ballon dégonflé, puis bien gonflé : sa masse augmente."],
 ["Oui : 1 L d'air a une masse d'environ 1 kg","C'est 1 L d'eau qui a une masse de 1 kg. L'air est beaucoup plus léger."]);
Q("4e","C2","Que traduit la pression d'un gaz enfermé dans un récipient ?",
 ["Les chocs de ses molécules contre les parois","Plus ces chocs sont nombreux et violents, plus la pression est grande."],
 ["La taille de ses molécules","La taille des molécules ne change pas quand la pression change."],
 ["La couleur du gaz","La couleur n'a pas de rapport avec la pression."],
 ["La masse du récipient","La pression dépend du gaz, pas de la masse du récipient."]);
Q("4e","C2","Quelle est l'unité légale de la pression ?",
 ["Le pascal (Pa)","On utilise aussi le bar : 1 bar = 100 000 Pa."],
 ["Le newton (N)","Le newton est l'unité de la force."],
 ["Le gramme (g)","Le gramme est une unité de masse."],
 ["Le litre (L)","Le litre est une unité de volume."]);
Q("4e","C2","Avec quel appareil mesure-t-on la pression atmosphérique ?",
 ["Un baromètre","Le manomètre, lui, mesure la pression d'un gaz enfermé."],
 ["Un manomètre","Le manomètre mesure la pression d'un gaz enfermé, dans un pneu par exemple."],
 ["Un thermomètre","Le thermomètre mesure la température."],
 ["Une balance","La balance mesure la masse."]);
Q("4e","C2","Combien vaut environ la pression atmosphérique au niveau de la mer ?",
 ["1 000 hPa","C'est environ 1 bar, soit 100 000 Pa."],
 ["1 Pa","1 Pa est une pression très faible : la pression atmosphérique vaut environ 100 000 Pa."],
 ["100 bar","La pression atmosphérique vaut environ 1 bar."],
 ["0 hPa","0 hPa correspondrait à un vide parfait."]);
Q("4e","C2","Comment peut-on augmenter la pression du gaz enfermé dans une seringue bouchée ?",
 ["En poussant le piston","Le volume diminue : c'est une compression, les chocs contre les parois sont plus nombreux."],
 ["En tirant le piston","Le volume augmente : c'est une détente, la pression diminue."],
 ["En refroidissant le gaz","Les molécules vont moins vite : la pression diminue."],
 ["En retournant la seringue","Ni le volume, ni la température, ni le nombre de molécules ne changent."]);

/* ===================================================================== 3e */
/* ---------- En1 · Notion d'énergie ---------- */
Q("3e","En1","Quelle est l'unité de l'énergie dans le système international ?",
 ["Le joule (J)","D'autres unités existent, comme la calorie ou le kilowattheure (kWh)."],
 ["Le watt (W)","Le watt est l'unité de la puissance, pas de l'énergie."],
 ["Le volt (V)","Le volt est l'unité de la tension électrique."],
 ["Le newton (N)","Le newton est l'unité de la force."]);
Q("3e","En1","D'où vient le nom de l'unité d'énergie ?",
 ["Du physicien James Prescott Joule (XIXe siècle)","Joule a étudié les liens entre travail mécanique et chaleur."],
 ["D'Alessandro Volta","Volta a donné son nom au volt, l'unité de la tension."],
 ["De James Watt","Watt a donné son nom au watt, l'unité de la puissance."],
 ["D'André-Marie Ampère","Ampère a donné son nom à l'ampère, l'unité de l'intensité."]);
Q("3e","En1","Quelle forme d'énergie possède un objet en mouvement ?",
 ["L'énergie mécanique (cinétique)","Le vent, l'eau qui coule ou une voiture qui roule possèdent de l'énergie liée au mouvement."],
 ["L'énergie chimique","L'énergie chimique est stockée dans les aliments, les combustibles, les piles…"],
 ["L'énergie nucléaire","L'énergie nucléaire est contenue dans les noyaux des atomes."],
 ["L'énergie rayonnante","L'énergie rayonnante est transportée par la lumière."]);
Q("3e","En1","Sous quelle forme l'énergie est-elle stockée dans les aliments et les combustibles ?",
 ["Énergie chimique","Elle est libérée lors de réactions chimiques (digestion, combustion)."],
 ["Énergie électrique","L'énergie électrique est transportée par le courant."],
 ["Énergie mécanique","L'énergie mécanique est liée au mouvement ou à la position."],
 ["Énergie rayonnante","L'énergie rayonnante est celle de la lumière."]);
Q("3e","En1","Le Soleil nous transmet de l'énergie principalement sous forme…",
 ["Rayonnante (lumière)","La lumière transporte l'énergie du Soleil jusqu'à la Terre, à travers le vide."],
 ["Électrique","Le Soleil n'envoie pas de courant électrique ; les panneaux photovoltaïques convertissent sa lumière en électricité."],
 ["Chimique","L'énergie chimique est stockée dans la matière ; le Soleil nous envoie de la lumière."],
 ["Mécanique","L'énergie mécanique est liée au mouvement ; la lumière du Soleil est de l'énergie rayonnante."]);
Q("3e","En1","Laquelle de ces sources d'énergie est renouvelable ?",
 ["Le vent","Le vent se renouvelle sans cesse, à l'échelle d'une vie humaine."],
 ["Le pétrole","Le pétrole est une énergie fossile : ses stocks sont limités."],
 ["Le charbon","Le charbon est une énergie fossile, non renouvelable."],
 ["L'uranium","L'uranium utilisé dans les centrales nucléaires existe en quantité limitée."]);
Q("3e","En1","Pourquoi le pétrole est-il une source d'énergie non renouvelable ?",
 ["Il s'est formé en des millions d'années : nous le consommons bien plus vite qu'il ne se reforme","Les énergies fossiles proviennent de matières organiques enfouies et transformées très lentement."],
 ["Parce qu'il est liquide","L'état physique ne dit rien du caractère renouvelable."],
 ["Parce qu'il se renouvelle chaque année","C'est le cas de la biomasse, pas du pétrole."],
 ["Parce qu'il vient du Soleil","Le pétrole vient de matières organiques fossilisées, pas directement du Soleil."]);
Q("3e","En1","Que dit le principe de conservation de l'énergie ?",
 ["L'énergie ne se crée pas et ne disparaît pas : elle se convertit d'une forme à une autre","L'énergie reçue par un convertisseur se retrouve en énergie utile et en énergie « perdue »."],
 ["L'énergie se fabrique dans les centrales","Une centrale convertit une forme d'énergie en énergie électrique, elle ne la crée pas."],
 ["L'énergie disparaît quand on l'utilise","Elle ne disparaît pas : elle est transférée ou convertie (souvent en chaleur)."],
 ["L'énergie reste toujours sous la même forme","Le but d'un convertisseur est justement de changer la forme de l'énergie."]);
Q("3e","En1","Une lampe reçoit de l'énergie électrique. En quoi la convertit-elle ?",
 ["En énergie rayonnante (utile) et en énergie thermique (perdue)","La lumière est l'énergie utile ; la chaleur dégagée est « perdue » pour l'usage voulu."],
 ["Uniquement en énergie rayonnante","Une partie de l'énergie est toujours convertie en chaleur."],
 ["En énergie chimique","La lampe ne stocke pas d'énergie chimique."],
 ["En énergie nucléaire","Il n'y a pas de réaction nucléaire dans une lampe."]);
Q("3e","En1","Comment calcule-t-on le rendement d'un convertisseur ?",
 ["rendement = énergie utile ÷ énergie reçue","Plus il est proche de 1 (100 %), plus le convertisseur est efficace."],
 ["rendement = énergie reçue ÷ énergie utile","C'est l'inverse : on divise l'énergie utile par l'énergie reçue."],
 ["rendement = énergie utile + énergie perdue","Cette somme donne l'énergie reçue, pas le rendement."],
 ["rendement = énergie perdue × énergie reçue","Le rendement est un quotient : énergie utile ÷ énergie reçue."]);
Q("3e","En1","Un appareil reçoit 1 200 kJ et fournit 1 050 kJ d'énergie utile. Quel est son rendement ?",
 ["87,5 %","1 050 ÷ 1 200 = 0,875, soit 87,5 %."],
 ["114 %","On a divisé l'énergie reçue par l'énergie utile ; un rendement ne dépasse jamais 100 %."],
 ["150 %","150 kJ est l'énergie perdue (1 200 − 1 050), pas un pourcentage."],
 ["12,5 %","12,5 % correspond à la part perdue, pas au rendement."]);
Q("3e","En1","Un rendement peut-il dépasser 100 % ?",
 ["Non : l'énergie utile est toujours inférieure ou égale à l'énergie reçue","L'énergie se conserve : un convertisseur ne peut pas fournir plus qu'il ne reçoit."],
 ["Oui, pour les appareils récents","Aucun appareil ne crée d'énergie : le rendement reste inférieur ou égal à 100 %."],
 ["Oui, si l'appareil chauffe beaucoup","La chaleur est souvent de l'énergie perdue : elle fait baisser le rendement."],
 ["Oui, pour les centrales nucléaires","Une centrale nucléaire a un rendement bien inférieur à 100 %."]);

/* ---------- E1 · Production de l'électricité (3e) ---------- */
Q("3e","E1","Quel appareil, présent dans la plupart des centrales, convertit l'énergie mécanique en énergie électrique ?",
 ["L'alternateur","Le mouvement relatif d'un aimant et d'une bobine produit une tension alternative."],
 ["La turbine","La turbine transforme l'énergie du fluide (eau, vapeur, vent) en rotation : elle entraîne l'alternateur."],
 ["La chaudière","La chaudière produit de la chaleur par combustion."],
 ["Le transformateur","Le transformateur modifie la valeur d'une tension, il ne produit pas l'électricité."]);
Q("3e","E1","On déplace un aimant devant une bobine reliée à un ampèremètre. Qu'observe-t-on ?",
 ["Un courant apparaît, alternativement dans un sens puis dans l'autre","C'est le phénomène d'induction."],
 ["Rien du tout","Le mouvement de l'aimant crée un courant dans la bobine."],
 ["Un courant toujours dans le même sens","Le courant change de sens selon le mouvement de l'aimant : il est alternatif."],
 ["La bobine devient chaude et lumineuse","On mesure un courant, la bobine ne devient pas lumineuse."]);
Q("3e","E1","Comment s'appelle le phénomène à l'origine de la tension produite par un alternateur ?",
 ["L'induction","Le mouvement relatif d'un aimant et d'une bobine crée une tension."],
 ["La combustion","La combustion produit de la chaleur, pas directement une tension."],
 ["La conduction","La conduction désigne le passage du courant dans un matériau."],
 ["La fusion","La fusion est un changement d'état (solide → liquide)."]);
Q("3e","E1","Qu'est-ce que le courant électrique dans un fil métallique ?",
 ["Une circulation d'électrons libres","Les électrons se déplacent dans le métal."],
 ["Une circulation d'eau","Il n'y a pas d'eau dans un fil électrique."],
 ["Un déplacement de molécules d'air","L'air n'intervient pas : ce sont les électrons du métal qui circulent."],
 ["Une circulation de lumière","La lumière n'est pas un courant électrique."]);
Q("3e","E1","Dans une centrale hydroélectrique, quelle est la chaîne énergétique ?",
 ["Énergie mécanique de l'eau → turbine → alternateur → énergie électrique","L'eau qui tombe fait tourner la turbine, qui entraîne l'alternateur."],
 ["Énergie chimique → chaudière → alternateur","C'est le début de la chaîne d'une centrale thermique."],
 ["Énergie nucléaire → réacteur → alternateur → énergie électrique","C'est la chaîne d'une centrale nucléaire, pas hydroélectrique."],
 ["Énergie rayonnante → panneau → énergie électrique","C'est la chaîne d'un panneau photovoltaïque."]);
Q("3e","E1","Dans une centrale thermique à flamme, quelle est la première forme d'énergie utilisée ?",
 ["L'énergie chimique du combustible (charbon, gaz, fioul)","Elle est convertie en chaleur dans la chaudière par combustion."],
 ["L'énergie mécanique du vent","C'est l'énergie utilisée par une éolienne."],
 ["L'énergie rayonnante du Soleil","C'est l'énergie utilisée par les panneaux photovoltaïques."],
 ["L'énergie nucléaire","C'est l'énergie utilisée par une centrale nucléaire."]);
Q("3e","E1","Quelle source a produit la plus grande part de l'électricité en France en 2024 (selon RTE) ?",
 ["Le nucléaire (environ 67 %)","Viennent ensuite l'hydraulique (14 %), l'éolien (9 %), le thermique (6 %) et le solaire (4 %)."],
 ["L'éolien","L'éolien représentait environ 9 % de la production."],
 ["Le solaire","Le solaire représentait environ 4 % de la production."],
 ["Le charbon et le gaz","Le thermique fossile représentait environ 6 % de la production."]);
Q("3e","E1","Quel est le principal inconvénient d'une centrale thermique au charbon ou au gaz ?",
 ["Elle rejette beaucoup de dioxyde de carbone","La combustion produit du CO₂, un gaz à effet de serre."],
 ["Elle ne fonctionne pas la nuit","C'est un inconvénient des panneaux photovoltaïques."],
 ["Elle dépend du vent","C'est un inconvénient des éoliennes."],
 ["Elle produit des déchets radioactifs","C'est un inconvénient des centrales nucléaires."]);
Q("3e","E1","Quel est le principal inconvénient d'une centrale nucléaire ?",
 ["Elle produit des déchets radioactifs, et l'uranium n'est pas renouvelable","En revanche, elle émet très peu de CO₂ en fonctionnement."],
 ["Elle rejette beaucoup de CO₂","En fonctionnement, une centrale nucléaire émet très peu de CO₂."],
 ["Elle ne produit rien quand il n'y a pas de vent","C'est l'éolienne qui dépend du vent."],
 ["Elle produit très peu d'électricité","C'est au contraire une source très productive."]);
Q("3e","E1","Pourquoi dit-on que l'énergie éolienne est intermittente ?",
 ["Parce qu'elle ne produit que lorsqu'il y a du vent","La production varie avec la météo."],
 ["Parce qu'elle pollue beaucoup","Une éolienne ne rejette pas de CO₂ en fonctionnement."],
 ["Parce qu'elle s'arrête la nuit","C'est le cas du photovoltaïque ; une éolienne peut tourner la nuit s'il y a du vent."],
 ["Parce qu'elle utilise de l'uranium","Une éolienne utilise le vent, pas l'uranium."]);
Q("3e","E1","Lors de la conversion d'énergie dans une centrale, sous quelle forme se trouve principalement l'énergie « perdue » ?",
 ["Énergie thermique (chaleur : frottements, effet Joule)","Une partie de l'énergie part en chaleur et n'est pas convertie en électricité."],
 ["Énergie électrique","L'énergie électrique est l'énergie utile produite par la centrale."],
 ["Énergie nucléaire","L'énergie perdue n'est pas sous forme nucléaire."],
 ["Énergie chimique","Les pertes se font surtout sous forme de chaleur."]);
Q("3e","E1","Quel mode de production ne produit pas d'électricité la nuit ?",
 ["Les panneaux photovoltaïques","Sans lumière, les panneaux solaires ne produisent pas."],
 ["La centrale nucléaire","Une centrale nucléaire fonctionne jour et nuit."],
 ["La centrale hydroélectrique","Un barrage peut produire à toute heure."],
 ["La centrale thermique","Une centrale thermique fonctionne indépendamment de la lumière."]);

/* ---------- E2 · Les tensions alternatives (3e) ---------- */
Q("3e","E2","Qu'est-ce qu'une tension continue ?",
 ["Une tension constante dans le temps","Par exemple celle d'une pile : sa valeur ne change pas."],
 ["Une tension toujours positive","Une tension continue peut être négative si on inverse les bornes : ce qui la caractérise, c'est qu'elle est constante."],
 ["Une tension qui change de signe","C'est une tension alternative."],
 ["Une tension qui augmente sans arrêt","Une tension continue ne varie pas."]);
Q("3e","E2","Qu'est-ce qu'une tension alternative ?",
 ["Une tension qui varie, successivement positive puis négative","Le courant change de sens régulièrement."],
 ["Une tension qui ne varie jamais","C'est une tension continue."],
 ["Une tension toujours nulle","Une tension alternative prend des valeurs positives et négatives."],
 ["La tension d'une pile","Une pile délivre une tension continue."]);
Q("3e","E2","Deux DEL montées tête-bêche sur un générateur clignotent à tour de rôle. Qu'en conclut-on ?",
 ["Le courant change de sens : la tension est alternative","Une DEL ne laisse passer le courant que dans un sens ; chacune s'allume quand le sens lui convient."],
 ["La tension est continue","Avec une tension continue, une seule DEL resterait allumée."],
 ["Les DEL sont cassées","Ce clignotement est normal et montre l'alternance du courant."],
 ["Il n'y a pas de courant","Les DEL s'allument : un courant circule."]);
Q("3e","E2","Quel appareil délivre une tension alternative au laboratoire ?",
 ["Le GBF (générateur basse fréquence)","Il délivre des tensions de différentes formes : sinusoïdale, triangulaire, carrée…"],
 ["Une pile","Une pile délivre une tension continue."],
 ["Un voltmètre","Un voltmètre mesure une tension, il n'en produit pas."],
 ["Une lampe","Une lampe est un récepteur."]);
Q("3e","E2","Qu'est-ce que la période T d'une tension alternative ?",
 ["La durée d'un motif élémentaire, qui se répète","Elle s'exprime en secondes."],
 ["La tension maximale","La tension maximale est U(max), une valeur en volts."],
 ["Le nombre de motifs par seconde","C'est la fréquence f."],
 ["La tension efficace","La tension efficace se mesure au voltmètre, en volts."]);
Q("3e","E2","En quelle unité s'exprime la fréquence ?",
 ["En hertz (Hz)","La fréquence est le nombre de motifs par seconde."],
 ["En secondes (s)","La seconde est l'unité de la période."],
 ["En volts (V)","Le volt est l'unité de la tension."],
 ["En ampères (A)","L'ampère est l'unité de l'intensité."]);
Q("3e","E2","Quelle relation relie la fréquence f et la période T ?",
 ["f = 1 ÷ T (f en Hz, T en s)","Plus la période est courte, plus la fréquence est grande."],
 ["f = T","La fréquence n'est pas égale à la période : elle en est l'inverse."],
 ["f = T × 1 000","On a confondu avec une conversion d'unités."],
 ["f = U ÷ T","La tension n'intervient pas dans le calcul de la fréquence."]);
Q("3e","E2","Une tension a une période de 0,02 s. Quelle est sa fréquence ?",
 ["50 Hz","f = 1 ÷ T = 1 ÷ 0,02 = 50 Hz."],
 ["0,02 Hz","0,02 est la période en secondes, pas la fréquence."],
 ["20 Hz","f = 1 ÷ 0,02 = 50 Hz."],
 ["500 Hz","Il faut calculer 1 ÷ 0,02, ce qui donne 50."]);
Q("3e","E2","Qu'indique un voltmètre en position alternative (AC) ?",
 ["La tension efficace","C'est la valeur indiquée par le voltmètre en mode alternatif."],
 ["La tension maximale","La tension maximale se lit sur l'oscillogramme."],
 ["La période","La période se mesure sur l'oscillogramme, en secondes."],
 ["La moyenne de la tension","Pour une tension sinusoïdale, la moyenne est nulle : le voltmètre affiche la tension efficace."]);
Q("3e","E2","Pour une tension sinusoïdale, quelle relation relie U(max) et U(eff) ?",
 ["U(max) ≈ 1,4 × U(eff)","Plus précisément, U(max) = √2 × U(eff), avec √2 ≈ 1,4."],
 ["U(max) = U(eff)","La tension maximale est plus grande que la tension efficace."],
 ["U(eff) = 1,4 × U(max)","C'est l'inverse : U(max) = 1,4 × U(eff)."],
 ["U(max) = 2 × U(eff)","Le coefficient est environ 1,4 (√2), pas 2."]);
Q("3e","E2","Quelles sont les caractéristiques de la tension du secteur en France ?",
 ["230 V efficaces, environ 325 V maximum, 50 Hz","C'est une tension alternative sinusoïdale."],
 ["230 V continus","La tension du secteur est alternative."],
 ["12 V et 50 Hz","12 V est la tension d'une batterie de voiture, pas du secteur."],
 ["325 V efficaces et 60 Hz","325 V est la valeur maximale ; et la fréquence en France est 50 Hz."]);
Q("3e","E2","Une tension sinusoïdale a une tension maximale de 8,4 V. Que vaut sa tension efficace ?",
 ["Environ 6 V","U(eff) = U(max) ÷ 1,4 = 8,4 ÷ 1,4 = 6 V."],
 ["Environ 11,8 V","On a multiplié par 1,4 au lieu de diviser."],
 ["8,4 V","La tension efficace est plus petite que la tension maximale."],
 ["4,2 V","On a divisé par 2 au lieu de 1,4."]);

/* ---------- E3 · Énergie et puissance électriques (3e) ---------- */
Q("3e","E3","Quelle relation donne l'énergie électrique consommée par un appareil ?",
 ["E = P × t","E en joules, P en watts, t en secondes."],
 ["E = P ÷ t","On multiplie la puissance par la durée, on ne divise pas."],
 ["E = U × I","U × I donne une puissance, pas une énergie."],
 ["E = P + t","On ne peut pas additionner une puissance et une durée."]);
Q("3e","E3","Quelle est l'unité de la puissance ?",
 ["Le watt (W)","On utilise aussi le kilowatt : 1 kW = 1 000 W."],
 ["Le joule (J)","Le joule est l'unité de l'énergie."],
 ["Le kilowattheure (kWh)","Le kWh est une unité d'énergie."],
 ["Le volt (V)","Le volt est l'unité de la tension."]);
Q("3e","E3","Que représente la puissance nominale indiquée sur un appareil ?",
 ["L'énergie qu'il reçoit et transforme chaque seconde, en fonctionnement normal","Elle est indiquée en watts sur la plaque de l'appareil."],
 ["L'énergie totale qu'il consommera dans sa vie","La puissance est une énergie par seconde, pas une énergie totale."],
 ["Sa tension de fonctionnement","La tension s'exprime en volts : c'est une autre indication."],
 ["Son prix","La puissance n'a rien à voir avec le prix."]);
Q("3e","E3","Combien de joules vaut 1 kWh ?",
 ["3 600 000 J","1 kWh = 1 000 W × 3 600 s = 3 600 000 J."],
 ["1 000 J","1 000 J = 1 kJ, bien moins qu'1 kWh."],
 ["3 600 J","3 600 J = 1 Wh, 1 000 fois moins qu'1 kWh."],
 ["60 J","On a confondu avec le nombre de minutes dans une heure."]);
Q("3e","E3","Quel appareil mesure l'énergie électrique consommée par un logement ?",
 ["Le compteur électrique","Il indique l'énergie consommée, en kWh."],
 ["Le disjoncteur","Le disjoncteur coupe le courant en cas de problème : il ne mesure pas l'énergie."],
 ["Le voltmètre","Le voltmètre mesure une tension."],
 ["L'ampèremètre","L'ampèremètre mesure une intensité."]);
Q("3e","E3","Un appareil de 1 000 W fonctionne pendant 2 h. Quelle énergie consomme-t-il ?",
 ["2 kWh","E = P × t = 1 kW × 2 h = 2 kWh."],
 ["500 kWh","On a divisé ou mélangé les unités : 1 kW × 2 h = 2 kWh."],
 ["2 000 kWh","1 000 W = 1 kW : le résultat est 2 kWh."],
 ["0,5 kWh","On a divisé la puissance par la durée au lieu de multiplier."]);
Q("3e","E3","Un four de 3 500 W fonctionne 1 h 12 min. Quelle durée faut-il utiliser en secondes ?",
 ["4 320 s","1 h 12 min = 3 600 s + 12 × 60 s = 4 320 s."],
 ["112 s","Il faut convertir les heures et les minutes en secondes."],
 ["1,12 s","1 h 12 min n'est pas 1,12 h : le temps n'est pas décimal."],
 ["4 200 s","1 h = 3 600 s et 12 min = 720 s : 3 600 + 720 = 4 320 s."]);
Q("3e","E3","Quelle relation relie la puissance, la tension et l'intensité ?",
 ["P = U × I","P en watts, U en volts, I en ampères (valable pour les appareils de chauffage et en continu)."],
 ["P = U ÷ I","U ÷ I donne une résistance, pas une puissance."],
 ["P = U + I","On multiplie U par I, on ne les additionne pas."],
 ["P = E × t","C'est E = P × t qui relie l'énergie et la puissance."]);
Q("3e","E3","Un four de 3 500 W est branché sur le secteur (230 V). Quelle intensité le traverse ?",
 ["Environ 15,2 A","I = P ÷ U = 3 500 ÷ 230 ≈ 15,2 A."],
 ["805 000 A","On a multiplié P par U au lieu de diviser."],
 ["0,07 A","On a divisé U par P : il faut diviser P par U."],
 ["3 730 A","On a additionné : il faut diviser P par U."]);
Q("3e","E3","Avant d'utiliser P = U × I, que faut-il faire avec une intensité donnée en mA ?",
 ["La convertir en ampères","Par exemple 500 mA = 0,5 A."],
 ["La multiplier par 3 600","3 600 sert à convertir des heures en secondes."],
 ["Rien, on peut l'utiliser telle quelle","La formule demande I en ampères : sinon le résultat est 1 000 fois trop grand."],
 ["La convertir en volts","On ne convertit pas une intensité en tension."]);
Q("3e","E3","Pour convertir une énergie de joules en kilowattheures, il faut…",
 ["Diviser par 3 600 000","1 kWh = 3 600 000 J."],
 ["Multiplier par 3 600 000","On multiplie pour passer des kWh aux joules, pas l'inverse."],
 ["Diviser par 1 000","Diviser par 1 000 donne des kilojoules, pas des kWh."],
 ["Multiplier par 60","Le facteur est 3 600 000."]);
Q("3e","E3","Lequel de ces appareils a en général la plus grande puissance ?",
 ["Un four électrique (quelques milliers de watts)","Les appareils qui chauffent ont souvent une grande puissance."],
 ["Une lampe LED (quelques watts)","Une lampe LED consomme très peu."],
 ["Un chargeur de téléphone (environ 10 à 20 W)","Un chargeur a une petite puissance."],
 ["Une montre à pile","Une montre consomme une puissance minuscule."]);

/* ---------- C1 · Le dioxyde de carbone (3e) ---------- */
Q("3e","C1","Quel est le gaz à effet de serre le plus abondant dans l'atmosphère ?",
 ["La vapeur d'eau","Le dioxyde de carbone (CO₂) arrive en deuxième position."],
 ["Le dioxyde de carbone","Le CO₂ est le deuxième gaz à effet de serre le plus abondant, derrière la vapeur d'eau."],
 ["Le dioxygène","Le dioxygène n'est pas un gaz à effet de serre."],
 ["Le diazote","Le diazote, le plus abondant de l'air, n'est pas un gaz à effet de serre."]);
Q("3e","C1","Quels sont les deux phénomènes principaux qui produisent du CO₂ ?",
 ["La respiration des êtres vivants et les combustions","Ces deux phénomènes rejettent du dioxyde de carbone."],
 ["La photosynthèse et l'évaporation","La photosynthèse consomme du CO₂ ; l'évaporation n'en produit pas."],
 ["La fusion et la solidification","Ce sont des changements d'état, qui ne produisent pas de CO₂."],
 ["La pluie et le vent","Ces phénomènes météorologiques ne produisent pas de CO₂."]);
Q("3e","C1","Que produit la respiration ?",
 ["Du dioxyde de carbone, de l'eau et d'autres déchets","Elle utilise du dioxygène et du glucose."],
 ["Du dioxygène","La respiration consomme du dioxygène, elle n'en produit pas."],
 ["Du glucose","Le glucose est consommé par la respiration."],
 ["Rien, elle ne transforme rien","La respiration transforme le dioxygène et le glucose en CO₂ et en eau."]);
Q("3e","C1","La combustion du charbon, du bois ou du butane transforme l'énergie chimique en…",
 ["Énergie thermique (chaleur), en produisant du CO₂","Ces combustions de substances carbonées produisent de grandes quantités de CO₂."],
 ["Énergie nucléaire","Une combustion est une réaction chimique, pas nucléaire."],
 ["Dioxygène","La combustion consomme du dioxygène."],
 ["Énergie électrique directement","La combustion produit de la chaleur ; une centrale doit ensuite la convertir en électricité."]);
Q("3e","C1","Que manque-t-il dans l'équation : carbone + dioxygène → … ?",
 ["Du dioxyde de carbone","La combustion complète du carbone produit du dioxyde de carbone (C + O₂ → CO₂)."],
 ["De l'eau seulement","La combustion du carbone pur ne produit pas d'eau."],
 ["Du diazote","Le diazote n'intervient pas dans cette combustion."],
 ["Du glucose","Le glucose n'est pas produit par une combustion."]);
Q("3e","C1","En plus de la respiration et des combustions, quelles activités humaines augmentent la quantité de CO₂ dans l'air ?",
 ["L'industrie, la déforestation, les transports, l'agriculture, la production d'électricité et de chaleur","Ces activités accentuent la présence de CO₂ dans l'atmosphère."],
 ["Uniquement la respiration des animaux","Les activités humaines jouent un rôle important dans l'augmentation du CO₂."],
 ["La plantation d'arbres","Les arbres absorbent du CO₂ : planter des arbres n'en augmente pas la quantité."],
 ["Aucune activité humaine","L'activité humaine est la cause principale de l'augmentation du CO₂."]);
Q("3e","C1","Que montre le cycle naturel du carbone ?",
 ["Un équilibre entre les échanges de carbone, que l'activité humaine déstabilise","Il y a donc de plus en plus de gaz à effet de serre dans l'atmosphère."],
 ["Que le carbone disparaît peu à peu","Le carbone ne disparaît pas : il circule entre différents réservoirs."],
 ["Que l'Homme n'a aucune influence","L'activité humaine déséquilibre ce cycle."],
 ["Que le CO₂ ne vient que des volcans","Les volcans en rejettent un peu, mais les échanges naturels et humains sont bien plus importants."]);
Q("3e","C1","Dans le cycle du carbone, quel phénomène retire du CO₂ de l'atmosphère ?",
 ["La photosynthèse des végétaux","Les végétaux absorbent le CO₂ pour fabriquer leur matière."],
 ["La respiration","La respiration rejette du CO₂."],
 ["La combustion","La combustion rejette du CO₂."],
 ["La décomposition","La décomposition des êtres vivants rejette du CO₂."]);
Q("3e","C1","Qu'est-ce que l'empreinte carbone ?",
 ["La quantité totale de gaz à effet de serre émise par une personne, un pays ou un produit","Elle s'exprime en équivalent CO₂."],
 ["La trace laissée par une chaussure sur le sol","C'est une image : l'empreinte carbone mesure des émissions de gaz à effet de serre."],
 ["La quantité de carbone dans un crayon","Il s'agit des émissions de gaz à effet de serre, pas du carbone contenu dans un objet."],
 ["La quantité de dioxygène respirée","L'empreinte carbone concerne les émissions de gaz à effet de serre."]);
Q("3e","C1","En quelle unité exprime-t-on l'empreinte carbone ?",
 ["En équivalent CO₂ (kg éq. CO₂ ou t éq. CO₂)","Les différents gaz à effet de serre sont convertis en une quantité équivalente de CO₂."],
 ["En litres","Le litre est une unité de volume."],
 ["En degrés Celsius","Le degré Celsius exprime une température."],
 ["En watts","Le watt est l'unité de la puissance."]);
Q("3e","C1","Pour un objet, quelles étapes prend-on en compte dans son empreinte carbone ?",
 ["De l'extraction des ressources à la fin de vie (fabrication, transport, utilisation, recyclage)","On mesure les émissions sur tout le cycle de vie de l'objet."],
 ["Uniquement son utilisation","La fabrication et le transport émettent souvent beaucoup de gaz à effet de serre."],
 ["Uniquement sa fabrication","Il faut aussi compter le transport, l'utilisation et la fin de vie."],
 ["Uniquement son recyclage","Le recyclage n'est qu'une des étapes du cycle de vie."]);
Q("3e","C1","Selon le ministère de la Transition écologique (chiffres 2023), quels sont les trois plus gros postes de l'empreinte carbone d'un Français ?",
 ["Les déplacements, l'alimentation et le logement","Environ 24 %, 23 % et 21 % de l'empreinte moyenne : plus des deux tiers à eux trois."],
 ["Les téléphones, les ordinateurs et les télévisions","Le numérique compte, mais il est loin derrière les déplacements, l'alimentation et le logement."],
 ["La respiration, le sport et le sommeil","La respiration humaine n'est pas comptée dans l'empreinte carbone liée à la consommation."],
 ["Les livres, les jouets et les vêtements","Ces biens comptent, mais moins que les trois grands postes."]);
Q("3e","C1","Laquelle de ces actions permet de réduire son empreinte carbone ?",
 ["Se déplacer en bus, en train ou à vélo plutôt qu'en voiture","Les transports en commun et le vélo émettent beaucoup moins de CO₂ par personne."],
 ["Prendre l'avion plus souvent","L'avion a une très forte empreinte carbone."],
 ["Chauffer davantage son logement","Le chauffage consomme de l'énergie, souvent émettrice de CO₂."],
 ["Laisser les appareils allumés en permanence","Cela augmente la consommation d'énergie."]);

/* ---------- C2 · Effet de serre et climat (3e) ---------- */
Q("3e","C2","Qu'est-ce que l'effet de serre ?",
 ["Un réchauffement naturel de l'atmosphère dû aux gaz à effet de serre","Il est indispensable à la vie sur Terre."],
 ["Un phénomène uniquement causé par l'Homme","L'effet de serre est naturel ; l'Homme l'accentue."],
 ["Le refroidissement de la Terre la nuit","L'effet de serre limite au contraire le refroidissement."],
 ["Un trou dans la couche d'ozone","Le trou dans la couche d'ozone est un autre phénomène."]);
Q("3e","C2","Sans effet de serre, quelle serait environ la température moyenne à la surface de la Terre ?",
 ["Environ −18 °C","Avec l'effet de serre naturel, elle est d'environ +15 °C."],
 ["Environ +15 °C","+15 °C, c'est la température moyenne AVEC l'effet de serre."],
 ["Environ +40 °C","Sans effet de serre, la Terre serait beaucoup plus froide, pas plus chaude."],
 ["Environ 0 °C","Elle serait encore plus basse : environ −18 °C."]);
Q("3e","C2","Que fait la surface de la Terre après avoir été chauffée par la lumière du Soleil ?",
 ["Elle émet un rayonnement infrarouge vers l'atmosphère","Ce rayonnement est en partie capté par les gaz à effet de serre."],
 ["Elle absorbe tout sans rien renvoyer","La Terre chauffée émet un rayonnement infrarouge."],
 ["Elle produit de la lumière visible","La Terre émet surtout de l'infrarouge, invisible."],
 ["Elle émet du dioxyde de carbone","Ce ne sont pas des gaz qui sont émis, mais un rayonnement infrarouge."]);
Q("3e","C2","Que font les gaz à effet de serre ?",
 ["Ils absorbent une partie du rayonnement infrarouge et renvoient de la chaleur vers la surface","Ils limitent ainsi la perte de chaleur vers l'espace."],
 ["Ils bloquent toute la lumière du Soleil","La lumière du Soleil traverse en grande partie l'atmosphère."],
 ["Ils fabriquent de la chaleur","Ils ne fabriquent pas d'énergie : ils la retiennent et la renvoient."],
 ["Ils empêchent la pluie de tomber","L'effet de serre n'empêche pas les précipitations."]);
Q("3e","C2","Lequel de ces gaz n'est pas un gaz à effet de serre ?",
 ["Le dioxygène (O₂)","Les principaux gaz à effet de serre sont la vapeur d'eau, le CO₂, le méthane, le protoxyde d'azote et l'ozone."],
 ["Le méthane (CH₄)","Le méthane est un gaz à effet de serre."],
 ["Le dioxyde de carbone (CO₂)","Le CO₂ est un gaz à effet de serre."],
 ["La vapeur d'eau (H₂O)","La vapeur d'eau est le principal gaz à effet de serre naturel."]);
Q("3e","C2","Pourquoi la vapeur d'eau ne s'accumule-t-elle pas dans l'atmosphère comme le CO₂ ?",
 ["L'excès de vapeur d'eau retombe sous forme de précipitations","La quantité de vapeur d'eau dépend surtout de la température."],
 ["Parce qu'elle n'existe pas dans l'air","Il y a de la vapeur d'eau dans l'air : c'est même le principal gaz à effet de serre."],
 ["Parce qu'elle se transforme en CO₂","La vapeur d'eau ne se transforme pas en CO₂."],
 ["Parce qu'elle part dans l'espace","Elle reste dans l'atmosphère et retombe en pluie ou en neige."]);
Q("3e","C2","Dans l'expérience de la cloche, que constate-t-on ?",
 ["La température augmente davantage sous la cloche qu'à l'air libre","La cloche retient la chaleur, comme un modèle simplifié de l'atmosphère."],
 ["La température baisse sous la cloche","Elle augmente plus vite sous la cloche."],
 ["Les deux températures restent égales","On observe une différence : +3,1 °C sous la cloche, +1,5 °C à l'extérieur."],
 ["La cloche empêche la lumière de passer","La lumière traverse la cloche transparente."]);
Q("3e","C2","Depuis quand l'activité humaine rejette-t-elle de plus en plus de CO₂ ?",
 ["Depuis la révolution industrielle, vers 1850","L'utilisation massive du charbon puis du pétrole a augmenté les émissions."],
 ["Depuis l'Antiquité, au même rythme","Les émissions ont fortement augmenté depuis la révolution industrielle."],
 ["Depuis l'an 2000 seulement","L'augmentation a commencé bien avant, vers 1850."],
 ["Elle n'en rejette pas","L'activité humaine est la principale cause de l'augmentation du CO₂."]);
Q("3e","C2","Comment a évolué la concentration de CO₂ dans l'atmosphère ?",
 ["Elle dépasse aujourd'hui 400 ppm, alors qu'elle était restée sous 300 ppm pendant des centaines de milliers d'années","Cette augmentation rapide accentue l'effet de serre."],
 ["Elle a diminué","Elle a fortement augmenté depuis 1850."],
 ["Elle est restée stable","Elle augmente chaque année."],
 ["Elle est passée de 400 à 300 ppm","C'est l'inverse : elle est passée de moins de 300 ppm à plus de 400 ppm."]);
Q("3e","C2","Qu'est-ce que le réchauffement climatique ?",
 ["L'augmentation de la température moyenne de la Terre due à l'accentuation de l'effet de serre","Plus de gaz à effet de serre retient plus de chaleur."],
 ["Une journée très chaude en été","Une journée chaude est un phénomène météo ; le climat se mesure sur des décennies."],
 ["L'effet de serre naturel","L'effet de serre naturel existe depuis toujours ; le réchauffement vient de son accentuation."],
 ["Le refroidissement des océans","Le réchauffement concerne aussi les océans, qui se réchauffent."]);
Q("3e","C2","Pourquoi l'effet de serre naturel est-il indispensable à la vie sur Terre ?",
 ["Sans lui, la température moyenne serait d'environ −18 °C","Il permet une température moyenne d'environ +15 °C, compatible avec l'eau liquide et la vie."],
 ["Parce qu'il produit le dioxygène","Le dioxygène est produit par la photosynthèse, pas par l'effet de serre."],
 ["Parce qu'il empêche les tempêtes","L'effet de serre n'empêche pas les tempêtes."],
 ["Il n'est pas indispensable","Sans effet de serre, la Terre serait gelée."]);
Q("3e","C2","Quel lien y a-t-il entre consommation d'énergie et effet de serre ?",
 ["Produire de l'énergie émet des gaz à effet de serre (surtout du CO₂)","Plus on consomme d'énergie, plus on produit de gaz à effet de serre."],
 ["Aucun lien","La production d'énergie est une source importante de gaz à effet de serre."],
 ["Consommer de l'énergie retire du CO₂ de l'air","C'est l'inverse : la production d'énergie en rejette."],
 ["Seule l'énergie solaire produit du CO₂","Ce sont surtout les énergies fossiles qui produisent du CO₂."]);

/* ---------- M1 · La structure de l'atome (3e) ---------- */
Q("3e","M1","Quelles particules trouve-t-on dans le noyau d'un atome ?",
 ["Des protons et des neutrons","Le noyau contient les nucléons : protons et neutrons. Les électrons sont autour."],
 ["Des électrons seulement","Les électrons tournent autour du noyau, ils ne sont pas dedans."],
 ["Des protons et des électrons","Les électrons ne sont pas dans le noyau : ils forment le cortège électronique."],
 ["Des molécules","C'est l'inverse : les molécules sont formées d'atomes."]);
Q("3e","M1","Parmi ces particules, laquelle ne porte aucune charge électrique ?",
 ["Le neutron","Le neutron est neutre, comme son nom l'indique."],
 ["Le proton","Le proton porte une charge positive."],
 ["L'électron","L'électron porte une charge négative."],
 ["Aucune : elles sont toutes chargées","Le neutron n'est pas chargé."]);
Q("3e","M1","Un atome possède 8 protons. Combien possède-t-il d'électrons ?",
 ["8","Un atome est électriquement neutre : autant d'électrons que de protons."],
 ["16","On n'additionne pas : il faut 8 charges négatives pour compenser 8 charges positives."],
 ["0","Sans électrons, l'ensemble serait chargé positivement : ce ne serait pas un atome."],
 ["On ne peut pas le savoir","Si : un atome est neutre, il a autant d'électrons que de protons."]);
Q("3e","M1","Que désigne la lettre Z ?",
 ["Le numéro atomique, c'est-à-dire le nombre de protons","Z est le nombre de charges positives du noyau."],
 ["Le nombre de neutrons","Le nombre de neutrons se calcule par A − Z."],
 ["Le nombre de nucléons","Le nombre de nucléons est le nombre de masse, noté A."],
 ["La taille de l'atome","Z compte des protons, ce n'est pas une longueur."]);
Q("3e","M1","Un atome de phosphore a Z = 15 et A = 31. Combien a-t-il de neutrons ?",
 ["16","Neutrons = A − Z = 31 − 15 = 16."],
 ["15","15 est le nombre de protons (et d'électrons)."],
 ["31","31 est le nombre de nucléons : protons et neutrons ensemble."],
 ["46","Il faut soustraire Z de A, pas les additionner."]);
Q("3e","M1","Quel est l'ordre de grandeur du diamètre d'un atome simple ?",
 ["10⁻¹⁰ m","Soit 0,1 nm : un dixième de milliardième de mètre."],
 ["10⁻³ m","10⁻³ m, c'est un millimètre : on le voit à l'œil nu."],
 ["10⁻⁶ m","10⁻⁶ m est un micromètre : c'est encore 10 000 fois plus grand qu'un atome."],
 ["10⁻¹⁵ m","C'est l'ordre de grandeur du noyau, pas de l'atome."]);
Q("3e","M1","La masse d'un atome est presque égale à la masse…",
 ["de son noyau","Les électrons sont très légers : leur masse est négligeable."],
 ["de ses électrons","Les électrons sont bien plus légers que les nucléons."],
 ["de ses neutrons seulement","Les protons comptent aussi : tous les nucléons."],
 ["du vide qu'il contient","Le vide n'a pas de masse."]);
Q("3e","M1","Qu'est-ce qu'un modèle de l'atome ?",
 ["Une représentation imaginée pour décrire sa constitution","Quand un modèle ne convient plus, on en propose un plus performant."],
 ["Une photo très agrandie de l'atome","Un modèle n'est pas une photographie : c'est une représentation imaginée."],
 ["Un atome pris comme référence dans un musée","Il ne s'agit pas d'un objet conservé."],
 ["Une description qui ne change jamais","Les modèles de l'atome ont changé au fil de l'histoire."]);
Q("3e","M1","Qu'est-ce qui permet de savoir à quel élément chimique appartient un atome ?",
 ["Son nombre de protons","Des atomes qui ont le même nombre de protons appartiennent au même élément."],
 ["Son nombre d'orbites","Des éléments différents peuvent avoir le même nombre d'orbites."],
 ["La taille du dessin","La taille d'un dessin n'a pas de sens physique."],
 ["La molécule où il se trouve","Un atome d'oxygène reste de l'oxygène quelle que soit la molécule."]);
Q("3e","M1","Dans la classification périodique, comment les éléments sont-ils rangés ?",
 ["Par numéro atomique croissant","On passe d'une case à la suivante en ajoutant un proton."],
 ["Par ordre alphabétique","H, He, Li… : ce n'est pas l'ordre alphabétique."],
 ["Par couleur","Les couleurs indiquent les familles, pas l'ordre."],
 ["Par date de découverte","L'or et le fer sont connus depuis l'Antiquité, mais ne sont pas en tête."]);
