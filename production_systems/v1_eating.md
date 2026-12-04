# Production system v1_eating

## **Prioridades**

1 - Caçar - Se vir um fantasma assustado perto, em linha reta, vai na direção dele para o comer

2 - Fugir - Se vir um fantasma perto, em linha reta, foge na direção oposta

3 - Comer - Se tiver uma pastilha na casa seguinte na direção em que já se move, continua em frente. Se não, come a pastilha da casa ao lado. Se não tiver, mas vir uma pastilha mais longe em linha reta, anda na direção dela

4 - Andar - Se não vir nada de interessante, anda para a primeira direção livre que não seja voltar para trás

## **Perceções**

Parede ao lado (wall_d) - se a casa ao lado é uma parede (pode ser para cima, baixo, esquerda ou direita)

Fantasma (ghost_d(5)) - se há um fantasma (cima, baixo, esquerda ou direita), a 4 casas ou menos, sem paredes pelo meio. Conta qualquer fantasma, assustado ou não

Fantasma assustado (ghost_frightened_d(6)) - o mesmo que a anterior, mas só conta fantasmas assustados, até 5 casas

Pastilha ao lado (dot_d(2)) - diz se há uma pastilha ou power pellet na casa ao lado. Usa-se alcance 2 porque, com alcance 1, a perceção só verifica a casa onde ele já está

Pastilha à vista (dot_d(10)) - diz se há uma pastilha ou power pellet numa direção, a 9 casas ou menos, sem parede pelo meio

Direção em que se move (moving_d) - diz se o pacman está a mover-se para cima, baixo, esquerda ou direita. É usada para evitar que ele volte atrás e para continuar a comer o corredor em que está

Não há perceções novas nesta versão: a regra 3a usa moving_d, que já existia desde a v0.1.


## **Ações - Cada ação muda a direção em que ele se desloca**

up - Move-se para cima

left - Move-se para a esquerda

down - Move-se para baixo

right - Move-se para a direita


## **Legenda do sistema de produção**

d - representa uma direção (up, left, down ou right). Em cada regra, as direções são testadas sempre por esta ordem!

oposta(d) - é a direção contrária a d

wall_oposta(d) e moving_oposta(d) não são perceções novas: são wall_d e moving_d aplicadas à direção oposta a d

As regras são verificadas de 1 a 6, e a primeira cuja condição é verdadeira decide a ação


## **Sistema de Produção**

1 - ghost_frightened_d(6) -> d - se houver um fantasma assustado numa direção, o pacman vai nessa direção

2 - ghost_d(5) e não wall_oposta(d) -> oposta(d) - se houver um fantasma numa direção e não houver parede do lado oposto, o pacman vai para o lado oposto

3a - dot_d(2) e moving_d -> d - se houver uma pastilha na casa seguinte na direção em que já se move, o pacman continua em frente (nova)

3 - dot_d(2) -> d - se houver uma pastilha na casa ao lado, o pacman vai nessa direção

4 - dot_d(10) -> d - se houver uma pastilha mais longe numa direção, o pacman vai nessa direção

5 - não wall_d e não moving_oposta(d) -> d - o pacman vai para a primeira direção sem parede, desde que não seja a direção oposta à que ele se está a mover