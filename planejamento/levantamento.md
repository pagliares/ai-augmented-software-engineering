# Levantamento do conteúdo existente da disciplina

Situação em 23/12/2026.

O desenho da disciplina está quase pronto: ementa, 5 unidades, 15 módulos, objetivos, avaliação e políticas de uso de IA. Os slides estão prontos, segundo o professor, mas ainda não foram lidos. Do restante do material de aula, existem o texto das primeiras aulas do Módulo 1 e o código do exemplo brownfield. O plano detalhado soma 120h e precisou ser reduzido para 60h.

Foram lidos este repositório e a pasta da disciplina no Google Drive. Os documentos do Drive são citados pelo nome.

## O que já existe

| Item | Neste repositório | No Drive | Situação |
| --- | --- | --- | --- |
| Ementa e plano de ensino | Não há | `Teaching_Plan_AI_Augmented_Software_Engineering`, em português, 2027/01 | Completo, faltam código, datas e regras da Prova Especial e da recuperação |
| Unidades, módulos e lista de aulas | [README](../README.md) | `09_Course_Structure_Modules` | Completo, com duração estimada por aula |
| Objetivos de aprendizagem | 10 objetivos | Os mesmos 10, em `05_Learning_Objectives` | Completo |
| Livro da disciplina | Só o anúncio | `Living_Book/AI_Augmented_Software_Engineering`: seções 1.1 a 1.4, cerca de 7.500 palavras | Iniciado, cobre parte do Módulo 1 |
| Slides e videoaulas | Só dois PDFs sobre o HostelApp | Um vídeo curto de abertura, não assistido neste levantamento | Slides das 78 aulas teóricas prontos no Gamma, segundo o professor. Ainda não lidos |
| Exemplo brownfield, Sparkling Waters | [Código em Spring Boot](../running-examples/sparkling-waters-hostel) | Descrição em `Running_Examples` | Código pronto, sem roteiro de demonstração |
| Exemplo greenfield, BlueVelvet | Só a descrição | `Demo_Ideas` | Só ideias, sem código nem requisitos |
| Avaliação | Não há | Pesos, critérios e marcos do projeto, em `05_SITE_Assessments` | Regras prontas, faltam enunciados e níveis de rubrica |
| Uso de IA e integridade acadêmica | Não há | Política em `SITE_AI_Ethics` e portfólio em `SITE_09` | Completo |

## Dos slides aos capítulos do livro

A ordem e a cobertura dos slides ainda não foram conferidas. A divisão abaixo vem da lista de módulos: um capítulo por módulo, nas mesmas 5 unidades.

| Unidade | Capítulos | Temas | Texto do livro |
| --- | --- | --- | --- |
| 1. Fundamentos | 1 a 3 | Introdução, IA generativa e LLMs, engenharia de prompts e de contexto | Seções 1.1 a 1.4 escritas. Falta apresentar os dois exemplos (aula 1.5) |
| 2. IA no ciclo de vida | 4 a 8 | Requisitos, arquitetura, assistentes de código, verificação, testes | A escrever |
| 3. Colaboração e agentes | 9 a 11 | Colaboração humano–IA, agentes, fluxos agênticos e MCP | A escrever |
| 4. Aplicações e entrega | 12 a 14 | APIs e RAG, modelos locais, DevOps | A escrever |
| 5. Prática responsável | 15 | Segurança, privacidade, propriedade intelectual, ética, futuro | A escrever |

As seções 1.2 a 1.4 do livro usam títulos de uma versão anterior da lista de aulas. Ao receber os slides, é preciso conferir se eles seguem a lista antiga ou a atual.

## A conta das horas

O README planeja 60h de vídeo mais 60h de exercícios. Em uma oferta de 60h, os vídeos sozinhos ocupariam toda a carga. O maior bloco são as demonstrações, que foram reduzidas com a aprovação do professor.

| Bloco | Vídeos no README | Horas no README | Versão de 60h |
| --- | --- | --- | --- |
| Aulas teóricas | 78 | 14,2 | 14,2 |
| Demonstrações greenfield e brownfield | 30 | 43,3 | 15 |
| Apresentação dos exercícios | 30 | 2,5 | Incluída na prática |
| Prática e exercícios dos alunos | | 60 | 15 |
| Projetos | | Sem horas próprias | 11,8 |
| Provas e revisão | | Sem horas próprias | 4 |
| **Total** | **138** | **120** | **60** |

## Divergências entre os documentos

| Tema | O que os documentos dizem | Situação ou sugestão |
| --- | --- | --- |
| Carga horária | README: 120h. `11_Weekly_Workload`: 60h, com 40 a 75 min de vídeo por semana. `07_Course_Statistics`: 120h, com 30h de vídeo. Plano: 120h na Dinâmica 6 e 60h na Dinâmica 7 | Decidido: 60h, conforme o [cronograma](cronograma-60h.md) |
| Semestre | Plano: 2027/01 | Oferta a partir de 2028. Atualizar o plano |
| Modalidade | Plano: EaD assíncrona, com avaliações presenciais | Confirmada a EaD com videoaulas gravadas |
| Público | Plano e README: só Ciência da Computação | Incluir Ciência de Dados. Conferir se o curso oferece os pré-requisitos: orientação a objetos, engenharia de software e Git |
| Bibliografia | Plano: documentação on-line. `Bibliography`: livros | Usar o livro próprio e a documentação on-line |
| Provas e objetivos | A Prova 1 cobre as Unidades I a III, mas a matriz de alinhamento avalia assistentes de código (Unidade II) e agentes (Unidade III) só na Prova 2 | Corrigir a matriz ou redividir as provas |
| Equilíbrio das provas | A Prova 1 cobre 11 módulos e a Prova 2 cobre 4, com o mesmo peso | Em aberto: passar a Unidade III para a Prova 2 |
| Tecnologia do BlueVelvet | As ideias falam em MERN, que usa MongoDB, mas os prompts pedem SQLite | Definir antes das demonstrações |

## O que falta produzir

1. **Livro:** o restante do Módulo 1 e os Módulos 2 a 15.
2. **Roteiros** das aulas teóricas, a partir dos slides.
3. **BlueVelvet:** requisitos, tecnologia e código inicial.
4. **Roteiros das demonstrações** nos dois exemplos.
5. **Enunciados dos exercícios** de cada módulo. Hoje só existem os títulos.
6. **Enunciados dos dois projetos**, com prazos e níveis de rubrica.
7. **Provas.**

## Cuidados com o material atual

- **Sparkling Waters** usa Spring Boot 2.0.0 e Java 8, e tem só um teste vazio por aplicação. Isso ajuda como exemplo de sistema legado, mas exige instruções de ambiente. O código foi lido, não executado.
- **Reservas** são citadas na descrição do sistema, mas não existem no código, que só gerencia hóspedes e acesso. Podem ser uma boa evolução para os alunos implementarem.
- **Código duplicado:** a pasta `Begin` repete as duas aplicações. Convém explicar no README que ela é o ponto de partida, se for essa a intenção.
- **Material de terceiros:** este repositório é público e tem licença MIT. Só deve entrar aqui, ou no livro, conteúdo próprio ou com licença compatível.
- **Páginas repetidas no Drive:** `SITE_03` e `SITE_07` das avaliações têm o mesmo texto, e `SITE_08` repete parte da `SITE_04`.
