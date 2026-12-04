# Production system v2_exploration

## **Prioridades**

1 - Sobreviver - Se o caminho à frente for perigoso, muda para a primeira direção segura

2 - Caçar - Se vir um fantasma assustado perto, em linha reta, vai na direção dele para o comer (só se essa direção for segura)

3 - Comer - Se tiver uma pastilha na casa seguinte na direção em que já se move, continua. Se não, come a pastilha da casa ao lado. Se não tiver, mas vir uma pastilha mais longe em linha reta, anda na direção dela (sempre só se essa direção for segura)

4 - Explorar - Se não vir nada de interessante:
- se tiver uma pastilha em memória (a última que viu e não foi comer), anda na direção que o aproxima mais dela
- se não tiver, anda na direção com o corredor reto mais comprido. Em caso de empate, prefere ir para o centro do mapa (primeiro na vertical, depois na horizontal)
- nunca volta para trás e só usa direções seguras

5 - Último recurso - Se não houver nenhuma direção segura, vai para uma direção onde pelo menos não morre já neste passo. Se nem isso houver, vai para qualquer direção livre (nunca fica parado)

## **Memória**

O pacman guarda **uma coordenada**: a posição da última pastilha que viu mas não foi comer (pellet_memory). Ocupa cerca de 10-11 bits (x de 0 a 27 são 5 bits, y de 0 a 26 são 5 bits, mais 1 bit para "memória vazia")

- **Guardar** - sempre que uma das regras R1 a R4 decide o movimento, o pacman olha para as outras direções (por ordem up, left, down, right) e guarda a primeira pastilha que vê (visible_pellet). A memória é **dinâmica**: a pastilha nova substitui sempre a antiga
- **Esquecer** - quando o pacman chega à casa da pastilha guardada, ela foi comida e a memória fica vazia
- A memória fica dentro do game_state, por isso começa vazia em cada jogo novo

## **Perceções**

Fantasma perigoso - um fantasma vivo e não assustado. Os fantasmas assustados são ignorados por todas as perceções de sobrevivência

Fantasma assustado (ghost_frightened_d(6)) - Se há um fantasma assustado (cima, baixo, esquerda ou direita), até 5 casas, sem paredes pelo meio

Pastilha ao lado (dot_d(2)) - diz se há uma pastilha ou power pellet na casa ao lado. Usa-se alcance 2 porque, com alcance 1, a perceção só verifica a casa onde ele já está

Pastilha à vista (dot_d(10)) - diz se há uma pastilha ou power pellet numa direção, a 9 casas ou menos, sem parede pelo meio

Direção em que se move (moving_d) - diz se o pacman está a mover-se para cima, baixo, esquerda ou direita. É usada para evitar que ele volte atrás e para continuar a comer o corredor em que está

Bloqueado (blocked_d) - a casa ao lado é uma parede ou a entrada da casa dos fantasmas (o único beco sem saída do mapa)

Casa seguinte perigosa (next_cell_unsafe_d) - há um fantasma perigoso na casa seguinte na direção d, ou numa casa ao lado dela. Um fantasma aí pode entrar nessa casa no mesmo passo e apanhar o pacman

Corredor perigoso (corridor_ghost_d) - segue o corredor na direção d (incluindo as curvas) até à próxima junção (visão local):
- qualquer fantasma perigoso dentro do corredor, até à junção inclusive, é perigo
- na junção, vê a primeira casa de cada saída e a linha reta para lá da junção, na mesma direção. Um fantasma aí é perigo, a não ser que se esteja a afastar da junção
- se encontrar uma power pellet antes de ver algum fantasma, o corredor não é perigoso: é uma fuga

Direção segura (safe_d) - não blocked_d, não next_cell_unsafe_d e não corridor_ghost_d

Perigo à frente (danger_ahead) - a direção atual do pacman está livre mas não é segura

**Novas:**

Pastilha visível (visible_pellet_d) - a posição da pastilha mais próxima que o pacman vê em linha reta na direção d (até 9 casas, parando nas paredes, a mesma visão que dot_d(10)). É o dot_d(10), mas diz onde está a pastilha em vez de só verdadeiro/falso. Usada só para guardar a memória

Comprimento do corredor (open_length_d) - número de casas livres em linha reta na direção d até à próxima parede

Ordem para o centro (centre_order) - ordem de desempate das direções durante a exploração: primeiro a direção vertical que vai para o centro do mapa, depois a horizontal que vai para o centro, depois a horizontal que se afasta e por fim a vertical que se afasta. Exemplo: com o pacman no canto inferior esquerdo, a ordem é up, right, left, down

Pode explorar (can_wander_d) - safe_d e d não é a direção oposta à que ele se está a mover

Na direção da memória (towards_memory_d) - há uma pastilha em memória e d é a direção (entre as can_wander_d) cuja casa seguinte fica mais perto dela (distância de Manhattan). Empates resolvidos pela centre_order

Corredor mais comprido (longest_corridor_d) - d é a direção (entre as can_wander_d) com o maior open_length_d. Empates resolvidos pela centre_order


## **Ações - Cada ação muda a direção em que ele se desloca**

up - Move-se para cima

left - Move-se para a esquerda

down - Move-se para baixo

right - Move-se para a direita

d + memorizar - move-se na direção d e depois atualiza a memória com a pastilha vista numa direção que não tomou (usada nas regras R1 a R4)


## **Legenda do sistema de produção**

d - representa uma direção (up,left,down ou right). Em cada regra, as direções são testadas sempre por esta ordem!

oposta (d) - é a direção contrária a d

Antes de testar as regras, se o pacman estiver na casa da pastilha em memória, a memória é esvaziada

As regras são verificadas por ordem (R1 a F2), e a primeira cuja condição é verdadeira decide a ação

Em R5m e R5 só uma direção pode ser verdadeira (a melhor), por isso a ordem up, left, down, right não muda o resultado


## **Sistema de Produção**

R1 - danger_ahead e safe_d -> d + memorizar - se o caminho à frente for perigoso, o pacman vai para a primeira direção segura

R2 - ghost_frightened_d(6) e safe_d -> d + memorizar - se houver um fantasma assustado numa direção segura, o pacman vai nessa direção

R3a - dot_d(2) e moving_d e safe_d -> d + memorizar - se houver uma pastilha na casa seguinte na direção em que já se move, o pacman continua

R3 - dot_d(2) e safe_d -> d + memorizar - se houver uma pastilha na casa ao lado numa direção segura, o pacman vai nessa direção

R4 - dot_d(10) e safe_d -> d + memorizar - se houver uma pastilha mais longe numa direção segura, o pacman vai nessa direção

R5m - towards_memory_d -> d - se tiver uma pastilha em memória, o pacman vai na direção que o aproxima mais dela

R5 - longest_corridor_d -> d - o pacman vai na direção com o corredor reto mais comprido (empate: para o centro, vertical primeiro)

F1 - não blocked_d e não next_cell_unsafe_d -> d - não há direções seguras: o pacman vai para uma direção onde não morre já neste passo

F2 - não blocked_d -> d - o pacman vai para a primeira direção livre, para nunca ficar parado
