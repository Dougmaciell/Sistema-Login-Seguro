# Sistema de Autenticação Segura (Python & Bcrypt)

### 📌 Visão Geral do Projeto
Este projeto implementa um sistema de controle de acesso robusto, focado na **Confidencialidade** e na proteção de credenciais contra vazamentos de dados. Diferente de sistemas comuns, ele utiliza hashing adaptativo para garantir que as senhas nunca sejam armazenadas em texto claro.

### 🛠️ Tecnologias e Pilares de Segurança
* **Linguagem**: Python.
* **Banco de Dados**: SQLite (Persistência de dados segura).
* **Criptografia/Hashing**: **Bcrypt** (Algoritmo resistente a ataques de força bruta e Rainbow Tables).
* **Conceito Aplicado**: **Salting** (Adição de valores aleatórios para tornar cada hash único, mesmo para senhas iguais).

### 🔒 Diferenciais Técnicos (Foco em Compliance)
1. **Proteção de Dados (LGPD)**: O sistema está alinhado com boas práticas de privacidade, garantindo que nem mesmo administradores do banco de dados tenham acesso às senhas reais.
2. **Segurança por Design**: Implementação de tratamento de erros para evitar a duplicação de usuários e garantir a integridade do banco.
3. **Eficiência Computacional**: Uso de tipos de dados BLOB para armazenamento otimizado de hashes binários.

### 🚀 Como Executar
1. Instale a dependência necessária:
   `pip install bcrypt`
2. Execute o script principal:
   `python sistema_autenticacao.py`
3. Siga o menu interativo para cadastrar funcionários ou realizar o login.
