Production system v0

**Prioridades**

1- Caçar - Se vir um fantasma assustado perto, em linha reta, vai na direção dele para o comer

2 - Fugir - Se vir um fantasma perto, em linha reta, foge na direção oposta

3 - Comer - Se tiver uma pastilha na casa ao lado, come-a. Se não tiver, mas vir uma pastilha mais longe em linha reta, anda na direção dela

4 - Andar - Se não vir nada de interessante, anda para a primeira direção livre

**Perceções**

Parede_lado (wall_d) - se a casa ao lado é uma parede (pode ser para cima, baixo, esquerda ou direita)

Fantasma (ghost_d(5)) - Se há um fantasma (cima, baixo, esquerda ou direita), a 4 casas ou menos, sem paredes pelo meio. Conta qualquer fantasma, assustado ou não

Fantasma assustado (ghost_frightened_d(6)) - O mesmo do de cima, mas só conta fantasmas assustados, até 5 casas

Pastilha ao lado (dot_d(2)) - diz se há uma pastilha ou power pellet na casa ao lado. Usa-se alcance 2 porque, com alcance 1, a perceção só verifica a casa onde ele já está

Pastilha à vista (dot_d(10)) - diz se há uma pastilha ou power pellet numa direção, a 9 casas ou menos, sem parede pelo meio


**Ações - Cada ação muda a direção em que ele se desloca**

up - Move-se para cima
left - Move-se para a esquerda
down - Move-se para baixo
right - Move-se para a direita


**Legenda do sistema de produção**

d - representa uma direção (up,left,down ou right). Em cada regra (1 a 5 do Production system), as direções são testadas sempre por esta ordem!

oposta (d) - é a direção contrária a d

wall_oposta(d) não é uma perceção nova - é a perceção wall_d aplicada à direção oposta a d 

As regras são verificadas de 1 a 5, e a primeira cuja condição é verdadeira decide a ação
	

**Sistema de Produção**

1- ghost_frightened_d(6) -> d - se houver um fantasma assustado numa direção, o pacman vai nessa direção

2 - ghost_d(5) e não wall_oposta(d) -> oposta(d) - se houver um fantasma numa direção e não houver parede do lado oposto, o pacman vai para o lado oposto

3 - dot_d(2) -> d - se houver uma pastilha na casa ao lado, o pacman vai nessa direção

4 - dot_d(10) -> d - se houver uma pastilha mais longe numa direção, o pacman vai nessa direção

5 - não wall_d -> d - o pacman vai para a primeira direção sem parede