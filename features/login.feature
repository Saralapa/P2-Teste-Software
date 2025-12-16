Feature: Acessar Netflix
    As a assinante da plataforma
    I want realizar login com minhas credenciais
    So that eu possa assistir filmes e séries disponíveis na plataforma

Scenario: Login realizado com sucesso
    Given que estou na página inicial de login da Netflix como um usuário não logado
    When tento autenticar com email e senha válidos
    Then devo ir para a página de seleção de perfis
    And devo ter acesso ao catálogo de filmes e séries

Scenario: Tentativa de login com senha incorreta
    Given que estou na página de login da Netflix como um usuário não logado
    When tento autenticar com um email válido e uma senha não válida
    Then devo permanecer na página
    And deve ser exibida uma mensagem de alerta escrito "Senha incorreta."

Scenario Outline: Validação de campos inválidos
    Given que estou na página de login da Netflix como um usuário não logado
    When tento realizar o login com o email <email> e a senha <senha>
    Then devo permanecer na página
    And deve ser exibida a mensagem <mensagem> associada ao campo incorreto

    Examples:
      | email              | senha    | mensagem                                     |
      |                    | senha123 | Informe um email ou número de celular válido |
      | usuario@email.com  |          | A senha deve ter entre 4 e 60 caracteres     |
      | Usuário_sem_arroba | senha123 | Informe um email válido                      |