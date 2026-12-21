# SauceDemo E2E Test Automation

Suíte de testes automatizados End-to-End (E2E) desenvolvida para validar os fluxos críticos de compra da plataforma [SauceDemo](https://www.saucedemo.com/), utilizando **Python**, **PyTest**, **Selenium WebDriver** e a arquitetura **Page Object Model (POM)**.

## Objetivo e Escopo

O projeto foi estruturado para simular a proteção da jornada de receita de um e-commerce, cobrindo:
- **In-Scope:** Autenticação (positiva e negativa), ordenação de preços, gestão do carrinho e fluxo completo de checkout com validação financeira.
- **Out-of-Scope:** Testes de carga/performance, segurança, layout responsivo mobile e integração com gateways de pagamento reais.

## Tecnologias Utilizadas

- **Python 3** — Linguagem principal pela sintaxe limpa e ampla adoção em automação de QA.
- **PyTest** — Framework de testes com suporte a *fixtures* e hooks para captura automática de evidências.
- **Selenium WebDriver** — Automação de interface web no Google Chrome com esperas explícitas (`WebDriverWait`).
- **PyTest-HTML** — Geração de relatórios visuais autocontidos com registro de resultados e *screenshots* em caso de falha.

## Cenários Automatizados

| ID | Cenário | Tipo | Critério de Aceite |
| :--- | :--- | :--- | :--- |
| **CT01** | Login com usuário padrão | Positivo | URL contém `/inventory.html` e título `"Products"` visível. |
| **CT02** | Login com usuário bloqueado | Negativo | Permanece na tela de login e exibe a mensagem exata de bloqueio. |
| **CT03** | Ordenação de preços e carrinho | Regra de Negócio | Produtos ordenados do menor para o maior preço e badge do carrinho igual a `"2"`. |
| **CT04** | Checkout completo e validação financeira | E2E / Cálculo | `Total` exibido igual a `round(Item total + Tax, 2)` e mensagem `"Thank you for your order!"`. |

## Estrutura do Projeto

```text
saucedemo-qa-automation/
├── data/
│   └── test_data.py        # Credenciais, URLs e mensagens esperadas
├── pages/
│   ├── base_page.py        # Métodos base e esperas explícitas (WebDriverWait)
│   ├── login_page.py       # Elementos e ações de login
│   ├── inventory_page.py   # Elementos e ações de vitrine/filtro/carrinho
│   └── checkout_page.py    # Elementos e ações de checkout e cálculo
├── tests/
│   ├── test_login.py       # CT01 e CT02
│   └── test_checkout.py    # CT03 e CT04
├── reports/                # Relatório HTML e screenshots de falha
├── conftest.py             # Setup/teardown do WebDriver e hook de screenshot
├── pytest.ini              # Configurações padrão de execução e relatório
└── requirements.txt        # Dependências do projeto