# Production system v5-fix-view

> Esta versão é a v4.2 com a nova regra de visão: o Pac-Man só vê nas 4 direções em linha reta até à parede. Não vê as casas laterais das junções nem das curvas, e não sabe se uma casa à frente é junção ou curva.

## **O que mudou**

R4s (removida) - usava pellets nas casas laterais, que já não são visíveis. pellet_side_d e towards_side_pellet_d também foram removidas

Corredor perigoso (corridor_ghost_d, alterada) - segue a linha reta na direção d até à parede. Já não para na junção nem olha depois da curva. A fuga pela power pellet mantém-se

Casa seguinte perigosa (next_cell_unsafe_d, alterada) - só vê a casa seguinte e a casa depois dela, na mesma linha. Só é usada pela F1

Direção segura (safe_d, alterada) - não blocked_d e não corridor_ghost_d

## **Sistema de Produção**

R2 - frightened_approaching_d e safe_d -> d

R3s - dot_d(2) e não moving_d e open_length_d ≤ 2 e safe_d -> d

R3a - dot_d(2) e moving_d e safe_d -> d

R3 - dot_d(2) e safe_d -> d

R4 - dot_d(10) e safe_d -> d

R5 - towards_centre_d -> d

F1 - não blocked_d e não next_cell_unsafe_d -> d

F2 - não blocked_d -> d
