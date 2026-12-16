
# Fundamentos de Segurança da Informação

Este documento reúne conceitos fundamentais de segurança da informação e segurança de aplicações. Seu objetivo é servir como base de conhecimento para auxiliar o agente na identificação, compreensão, avaliação e correção de vulnerabilidades.

## 1. Fundamentos da Segurança da Informação

A segurança da informação busca proteger dados, sistemas e aplicações contra acessos não autorizados, alterações indevidas, indisponibilidade e outras ameaças.

### Tríade CIA

A tríade CIA representa três princípios fundamentais:

- **Confidencialidade:** garantir que somente pessoas autorizadas tenham acesso às informações.
- **Integridade:** garantir que os dados não sejam modificados indevidamente.
- **Disponibilidade:** garantir que sistemas e informações estejam acessíveis quando necessário.

Uma vulnerabilidade pode comprometer um ou mais desses princípios.

### Conceitos importantes

- **Ativo:** recurso que precisa ser protegido, como dados, servidores ou aplicações.
- **Ameaça:** situação ou agente capaz de causar danos a um ativo.
- **Vulnerabilidade:** fraqueza que pode ser explorada para comprometer um sistema.
- **Exploração:** utilização de uma vulnerabilidade para produzir determinado efeito.
- **Risco:** possibilidade de uma ameaça explorar uma vulnerabilidade e causar impacto.
- **Mitigação:** medida utilizada para reduzir a probabilidade ou o impacto de um risco.

## 2. Vulnerabilidades comuns em aplicações

### SQL Injection (SQLi)

Ocorre quando dados fornecidos pelo usuário são incorporados de maneira insegura a consultas SQL.

**Possíveis impactos:**
- Acesso não autorizado a informações.
- Alteração ou exclusão de registros.
- Contorno de mecanismos de autenticação.

**Prevenção:**
- Utilizar consultas parametrizadas.
- Evitar concatenar entradas do usuário diretamente em consultas SQL.
- Aplicar privilégios mínimos às contas de banco de dados.

### Cross-Site Scripting (XSS)

Ocorre quando uma aplicação permite que conteúdo malicioso seja executado no navegador de outros usuários.

**Possíveis impactos:**
- Manipulação do conteúdo exibido.
- Execução de ações indevidas no contexto da aplicação.
- Exposição de informações acessíveis ao navegador.

**Prevenção:**
- Aplicar codificação de saída adequada ao contexto.
- Tratar entradas não confiáveis corretamente.
- Utilizar políticas de segurança de conteúdo (CSP) como camada adicional de proteção.

### Cross-Site Request Forgery (CSRF)

Ocorre quando um usuário autenticado é induzido a realizar uma ação não desejada em uma aplicação na qual possui uma sessão ativa.

**Possíveis impactos:**
- Alterações não autorizadas em dados.
- Execução de ações utilizando os privilégios da vítima.

**Prevenção:**
- Utilizar tokens anti-CSRF.
- Configurar adequadamente os cookies, incluindo o atributo SameSite.
- Verificar a origem das requisições quando apropriado.

### Path Traversal

Ocorre quando uma aplicação permite que entradas manipuladas acessem arquivos ou diretórios fora dos locais permitidos.

**Possíveis impactos:**
- Leitura de arquivos sensíveis.
- Exposição de configurações e informações internas.

**Prevenção:**
- Validar caminhos fornecidos pelo usuário.
- Restringir o acesso a diretórios autorizados.
- Evitar confiar diretamente em nomes de arquivos recebidos externamente.

### Broken Access Control

Ocorre quando uma aplicação não verifica corretamente se um usuário possui autorização para acessar determinado recurso ou executar uma ação.

**Possíveis impactos:**
- Acesso a informações de outros usuários.
- Alteração de dados sem permissão.
- Execução de operações administrativas indevidas.

**Prevenção:**
- Verificar permissões no servidor.
- Aplicar o princípio do menor privilégio.
- Validar a autorização em cada operação sensível.

### Falhas de autenticação

Ocorrem quando os mecanismos responsáveis por verificar a identidade dos usuários são implementados de maneira insegura.

**Possíveis impactos:**
- Acesso indevido a contas.
- Sequestro de sessões.
- Comprometimento de credenciais.

**Prevenção:**
- Armazenar senhas utilizando algoritmos próprios para hash de senhas, como Argon2id ou bcrypt.
- Implementar controles contra tentativas excessivas de autenticação.
- Utilizar autenticação multifator quando apropriado.
- Proteger sessões e tokens.

