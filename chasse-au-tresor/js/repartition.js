/* © 2026 Claude PETINIOT – Tous droits réservés
   Équipes de 2, 3 ou 4 joueurs : qui reçoit quels documents, porte par porte.
   Chaque porte a toujours les 4 mêmes documents (A, B, C, D, dans enigmes.js) ; seule leur répartition change.
   Une ligne = une porte ; dans une ligne, un groupe de lettres = les documents d'un joueur (joueur A, puis B, puis C, puis D).
   Règles suivies : à 2 joueurs, les documents à comparer entre eux sont séparés, pour que personne ne trouve le code seul ;
   à 3 joueurs, celui qui a deux documents change d'une porte à l'autre. */
const REPARTITION = {
  2: [["AD", "BC"], ["BC", "AD"], ["BD", "AC"], ["AC", "BD"], ["BD", "AC"]],
  3: [["AD", "B", "C"], ["A", "CD", "B"], ["A", "C", "BD"], ["AD", "B", "C"], ["A", "CD", "B"]],
};
export const TAILLES = [2, 3, 4];
/* Le nombre de joueurs est inscrit au début de l'identifiant de l'équipe (« T3_… ») : les règles Firebase n'ont pas à changer. */
export const tailleEquipe = (teamId) => Number((/^T([234])_/.exec(teamId) || [])[1]) || 4;
export const lettresEquipe = (taille) => ["A", "B", "C", "D"].slice(0, taille);
/* Lettres des documents que reçoit un joueur à la porte n. */
export function documentsDe(n, lettre, taille) {
  const rang = lettresEquipe(taille).indexOf(lettre);
  return taille === 4 || rang < 0 ? [lettre] : [...REPARTITION[taille][n - 1][rang]];
}
