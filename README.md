# WeGlow: A Ascensão de Virgínia \PT-BR

**Disciplina:** Introdução à Programação (IP) - CIn/UFPE  

## 👥 Membros da Equipe

* **Beatriz Luna** — ([beatrizmdluna](https://github.com/beatrizmdluna))
* **Gabriel Geller** — ([gabrielgellercalou](https://github.com/gabrielgellercallou))
* **Gabriela Leite** — ([gaabileite](https://github.com/gaabileite))
* **Leonardo Kitner** — ([leonardokitner](https://github.com/leonardokitner))
* **Sâmia Freitas** — ([saamiafreitas](https://github.com/saamiafreitas))
* **Vivian Azevedo** — ([vivianazevedo](https://github.com/vivianazevedo))

---

## 🕹️ Sobre o Jogo

Desenvolvido em Python com a biblioteca Pygame, este é um jogo de plataforma 2D com mecânicas de coletas e combates, inspirado no universo da influenciadora Virginia Fonseca.

---

## 📜 História

Virgínia Fonseca tem um sonho: se tornar a maior magnata da internet. Para isso, ela precisa acumular 1 milhão de seguidores enfrentando rivais, desviando de haters e apostando seus seguidores no famoso Jogo do Tigrinho. O caminho passa por três fases — Rezende, Zé Felipe e Vini Jr — cada uma com seus próprios desafios e recompensas.

---

## 🎯 Objetivo

Controle a Vivíbora e acumule 1 milhão de seguidores para vencer. Colete seguidores, produtos WePink e Stories espalhados pelas fases, derrote Felcas e Haters no caminho e arrisque seus seguidores no Jogo do Tigrinho entre as fases — se tiver coragem.

---

## 🏗️ Arquitetura do Projeto

A estrutura do projeto separa claramente os recursos visuais da lógica do jogo:

```text
📂 Projeto
├──assets
|  ├──backgrounds
|  ├──virginia
|  |  ├──run
|  |  ├──idle
|  |  ├──shooting
|  |  └──jump
|  ├──tiro
|  ├──plataformas
|  ├──inimigos
|  ├──collectables
|  └──sounds
├──classes
|  ├──gameobject.py
|  ├──movable.py
|  ├──player.py
|  ├──enemy.py
|  ├──shot.py
|  ├──camera.py
|  ├──flag.py
|  ├──platform.py
|  └──collectable.py
├──constants.py
├──level.py
├──sounds.py
├──sprites.py
├──spawn.py
├──hud.py
└──main.py
```

---

## 📸 Galeria do Projeto

<img width="1672" height="941" alt="bg_start" src="https://github.com/user-attachments/assets/d0c19d3e-5bfc-42e1-979f-89b01cb86692" />
<img width="1376" height="768" alt="bg_gamewin" src="https://github.com/user-attachments/assets/21eb285d-b22d-4274-aa96-95495b19844d" />
<img width="1376" height="768" alt="bg_gameover" src="https://github.com/user-attachments/assets/8a70cc28-9231-43aa-b965-7a6caf1f51fb" />
<img width="1376" height="768" alt="bg_transicao1" src="https://github.com/user-attachments/assets/da73f0ea-3527-4a18-991a-64ce76f901ea" />
<img width="1376" height="768" alt="bg_transicao2" src="https://github.com/user-attachments/assets/fcd01208-66b3-4f66-b959-149ad37ec281" />

---

## 🛠️ Ferramentas e Bibliotecas Utilizadas

| Ferramenta | Descrição |
|------------|-----------|
| **GitHub** | Repositório do projeto e controle de versão. |
| **Visual Studio Code** | Ambiente de desenvolvimento. |
| **Pygame** | Biblioteca para gerenciamento de gráficos, eventos e o *loop* do jogo. |
| **Piskel** | Criação dos *sprites* pixel art. |
| **Discord/WhatsApp** | Canais de comunicação interna da equipe. |
---

## 📋 Divisão de Trabalho

* **Vivian Azevedo — Front-End 1: Telas & Interface** — Menu principal, HUD (contador de seguidores, vidas e barra de ataque), interface do Jogo do Tigrinho, telas de vitória/derrota com textos personalizados e transições entre fases.

* **Beatriz Luna — Front-End 2: Personagens & Animações** — *Sprite sheet* da protagonista (idle, run, jump, shoot), *sprites* dos inimigos Felca e Hater com animações de derrota, animações de coleta, dano e efeitos de tiro.

* **Sâmia Freitas — Front-End 3: Cenários, Coletáveis & Identidade Visual** — *Backgrounds* das 3 fases (Rezende, Zé Felipe, Vini Jr), design de plataformas, *sprites* dos coletáveis (Seguidores, Produtos WePink, Stories) e guia de estilo visual (paleta e padrão pixel art).

* **Gabriela Leite — Back-End 1: Mecânicas do Jogador** — Movimentação, pulo, gravidade e colisão com plataformas; sistema de tiro e lógica da barra de ataque (efeitos por tipo de Produto WePink); gerenciamento de vidas.

* **Gabriel Geller — Back-End 2: Inimigos & Coletáveis** — IA do Felca (raio de visão, perseguição, roubo de seguidores e vida) e do Hater (perseguição direta); sistema de *spawn* com frequências (50%/30%/20%); efeitos dos coletáveis ao serem pegos e contador por fase.

* **Leonardo Kitner — Back-End 3: Fases, Tigrinho & Game Manager** — *Game loop* e controle de estados; gerenciador de fases (contadores de 25/35/60 coletáveis e transições); condições de vitória (1M de seguidores) e derrota; *score* global.

---

## 📚 Conceitos da Disciplina Utilizados

* **Orientação a Objetos (POO):** Estrutura central do projeto, com hierarquia de classes (`GameObject` → `Movable` → `Player`/`Enemy`/`Shot`; `GameObject` → `Platform`/`Collectable`).
* **Herança:** `Player`, `Enemy` e `Shot` herdam de `Movable`, que herda de `GameObject`, reutilizando lógica de posição, física e colisão.
* **Listas:** Armazenam grupos de inimigos, coletáveis, plataformas e projéteis ativos por fase.
* **Estruturas Condicionais (If/Else):** Gerenciam estados do jogo (Menu, Fase, Tigrinho, Game Over, Vitória) e lógica de colisão e combate.
* **Laços de Repetição (While/For):** Mantêm o *game loop* ativo e iteram sobre grupos de objetos a cada *frame*.
* **Funções e Métodos:** Modularizam movimentação, física, renderização e detecção de colisão.
* **Aleatoriedade:** Controla o *spawn* de coletáveis com frequências definidas (50%/30%/20%) e o resultado das apostas no Jogo do Tigrinho.

---

## 💡 Desafios, Erros e Lições Aprendidas

### Qual foi o maior erro cometido durante o projeto? Como vocês lidaram com ele?

O maior erro foi a falta de integração e comunicação entre os integrantes da equipe. Por estarmos todos passando por um período de adaptação ao primeiro período da faculdade e conciliando diferentes responsabilidades, em alguns momentos a comunicação acabou falhando, o que dificultou o alinhamento das tarefas e o acompanhamento do andamento do projeto. Para resolver essa situação, passamos a utilizar o Discord de forma mais organizada, realizamos reuniões com maior frequência e mantivemos um contato mais constante entre os membros da equipe. Além disso, buscamos apoio dos monitores, mantendo-os informados sobre o progresso do jogo e tirando dúvidas sempre que necessário, o que contribuiu para colocar o projeto novamente no caminho certo.

### Qual foi o maior desafio enfrentado durante o projeto? Como vocês lidaram com ele?

O maior desafio, sem dúvidas, foi evitar o acúmulo de tarefas e manter um ritmo constante de desenvolvimento. Nossa equipe tinha uma proposta bastante criativa, que recebeu muitos elogios da monitoria, o que aumentou ainda mais as expectativas em relação ao resultado final. No entanto, percebemos que boas ideias, por si só, não garantem um bom projeto. Foi necessário que cada integrante assumisse suas responsabilidades e entregasse suas atividades de forma gradual, evitando deixar tudo para os últimos dias. Com mais organização e divisão das tarefas, conseguimos avançar no desenvolvimento sem comprometer a qualidade do jogo.

### Quais as lições aprendidas durante o projeto?

A principal lição aprendida foi que a colaboração é indispensável em projetos de tecnologia. Um trabalho da dimensão deste projeto só se torna possível quando todos os integrantes contribuem de forma equilibrada e mantêm uma comunicação clara e constante. Além dos conhecimentos técnicos adquiridos, aprendemos a importância do planejamento, da organização e do comprometimento individual para que o trabalho em equipe funcione. Essa experiência mostrou que o sucesso de um projeto depende tanto da qualidade da ideia quanto da capacidade do grupo de trabalhar em conjunto para transformá-la em realidade. 

---
---

# WeGlow: Virginia's Rise \EN-US

**Course:** Introduction to Programming (IP) - CIn/UFPE  

## 👥 Team Members

* **Beatriz Luna** — ([beatrizmdluna](https://github.com/beatrizmdluna))
* **Gabriel Geller** — ([gabrielgellercalou](https://github.com/gabrielgellercallou))
* **Gabriela Leite** — ([gaabileite](https://github.com/gaabileite))
* **Leonardo Kitner** — ([leonardokitner](https://github.com/leonardokitner))
* **Sâmia Freitas** — ([saamiafreitas](https://github.com/saamiafreitas))
* **Vivian Azevedo** — ([vivianazevedo](https://github.com/vivianazevedo))

---

## 🕹️ About the Game

Built in Python with the Pygame library, this is a 2D platformer with collection and combat mechanics, inspired by the universe of influencer Virginia Fonseca.

---

## 📜 Story

Virginia Fonseca has a dream: to become the internet's biggest mogul. To do that, she needs to gather 1 million followers by facing rivals, dodging haters, and betting her followers in the famous Tigrinho Game. The path runs through three stages — Rezende, Zé Felipe, and Vini Jr — each with its own challenges and rewards.

---

## 🎯 Objective

Control Vivíbora and gather 1 million followers to win. Collect followers, WePink products, and Stories scattered across the stages, defeat Felcas and Haters along the way, and risk your followers in the Tigrinho Game between stages — if you dare.

---

## 🏗️ Project Architecture

The project structure clearly separates visual assets from game logic:

```text
📂 Project
├──assets
|  ├──backgrounds
|  ├──virginia
|  |  ├──run
|  |  ├──idle
|  |  ├──shooting
|  |  └──jump
|  ├──tiro
|  ├──plataformas
|  ├──inimigos
|  ├──collectables
|  └──sounds
├──classes
|  ├──gameobject.py
|  ├──movable.py
|  ├──player.py
|  ├──enemy.py
|  ├──shot.py
|  ├──camera.py
|  ├──flag.py
|  ├──platform.py
|  └──collectable.py
├──constants.py
├──level.py
├──sounds.py
├──sprites.py
├──spawn.py
├──hud.py
└──main.py
```

---

## 📸 Project Gallery

<img width="1672" height="941" alt="bg_start" src="https://github.com/user-attachments/assets/d0c19d3e-5bfc-42e1-979f-89b01cb86692" />
<img width="1376" height="768" alt="bg_gamewin" src="https://github.com/user-attachments/assets/21eb285d-b22d-4274-aa96-95495b19844d" />
<img width="1376" height="768" alt="bg_gameover" src="https://github.com/user-attachments/assets/8a70cc28-9231-43aa-b965-7a6caf1f51fb" />
<img width="1376" height="768" alt="bg_transicao1" src="https://github.com/user-attachments/assets/da73f0ea-3527-4a18-991a-64ce76f901ea" />
<img width="1376" height="768" alt="bg_transicao2" src="https://github.com/user-attachments/assets/fcd01208-66b3-4f66-b959-149ad37ec281" />

---

## 🛠️ Tools and Libraries Used

| Tool | Description |
|------|-------------|
| **GitHub** | Project repository and version control. |
| **Visual Studio Code** | Development environment. |
| **Pygame** | Library for graphics, event, and game loop management. |
| **Piskel** | Pixel art sprite creation. |
| **Discord/WhatsApp** | Internal team communication channels. |
---

## 📋 Work Division

* **Vivian Azevedo — Front-End 1: Screens & Interface** — Main menu, HUD (follower counter, lives, and attack bar), Tigrinho Game interface, win/lose screens with custom text, and stage transitions.

* **Beatriz Luna — Front-End 2: Characters & Animations** — Protagonist's sprite sheet (idle, run, jump, shoot), Felca and Hater enemy sprites with defeat animations, collection and damage animations, and shot effects.

* **Sâmia Freitas — Front-End 3: Scenery, Collectibles & Visual Identity** — Backgrounds for the 3 stages (Rezende, Zé Felipe, Vini Jr), platform design, collectible sprites (Followers, WePink Products, Stories), and visual style guide (palette and pixel art pattern).

* **Gabriela Leite — Back-End 1: Player Mechanics** — Movement, jumping, gravity, and platform collision; shooting system and attack bar logic (effects per WePink Product type); life management.

* **Gabriel Geller — Back-End 2: Enemies & Collectibles** — Felca AI (vision radius, chase, follower and life theft) and Hater AI (direct chase); spawn system with frequencies (50%/30%/20%); collectible pickup effects and per-stage counter.

* **Leonardo Kitner — Back-End 3: Stages, Tigrinho & Game Manager** — Game loop and state control; stage manager (counters of 25/35/60 collectibles and transitions); win conditions (1M followers) and loss conditions; global score.

---

## 📚 Course Concepts Applied

* **Object-Oriented Programming (OOP):** The project's core structure, with a class hierarchy (`GameObject` → `Movable` → `Player`/`Enemy`/`Shot`; `GameObject` → `Platform`/`Collectable`).
* **Inheritance:** `Player`, `Enemy`, and `Shot` inherit from `Movable`, which inherits from `GameObject`, reusing position, physics, and collision logic.
* **Lists:** Store groups of enemies, collectibles, platforms, and active projectiles per stage.
* **Conditional Structures (If/Else):** Manage game states (Menu, Stage, Tigrinho, Game Over, Victory) and collision/combat logic.
* **Loops (While/For):** Keep the game loop running and iterate over object groups each frame.
* **Functions and Methods:** Modularize movement, physics, rendering, and collision detection.
* **Randomness:** Controls collectible spawning with defined frequencies (50%/30%/20%) and the outcome of bets in the Tigrinho Game.

---

## 💡 Challenges, Mistakes, and Lessons Learned

### What was the biggest mistake made during the project? How did you handle it?

The biggest mistake was the lack of integration and communication among team members. Since we were all going through the adjustment period of our first college semester while juggling different responsibilities, communication sometimes broke down at certain points, which made it harder to align tasks and track the project's progress. To address this, we started using Discord in a more organized way, held meetings more frequently, and kept more constant contact among team members. We also sought support from teaching assistants, keeping them informed about the game's progress and asking questions whenever needed, which helped get the project back on track.

### What was the biggest challenge faced during the project? How did you handle it?

The biggest challenge, without a doubt, was avoiding a buildup of tasks and maintaining a steady development pace. Our team had a very creative concept, which received a lot of praise from the teaching staff, further raising expectations for the final result. However, we realized that good ideas alone don't guarantee a good project. Each member needed to take ownership of their responsibilities and deliver their tasks gradually, avoiding leaving everything for the last few days. With better organization and task division, we managed to move development forward without compromising the game's quality.

### What lessons were learned during the project?

The main lesson learned was that collaboration is essential in technology projects. A project of this scale is only possible when every member contributes in a balanced way and communication stays clear and constant. Beyond the technical knowledge gained, we learned the importance of planning, organization, and individual commitment for teamwork to succeed. This experience showed that a project's success depends as much on the quality of the idea as on the group's ability to work together to turn it into reality.
