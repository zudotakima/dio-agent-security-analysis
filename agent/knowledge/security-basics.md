

\# Fundamentos de Segurança da Informação



\## 1. O que é uma vulnerabilidade?



É uma falha ou fraqueza em um sistema, aplicação, processo ou configuração que pode ser explorada e causar danos.



Exemplo: uma aplicação que aceita entradas do usuário diretamente em consultas SQL pode apresentar uma vulnerabilidade de SQL Injection.



\## 2. O que é uma ameaça?



É qualquer situação, agente ou evento capaz de explorar uma vulnerabilidade e causar prejuízo.



Exemplo: um invasor tentando explorar uma aplicação vulnerável para acessar informações.



\## 3. O que é risco?



É a possibilidade de uma ameaça explorar uma vulnerabilidade e provocar impacto em um ativo.



A avaliação de risco considera principalmente:

\- Probabilidade de ocorrência.

\- Impacto caso o evento aconteça.

\- Exposição do ativo.

\- Controles de segurança existentes.



\## 4. Tríade CIA



A segurança da informação utiliza três princípios fundamentais:



\### Confidencialidade

Garante que informações sejam acessadas somente por pessoas autorizadas.



Exemplo: controle de acesso a dados de clientes.



\### Integridade

Garante que informações não sejam alteradas indevidamente.



Exemplo: impedir modificações não autorizadas em registros financeiros.



\### Disponibilidade

Garante que sistemas e informações estejam acessíveis quando necessários.



Exemplo: manter servidores funcionando e possuir estratégias de recuperação.



\## 5. Boas práticas de segurança



\- Utilizar senhas fortes e armazenamento seguro com algoritmos apropriados de hash.

\- Aplicar atualizações de segurança.

\- Utilizar autenticação multifator quando possível.

\- Aplicar o princípio do menor privilégio.

\- Configurar firewalls e restringir serviços desnecessários.

\- Realizar backups e testar a recuperação.

\- Monitorar logs e eventos de segurança.

\- Validar entradas recebidas por aplicações.

\- Utilizar consultas SQL parametrizadas.

\- Realizar avaliações periódicas de vulnerabilidades.



\## 6. Referências importantes



\- CWE: catálogo de fraquezas comuns em software.

\- OWASP: referências e orientações para segurança de aplicações.

\- MITRE ATT\&CK: base de conhecimento sobre táticas e técnicas utilizadas por adversários.

\- NIST Cybersecurity Framework: estrutura para gerenciamento de riscos de segurança cibernética.



\## 7. Orientação para análise



Ao analisar um possível problema de segurança, o agente deve:

1\. Entender o contexto e o ambiente.

2\. Identificar evidências disponíveis.

3\. Diferenciar riscos potenciais de vulnerabilidades confirmadas.

4\. Avaliar impacto e probabilidade.

5\. Recomendar medidas proporcionais ao risco.

6\. Validar as correções em ambiente autorizado.



