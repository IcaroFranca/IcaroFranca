<h1 align="center">Ícaro Ferreira França</h1>

<p align="center">
Desenvolvedor full stack júnior em Goiânia. Faço sistemas internos para uma indústria.
<br />
<a href="https://www.linkedin.com/in/icaroferreirafranca">LinkedIn</a> · <a href="#o-caminho-de-um-pedido">O caminho de um pedido</a> · <a href="#o-estoque-de-2026">O estoque de 2026</a> · <a href="#projetos-pessoais">Projetos pessoais</a> · <a href="#ferramentas">Ferramentas</a>
</p>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/caminho.png" />
  <source type="image/webp" srcset="assets/caminho.webp" />
  <img width="100%" src="assets/caminho.gif" alt="Filme curto em pixel art isométrico. Ícaro acompanha um pedido por uma esteira com cinco paradas. No SGC, ele arremessa a planilha, aperta um botão e a prensa a transforma em pedido. No Portal, abre o chamado no tablet e o pedido vira projeto. Na FoccoAPI, digita um comando e espera o ERP responder. No SGQ, puxa a alavanca, a caixa vira uma cadeira e ele confere tudo com uma lupa. No Financeiro, a cadeira sai de caminhão, as barras da DRE sobem e ele comemora" />
</picture>

## O caminho de um pedido

O filme segue um pedido de venda por cinco sistemas em que trabalho, do banco de dados à tela. Na vida real, nem todo pedido passa por todas as paradas. Os repositórios são privados, e todos têm testes automatizados e CI/CD no GitHub Actions.

### 1. SGC: a proposta vira pedido

O vendedor monta a proposta, o cliente confirma por um link e o pedido passa por uma análise antes de entrar no ERP. O SGC substitui a planilha de pedidos e, aos poucos, o CRM externo.

**Minha parte:** desenvolvo em dupla. São 993 commits e 141 PRs meus.<br />
`React` `TypeScript` `Node.js` `Express` `Supabase` `MapLibre` `PWA`

### 2. Portal de Chamados: o item especial vira um chamado

Quando o pedido tem um item fora do catálogo, o SGC abre um chamado para o PCP fazer o projeto. O Portal cuida desse atendimento entre departamentos, com templates por área, SLA em dias úteis e conversa dentro do chamado.

**Minha parte:** sou o principal autor, com 426 commits e 297 PRs.<br />
`React` `TypeScript` `Supabase` `Docker` `SSO`

### 3. FoccoAPI: os sistemas consultam o ERP

O ERP usa Oracle, e nenhum navegador acessa esse banco diretamente. SGC, SGQ e Financeiro consultam clientes, itens, preços, notas e títulos pela FoccoAPI.

**Minha parte:** desenvolvo endpoints para o SGC e o Financeiro. São 31 commits e 53 PRs meus.<br />
`TypeScript` `REST` `Oracle`

### 4. SGQ: a qualidade fica registrada

Reúne não conformidades, manutenções, documentos e auditorias. O registro de uma manutenção já traz o cliente, a venda e os itens que estão no ERP.

**Minha parte:** sou o autor, com 95 commits e 49 PRs.<br />
`React` `Node.js` `Express` `SQLite` `SSO` `RBAC`

### 5. Financeiro: a venda chega à DRE

Lê os lançamentos do ERP, monta a DRE e o fluxo de caixa, concilia os extratos bancários e mostra de qual título veio cada valor.

**Minha parte:** sou o autor, com 195 commits e 5 PRs.<br />
`React` `TypeScript` `Node.js` `PostgreSQL`

<details>
<summary><strong>Contribuições menores em outros sistemas</strong></summary>

<br />

| Sistema | O que fiz |
|---|---|
| **DASH** | Modo Auditoria, certificação de indicadores financeiros e painel de alertas |
| **PDF** | Integração com o SSO, interface e documentação |
| **SGE** | Deploy por GitHub Actions e ambiente Supabase |
| **CDT** | Correções no frontend |
| **SSO** | Tela que mostra os sistemas liberados para a pessoa |
| **TPM** | Guia de deploy |

</details>

## O estoque de 2026

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/estoque.png" />
  <source type="image/webp" srcset="assets/estoque.webp" />
  <img width="100%" src="assets/estoque.gif" alt="Gráfico em pixel art isométrico. Ícaro empurra um carrinho, e as caixas saltam dele para um palete em cada mês de 2026. Cada caixa vale 25 contribuições. Total de 3.265 contribuições em 2026, 2.683 commits desde 2024 e 591 PRs integrados. Os valores de cada mês estão no texto abaixo" />
</picture>

Cada caixa vale 25 contribuições no GitHub. Foram **3.265 em 2026**, contra 33 no ano anterior.

<details>
<summary><strong>Valores por mês e como contei</strong></summary>

<br />

| Jan | Fev | Mar | Abr | Mai | Jun | Jul | Ago | Set | Out | Nov | Dez |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 22 | 8 | 46 | 6 | 0 | 51 | 108 | 201 | 132 | 427 | 1.113 | 1.151 |

