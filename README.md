# DIO Agent Security

Personalização do **DIO Agent** com foco em análise de vulnerabilidades e aprendizado prático em cibersegurança.

Este repositório reúne a documentação do processo de customização, as evidências do desenvolvimento e o espaço destinado ao agente personalizado.

## Objetivo

Desenvolver uma experiência de aprendizado em que o DIO Agent atue como mentor de cibersegurança, orientando o estudante na identificação, compreensão, avaliação e correção de vulnerabilidades.

A proposta é incentivar o raciocínio técnico: investigar hipóteses, analisar evidências, compreender o impacto de uma falha e validar possíveis correções — em vez de apenas apresentar respostas prontas.

## Personalização desenvolvida

A principal funcionalidade planejada para este projeto é a skill **`vulnerability-analysis`**, destinada a apoiar análises de segurança em códigos e aplicações.

Entre os princípios da skill estão:

- Conduzir a investigação com perguntas orientadoras e explicações graduais.
- Adaptar a profundidade técnica ao conhecimento do estudante.
- Diferenciar vulnerabilidades confirmadas, hipóteses e recomendações.
- Apresentar evidências, como arquivos e trechos relevantes, sempre que disponíveis.
- Priorizar correções que eliminem a causa da vulnerabilidade.
- Incentivar a validação das soluções em ambientes autorizados e controlados.
- Confirmar o aprendizado ao final da análise.

## Estrutura do repositório

```text
dio-agent-security/
├── README.md
├── evidencias/
│   └── README.md
└── dio-agent/
    └── README.md
```

- **`evidencias/`**: prints e registros visuais das etapas de personalização e testes.
- **`dio-agent/`**: arquivos do DIO Agent personalizado. O conteúdo do agente será adicionado nesta pasta.

## Evidências

Os registros do processo serão organizados em [evidencias/](evidencias/). Cada imagem deve mostrar uma etapa relevante, como a criação da skill, a atualização das instruções do agente ou a execução de testes.

## Projeto-base

Este trabalho utiliza como referência o repositório oficial da DIO:

[Digital Innovation One — DIO Agent](https://github.com/digitalinnovationone/dio-agent)

## Uso responsável

As análises devem ser realizadas somente em códigos, aplicações e ambientes para os quais exista autorização. O objetivo deste projeto é educacional e defensivo.

Antes de publicar arquivos, revise o conteúdo para evitar o envio de senhas, tokens, chaves de API, arquivos `.env`, dados pessoais ou informações internas.

## Status

Repositório de documentação e organização do processo de customização. As evidências e os arquivos do agente serão adicionados conforme o desenvolvimento avançar.