## 3. Validação de entradas e tratamento de dados

Toda informação recebida de fontes externas deve ser considerada não confiável até que seja devidamente tratada.

Fontes comuns de entrada incluem:

- Formulários.
- Parâmetros de URL.
- Cabeçalhos HTTP.
- Cookies.
- Arquivos enviados.
- APIs externas.
- Dados recebidos de bancos de dados e outros serviços.

### Validação de entradas

Consiste em verificar se os dados recebidos correspondem ao formato, tipo, tamanho e valores esperados.

### Codificação de saída

Consiste em representar dados de maneira segura antes de exibi-los em determinado contexto, como HTML, JavaScript ou URLs.

**Importante:** validação de entrada e codificação de saída são mecanismos diferentes e complementares.

## 4. Autenticação e autorização

Esses conceitos não devem ser confundidos:

- **Autenticação:** verifica quem é o usuário.
- **Autorização:** determina o que esse usuário pode fazer.

Uma aplicação pode autenticar corretamente um usuário e ainda apresentar falhas de autorização.

## 5. Gerenciamento de informações sensíveis

Credenciais, senhas, tokens, chaves de API e dados pessoais precisam de proteção adequada.

**Boas práticas:**
- Não armazenar senhas em texto puro.
- Não inserir credenciais diretamente no código-fonte.
- Utilizar variáveis de ambiente ou serviços apropriados de gerenciamento de segredos.
- Não expor informações sensíveis em mensagens de erro ou logs.
- Restringir o acesso a informações conforme a necessidade.

## 6. Configuração e dependências

Aplicações também podem apresentar vulnerabilidades devido a configurações inadequadas ou componentes desatualizados.

**Pontos de atenção:**
- Serviços e portas desnecessariamente expostos.
- Permissões excessivas.
- Mensagens de erro que revelam informações internas.
- Configurações padrão inseguras.
- Bibliotecas com vulnerabilidades conhecidas.
- Dependências desatualizadas ou sem manutenção.

**Boas práticas:**
- Manter dependências atualizadas.
- Remover serviços desnecessários.
- Aplicar o princípio do menor privilégio.
- Utilizar configurações seguras por padrão.
- Acompanhar avisos de segurança dos componentes utilizados.

## 7. Avaliação de riscos e severidade

A severidade de uma vulnerabilidade deve considerar seu impacto, as condições necessárias para exploração e o contexto da aplicação.

Uma classificação inicial pode utilizar:

- **Crítica:** comprometimento muito grave, com alto potencial de impacto.
- **Alta:** impacto significativo sobre informações ou funcionalidades importantes.
- **Média:** impacto moderado ou exploração dependente de determinadas condições.
- **Baixa:** impacto limitado.

O CVSS (Common Vulnerability Scoring System) é uma referência utilizada para avaliar a severidade técnica de vulnerabilidades.

A classificação não deve ser feita apenas pelo nome da vulnerabilidade. É necessário considerar as evidências e o contexto.

## 8. Correção e validação de vulnerabilidades

Uma correção eficiente deve eliminar ou reduzir a causa da vulnerabilidade, não apenas esconder seus sintomas.

Durante a correção:

1. Identificar a causa do problema.
2. Compreender como a falha ocorre.
3. Escolher uma medida de correção adequada.
4. Avaliar possíveis efeitos colaterais.
5. Realizar testes em ambiente autorizado e controlado.
6. Verificar se a vulnerabilidade foi corrigida.
7. Avaliar se a alteração introduziu novos problemas.

Uma correção só deve ser considerada validada quando existirem evidências suficientes de que a falha foi eliminada.

## 9. Referências de segurança

As seguintes fontes são referências importantes para aprofundar os conceitos deste documento:

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/
- CWE (Common Weakness Enumeration): https://cwe.mitre.org/
- CVE (Common Vulnerabilities and Exposures): https://www.cve.org/
- CVSS: https://www.first.org/cvss/

## 10. Diretriz geral

A identificação de uma possível vulnerabilidade não significa que ela esteja confirmada.

Toda análise deve ser fundamentada em evidências, considerar o contexto da aplicação e distinguir claramente vulnerabilidades confirmadas, hipóteses e recomendações.

A segurança deve ser avaliada de maneira contínua, considerando prevenção, identificação, correção e validação.
