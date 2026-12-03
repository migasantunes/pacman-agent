# Production system v1_survival

## **Prioridades**

1 - Sobreviver - Se o caminho à frente for perigoso, muda para a primeira direção segura

2 - Caçar - Se vir um fantasma assustado perto, em linha reta, vai na direção dele para o comer (só se essa direção for segura)

3 - Comer - Se tiver uma pastilha na casa ao lado, come-a. Se não tiver, mas vir uma pastilha mais longe em linha reta, anda na direção dela (só se essa direção for segura)

4 - Andar - Se não vir nada de interessante, anda para a primeira direção segura que não seja voltar para trás

5 - Último recurso - Se não houver nenhuma direção segura, vai para uma direção onde pelo menos não morre já neste passo. Se nem isso houver, vai para qualquer direção livre (nunca fica parado)

## **Perceções**

Fantasma perigoso - um fantasma vivo e não assustado. Os fantasmas assustados são ignorados por todas as perceções de sobrevivência

Fantasma assustado (ghost_frightened_d(6)) - Se há um fantasma assustado (cima, baixo, esquerda ou direita), até 5 casas, sem paredes pelo meio

Pastilha ao lado (dot_d(2)) - diz se há uma pastilha ou power pellet na casa ao lado. Usa-se alcance 2 porque, com alcance 1, a perceção só verifica a casa onde ele já está

Pastilha à vista (dot_d(10)) - diz se há uma pastilha ou power pellet numa direção, a 9 casas ou menos, sem parede pelo meio

Direção em que se move (moving_d) - diz se o pacman está a mover-se para cima, baixo, esquerda ou direita. É usada para evitar que ele volte atrás e entre em loops

**Novas:**

Bloqueado (blocked_d) - a casa ao lado é uma parede ou a entrada da casa dos fantasmas (o único beco sem saída do mapa)

Casa seguinte perigosa (next_cell_unsafe_d) - há um fantasma perigoso na casa seguinte na direção d, ou numa casa ao lado dela (em frente ou nas diagonais da abertura). Um fantasma aí pode entrar nessa casa no mesmo passo e apanhar o pacman. Evita os ataques pelos lados

Corredor perigoso (corridor_ghost_d) - segue o corredor na direção d (incluindo as curvas) até à próxima junção (casa com 3 ou mais saídas). É verdade se houver um fantasma perigoso dentro do corredor, ou se algum fantasma perigoso conseguir chegar à junção no mesmo número de passos que o pacman ou em menos. Os passos do fantasma são contados como ele se move de facto: nunca volta para trás. Assim, um fantasma virado para o lado contrário precisa de dar a volta e não conta como perigo. Evita que o pacman entre num corredor onde fica encurralado

Direção segura (safe_d) - não blocked_d, não next_cell_unsafe_d e não corridor_ghost_d

Perigo à frente (danger_ahead) - a direção atual do pacman está livre mas não é segura


## **Ações - Cada ação muda a direção em que ele se desloca**

up - Move-se para cima

left - Move-se para a esquerda

down - Move-se para baixo

right - Move-se para a direita


## **Legenda do sistema de produção**

d - representa uma direção (up,left,down ou right). Em cada regra, as direções são testadas sempre por esta ordem!

oposta (d) - é a direção contrária a d

As regras são verificadas de 1 a 7, e a primeira cuja condição é verdadeira decide a ação


## **Sistema de Produção**

1 - danger_ahead e safe_d -> d - se o caminho à frente for perigoso, o pacman vai para a primeira direção segura

2 - ghost_frightened_d(6) e safe_d -> d - se houver um fantasma assustado numa direção segura, o pacman vai nessa direção

3 - dot_d(2) e safe_d -> d - se houver uma pastilha na casa ao lado numa direção segura, o pacman vai nessa direção

4 - dot_d(10) e safe_d -> d - se houver uma pastilha mais longe numa direção segura, o pacman vai nessa direção

5 - safe_d e não moving_oposta(d) -> d - o pacman vai para a primeira direção segura desde que não seja a direção oposta à que ele se está a mover

6 - não blocked_d e não next_cell_unsafe_d -> d - não há direções seguras: o pacman vai para uma direção onde não morre já neste passo

7 - não blocked_d -> d - o pacman vai para a primeira direção livre, para nunca ficar parado
