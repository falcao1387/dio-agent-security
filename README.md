# DIO Agent Security 🔐

Este é meu projeto de personalização do **DIO Agent**, desenvolvido como parte de um desafio da DIO. A proposta é adaptar o agente para me ajudar a estudar cibersegurança, principalmente análise de vulnerabilidades em códigos e aplicações.

Quero usar o projeto para aprender a identificar falhas, entender seus impactos e estudar formas de corrigi-las — acompanhando o raciocínio durante a análise, e não apenas recebendo uma resposta pronta.

## 🎯 O que foi desenvolvido

- Uma skill chamada **`vulnerability-analysis`**, que orienta o agente durante a análise de vulnerabilidades.
- Uma base de conhecimento com fundamentos de segurança da informação, vulnerabilidades comuns e boas práticas.
- Atualizações nas instruções do agente para incluir a nova skill.
- Um exemplo de código com uma consulta SQL insegura e uma versão com medidas de proteção para estudar a diferença.
- Registros visuais das etapas realizadas.

## 🧩 Como organizei o projeto

```text
dio-agent-security/
├── README.md
├── .gitignore
├── dio-agent/
│   ├── AGENTS.md
│   ├── CLAUDE.md
│   ├── README.md
│   ├── agent/
│   │   ├── app.py
│   │   ├── app_segura.py
│   │   ├── persona.md
│   │   └── knowledge/
│   ├── docs/
│   └── skills/
│       └── vulnerability-analysis/
│           ├── SKILL.md
│           └── README.md
└── evidencias/
    └── ...
```

- **[`dio-agent/`](dio-agent/)**: contém o projeto do agente e os arquivos que personalizei.
- **[`evidencias/`](evidencias/)**: reúne prints do processo.
- **[`README.md`](README.md)**: apresenta o objetivo e a organização deste repositório.

## 🔍 Onde encontrar a personalização

- [Instruções do agente](dio-agent/AGENTS.md)
- [Skill de análise de vulnerabilidades](dio-agent/skills/vulnerability-analysis/SKILL.md)
- [Base de conhecimento de segurança](dio-agent/agent/knowledge/security-basics.md)
- [Exemplo de código vulnerável](dio-agent/agent/app.py)
- [Exemplo com correções de segurança](dio-agent/agent/app_segura.py)

Os arquivos `app.py` e `app_segura.py` são exemplos didáticos. O primeiro contém uma implementação intencionalmente insegura para análise; o segundo demonstra medidas de proteção. Eles não devem ser usados como sistema de autenticação pronto para produção.

## 📸 Evidências

Os prints estão na pasta [evidencias](evidencias/). Eles mostram etapas como a criação de arquivos, a execução do Hermes Agent e os testes da nova skill.

## 📚 Projeto-base

Usei como ponto de partida o [repositório oficial DIO Agent](https://github.com/digitalinnovationone/dio-agent). As instruções e funcionalidades originais foram mantidas dentro da pasta `dio-agent/`, junto das alterações que fiz.

## ⚠️ Uso responsável

As análises e testes devem ser realizados somente em códigos, sistemas e ambientes para os quais exista autorização. Antes de publicar alterações, também é importante verificar se não há senhas, tokens, chaves de API, arquivos `.env`, bancos de dados locais ou informações pessoais.

## 📌 Andamento

Este repositório registra a personalização que desenvolvi até aqui. Ainda posso aprimorar a skill, adicionar novos exemplos e ampliar os testes conforme continuar estudando.
