# Production system v2_hunting

## **Prioridades**

1 - Sobreviver - Se o caminho à frente for perigoso, muda para a primeira direção segura

2 - Caçar - Se vir um fantasma assustado perto, em linha reta, a vir na sua direção, vai ao encontro dele para o comer (só se essa direção for segura). Fantasmas assustados que se afastam são ignorados, porque andam à mesma velocidade e nunca seriam apanhados

3 - Comer - Se tiver uma pastilha na casa seguinte na direção em que já se move, continua. Se não, come a pastilha da casa ao lado. Se não tiver, mas vir uma pastilha mais longe em linha reta, anda na direção dela (sempre só se essa direção for segura)

4 - Andar - Se não vir nada de interessante, anda para a primeira direção segura que não seja voltar para trás

5 - Último recurso - Se não houver nenhuma direção segura, vai para uma direção onde pelo menos não morre já neste passo. Se nem isso houver, vai para qualquer direção livre (nunca fica parado)

## **Perceções**

Fantasma perigoso - um fantasma vivo e não assustado. Os fantasmas assustados são ignorados por todas as perceções de sobrevivência

Pastilha ao lado (dot_d(2)) - diz se há uma pastilha ou power pellet na casa ao lado. Usa-se alcance 2 porque, com alcance 1, a perceção só verifica a casa onde ele já está

Pastilha à vista (dot_d(10)) - diz se há uma pastilha ou power pellet numa direção, a 9 casas ou menos, sem parede pelo meio

Direção em que se move (moving_d) - diz se o pacman está a mover-se para cima, baixo, esquerda ou direita. É usada para evitar que ele volte atrás e para continuar a comer o corredor em que está

Bloqueado (blocked_d) - a casa ao lado é uma parede ou a entrada da casa dos fantasmas

Casa seguinte perigosa (next_cell_unsafe_d) - há um fantasma perigoso na casa seguinte na direção d, ou numa casa ao lado dela. Um fantasma aí pode entrar nessa casa no mesmo passo e apanhar o pacman

Corredor perigoso (corridor_ghost_d) - segue o corredor na direção d até à próxima junção e vê se há um fantasma perigoso dentro dele, ou à volta da junção a vir na direção dela. Se encontrar uma power pellet antes de ver algum fantasma, o corredor não é perigoso (é uma fuga)

Direção segura (safe_d) - não blocked_d, não next_cell_unsafe_d e não corridor_ghost_d

Perigo à frente (danger_ahead) - a direção atual do pacman está livre mas não é segura

**Nova:**

Fantasma assustado a aproximar-se (frightened_approaching_d) - há um fantasma assustado em linha reta na direção d, até 5 casas, sem paredes pelo meio, e esse fantasma está a mover-se na direção do pacman. Substitui ghost_frightened_d(6), que não distinguia os fantasmas que se aproximam dos que se afastam


## **Ações - Cada ação muda a direção em que ele se desloca**

up - Move-se para cima

left - Move-se para a esquerda

down - Move-se para baixo

right - Move-se para a direita


## **Legenda do sistema de produção**

d - representa uma direção (up, left, down ou right). Em cada regra, as direções são testadas sempre por esta ordem!

oposta(d) - é a direção contrária a d

As regras são verificadas por ordem (R1 a F2), e a primeira cuja condição é verdadeira decide a ação


## **Sistema de Produção**

R1 - danger_ahead e safe_d -> d - se o caminho à frente for perigoso, o pacman vai para a primeira direção segura

R2 - frightened_approaching_d e safe_d -> d - se houver um fantasma assustado a vir na direção do pacman, numa direção segura, o pacman vai ao encontro dele (alterada)

R3a - dot_d(2) e moving_d e safe_d -> d - se houver uma pastilha na casa seguinte na direção em que já se move, o pacman continua

R3 - dot_d(2) e safe_d -> d - se houver uma pastilha na casa ao lado numa direção segura, o pacman vai nessa direção

R4 - dot_d(10) e safe_d -> d - se houver uma pastilha mais longe numa direção segura, o pacman vai nessa direção

R5 - safe_d e não moving_oposta(d) -> d - o pacman vai para a primeira direção segura desde que não seja a direção oposta à que ele se está a mover

F1 - não blocked_d e não next_cell_unsafe_d -> d - não há direções seguras: o pacman vai para uma direção onde não morre já neste passo

F2 - não blocked_d -> d - o pacman vai para a primeira direção livre, para nunca ficar parado