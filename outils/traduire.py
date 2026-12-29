"""Fabrique /tackle/en/ et /tackle/pt/ à partir de tackle/index.html (la page française est la source).
Lancer : python3 outils/traduire.py. Un texte français modifié mais absent d'ici arrête le script."""
import os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
Q = '«&nbsp;Tackle&nbsp;!&nbsp;»'
T = [
 ('TACKLE — le quiz foot entre potes', 'TACKLE — the football quiz for mates', 'TACKLE — o quiz de futebol entre amigos'),
 ("TACKLE, le quiz foot à jouer en équipe sur un seul téléphone. Un Défi du jour gratuit, cinq jeux et le Tackle pour voler la réponse. Sur l'App Store et Google Play.",
  'TACKLE, the football quiz to play in teams on one phone. A free Daily Challenge, five games and the Tackle to steal the answer. On the App Store and Google Play.',
  'TACKLE, o quiz de futebol para jogar em equipas num só telemóvel. Um Desafio do dia grátis, cinco jogos e o Tackle para roubar a resposta. Na App Store e no Google Play.'),
 ('Vos débats foot valent enfin des points. De 1 à 4 équipes, un seul téléphone, cinq jeux et le Tackle pour voler la réponse.',
  'Your football debates finally score points. 1 to 4 teams, one phone, five games and the Tackle to steal the answer.',
  'As vossas discussões de futebol valem finalmente pontos. De 1 a 4 equipas, um só telemóvel, cinco jogos e o Tackle para roubar a resposta.'),
 ('TACKLE, le quiz foot entre potes', 'TACKLE, the football quiz for mates', 'TACKLE, o quiz de futebol entre amigos'),
 ('aria-label="Langue"', 'aria-label="Language"', 'aria-label="Idioma"'),
 ('Vos débats foot valent enfin des points.', 'Your football debates finally score points.', 'As vossas discussões valem finalmente pontos.'),
 ("De 1 à 4 équipes, un seul téléphone. Trouve le joueur avant les autres. Et quand l'adversaire sèche, crie " + Q + " pour lui voler la réponse.",
  '1 to 4 teams, one phone. Find the player before the others do. And when your opponents are stuck, shout “Tackle!” to steal their answer.',
  'De 1 a 4 equipas, um só telemóvel. Descobre o jogador antes dos outros. E quando o adversário bloqueia, grita «Tackle!» para lhe roubar a resposta.'),
 ('Gratuit : le Défi du jour et 2 parties par jour. Achats en option pour jouer sans limite.',
  'Free: the Daily Challenge and 2 games a day. Optional purchases for unlimited play.',
  'Grátis: o Desafio do dia e 2 partidas por dia. Compras opcionais para jogar sem limites.'),
 ('Jouer dans le navigateur', 'Play in your browser', 'Jogar no navegador'),
 ('Écran du Défi du jour terminé : 22 points sur 25, 4 jours de suite', 'Daily Challenge finished: 22 points out of 25, 4 days in a row', 'Desafio do dia concluído: 22 pontos em 25, 4 dias seguidos'),
 ('<h2>Défi du jour</h2>', '<h2>Daily Challenge</h2>', '<h2>Desafio do dia</h2>'),
 ('5 joueurs à trouver, les mêmes pour tout le monde. Un seul essai par jour. Partage ton score sur 25 et vois si tes potes font mieux.',
  '5 players to find, the same for everyone. One try a day. Share your score out of 25 and see if your mates can beat it.',
  '5 jogadores para descobrir, os mesmos para todos. Uma só tentativa por dia. Partilha a tua pontuação em 25 e vê se os teus amigos fazem melhor.'),
 ('Cinq jeux</h2>', 'Five games</h2>', 'Cinco jogos</h2>'),
 ('<b>Carrière</b><span>Ses clubs, un par un. Trouve le joueur.', '<b>Career</b><span>His clubs, one by one. Find the player.', '<b>Carreira</b><span>Os seus clubes, um a um. Descobre o jogador.'),
 ("<b>Qui suis-je ?</b><span>Jusqu'à cinq indices, du plus dur au plus facile.", '<b>Who Am I?</b><span>Up to five clues, from hardest to easiest.', '<b>Quem sou eu?</b><span>Até cinco pistas, da mais difícil à mais fácil.'),
 ('<b>Le Match</b><span>Une compétition, un score. Quelles équipes ont joué ?', '<b>The Match</b><span>A competition, a score. Which teams played?', '<b>O Jogo</b><span>Uma competição, um resultado. Que equipas jogaram?'),
 ('<b>Plus ou Moins</b><span>Plus de buts ou moins de buts que le précédent ?', '<b>Higher or Lower</b><span>More goals or fewer goals than the last one?', '<b>Mais ou Menos</b><span>Mais golos ou menos golos do que o anterior?'),
 ('<b>Vrai ou Faux</b><span>Encaisse tes points, ou continue au risque de tout perdre.', '<b>True or False</b><span>Bank your points, or keep going and risk losing them all.', '<b>Verdadeiro ou Falso</b><span>Arrecada os teus pontos, ou continua e arrisca perder tudo.'),
 ('<h2>Crie ' + Q + '</h2>', '<h2>Shout “Tackle!”</h2>', '<h2>Grita «Tackle!»</h2>'),
 ("Une équipe se trompe, passe ou laisse filer ses 30 secondes ? Les adversaires ont 5 secondes pour lui voler la réponse. S'ils se ratent, ce sont eux qui perdent les points.",
  'A team gets it wrong, passes or lets its 30 seconds run out? The others have 5 seconds to steal the answer. If they miss, they lose the points.',
  'Uma equipa erra, passa ou deixa acabar os seus 30 segundos? Os adversários têm 5 segundos para lhe roubar a resposta. Se falharem, são eles que perdem os pontos.'),
 ('Le jeu Carrière : trois clubs affichés sur des tickets', 'The Career game: three clubs shown on tickets', 'O jogo Carreira: três clubes em bilhetes'),
 ('Réponse ratée : les adversaires ont 5 secondes pour tacler', 'Wrong answer: opponents have 5 seconds to tackle', 'Resposta errada: os adversários têm 5 segundos para o tackle'),
 ('À vous de jouer', 'Your turn', 'É a vossa vez'),
 ('Un jeu de <a', 'A game by <a', 'Um jogo de <a'),
 ('Confidentialité</a>', 'Privacy</a>', 'Privacidade</a>'),
 ('Conditions</a>', 'Terms</a>', 'Condições</a>'),
 ('apps.apple.com/fr/app', 'apps.apple.com/app', 'apps.apple.com/pt/app'),
 ('href="/support/"', 'href="/support/#english"', 'href="/support/"'),
]
src = open('tackle/index.html', encoding='utf-8').read()
src = re.sub(r'<!-- fr seulement -->.*?<!-- /fr seulement -->\n', '', src, flags=re.S)
for k, lang in ((1, 'en'), (2, 'pt')):
    s = src
    for t in T:
        assert t[0] in s, 'Texte français introuvable : ' + t[0]
        s = s.replace(t[0], t[k])
    s = s.replace(' aria-current="page"', '')
    s = s.replace('<html lang="fr">', '<html lang="%s">' % lang)
    s = re.sub(r'(ecran-\w+)\.webp', r'\1-%s.webp' % lang, s)
    s = s.replace(' lang="%s" aria-label' % lang, ' lang="%s" aria-current="page" aria-label' % lang)
    os.makedirs('tackle/' + lang, exist_ok=True)
    open('tackle/%s/index.html' % lang, 'w', encoding='utf-8').write(s)