- **Contribuições:** o calendário do GitHub, com repositórios privados.
- **Commits:** 2.683 desde 2024, contados na branch principal de cada repositório: 1.777 na empresa e 906 pessoais.
- **PRs:** 591 integrados de 611 abertos, inclusive os que só levam uma versão para produção.

Dados de 23/12/2026.

</details>

## Projetos pessoais

| Projeto | O que é |
|---|---|
| **[EpiFácil](https://github.com/IcaroFranca/EstudosMedicinais)** | Estatística para estudantes de medicina que não programam. Busca dados do DATASUS e da OMS, roda as análises em R no navegador e explica os resultados com um assistente de IA |
| **[Analisador Musical](https://github.com/IcaroFranca/MusiquinhaIA)** | App local em Python que mede ritmo, seções, energia e letra de uma música para criar clipes sincronizados |
| **[Pilantro](https://icarofranca.github.io/pilantro/)** | Duelos de cartas em pixel art, online e direto no navegador |
| **[IcarusRPG](https://github.com/IcaroFranca/IcarusRPG)** | Plugin de RPG em Java para servidores de Minecraft, com [baús](https://github.com/IcaroFranca/IcarusChests), [fornalhas](https://github.com/IcaroFranca/IcarusFurnaces), [texturas](https://github.com/IcaroFranca/IcarusTexture) e [biomas](https://github.com/IcaroFranca/IcarusBiomes) em repositórios próprios |

<details>
<summary><strong>Primeiros projetos</strong></summary>

<br />

| Projeto | O que pratiquei |
|---|---|
| **[React Commerce](https://github.com/IcaroFranca/ProjetoReactCommerce)** | Componentes reutilizáveis, TypeScript, estado e responsividade |
| **[Busca CEP](https://github.com/IcaroFranca/ProjetoBuscaCEP)** | Consumo de API e separação entre models, services e controllers |
| **[Icarus Recipes](https://icarofranca.github.io/ProjetoReceitas)** | Semântica, composição visual, CSS e GitHub Pages |
| **[Currículo HTML](https://github.com/IcaroFranca/ProjetoCurriculoHTML)** | Currículo em HTML compatível com leitura ATS |

</details>

## Ferramentas

<img width="100%" src="assets/ferramentas.svg" alt="Caixas com as tecnologias. Frontend: React, TypeScript, JavaScript, Vite, HTML5 e CSS3. Backend: Node.js, Express, Java e REST. Dados: Supabase, PostgreSQL, SQLite e Oracle. Entrega: Docker, GitHub Actions, Git, SSO com OIDC e testes" />

Também uso `Python` `Tailwind CSS` `shadcn/ui` `MapLibre` `Three.js` `Claude API`

## Formação e contato

**Big Data e Inteligência Artificial** pela PUC Goiás, *magna cum laude*.

Para conversar, me chame no [LinkedIn](https://www.linkedin.com/in/icaroferreirafranca).

<details>
<summary><strong>Como fiz as animações</strong></summary>

<br />

Um [programa em Python](animacao/gerar.py) desenha cada quadro em 282 pixels de largura e amplia três vezes, que é a largura exata do README no GitHub. O filme tem 25 quadros por segundo.

O personagem tem um esqueleto. Cada pé pousa num ponto fixo do chão, e os joelhos e cotovelos se ajustam a partir dos pés e das mãos. Antes de gravar, o programa [confere todos os quadros](animacao/provas.py). Se um pé deslizar, um braço esticar demais ou uma parte do corpo saltar de um quadro para o outro, nada é gravado.

A fumaça vem do efeito "poof" da [pixelfx](https://github.com/patch-gg/pixelfx) (licença MIT). O movimento segue os 12 princípios da animação da Disney:

| Princípio | Onde procurar |
|---|---|
| **Esticar e comprimir** | No SGQ, a caixa amassa e a cadeira nasce achatada, estica e assenta, sempre com o mesmo volume |
| **Antecipação** | Ele abaixa e recua antes de arremessar a planilha. O caminhão dá ré antes de partir |
| **Encenação** | A câmera para em um pavilhão de cada vez, e só a máquina dele funciona |
| **Ação direta e pose a pose** | A atuação parte de poses-chave. A caminhada, a fumaça e as caixas do estoque são calculadas quadro a quadro |
| **Continuidade e sobreposição** | Ao andar, a cabeça acompanha o corpo um quadro depois. O crachá balança com o passo |
| **Aceleração e desaceleração** | Ele sai devagar, freia nas curvas e chega devagar. A câmera e a esteira também aceleram e freiam entre as paradas |
| **Arcos** | A planilha, a cadeira e as moedas voam em curva. No aceno, o braço gira em volta do ombro |
| **Ação secundária** | Enquanto espera a resposta do ERP, ele bate o pé e pisca |
| **Cronometragem** | A prensa desce em um instante e sobe devagar. No estoque, as caixas de março saem uma a uma, e as de dezembro jorram, duas por quadro |
| **Exagero** | Na inspeção do SGQ, a lupa mostra um olho enorme |
| **Desenho sólido** | Tudo tem volume isométrico, com uma única luz vindo da esquerda. Ao virar de lado, ele sempre passa pela posição de frente |
| **Apelo** | Cada parada tem cor, máquina e gesto próprios |

</details>
