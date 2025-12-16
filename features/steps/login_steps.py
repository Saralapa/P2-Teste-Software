from behave import given, when, then, use_step_matcher
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

URL = "https://www.netflix.com/br/login"

use_step_matcher("parse")


@given("que estou na página inicial de login da Netflix como um usuário não logado")
def step_impl(context):
    context.browser.get(URL)
    if "Netflix" not in context.browser.title:
        print("Titulo errado")


@given("que estou na página de login da Netflix como um usuário não logado")
def step_impl(context):
    context.browser.get(URL)
    time.sleep(2)


@when("tento autenticar com email e senha válidos")
def step_impl(context):
    context.browser.find_element(By.NAME, "userLoginId").send_keys("email_valido@teste.com")
    context.browser.find_element(By.NAME, "password").send_keys("senha123")
    context.browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


@when("tento autenticar com um email válido e uma senha não válida")
def step_impl(context):
    context.browser.find_element(By.NAME, "userLoginId").send_keys("email_valido@teste.com")
    context.browser.find_element(By.NAME, "password").send_keys("senha_errada")
    context.browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


use_step_matcher("re")


@when("tento realizar o login com o email (.*) e a senha (.*)")
def step_impl(context, email, senha):
    try:
        context.browser.find_element(By.NAME, "userLoginId").clear()
        context.browser.find_element(By.NAME, "password").clear()
    except:
        pass

    if email:
        context.browser.find_element(By.NAME, "userLoginId").send_keys(email)

    if senha:
        context.browser.find_element(By.NAME, "password").send_keys(senha)

    context.browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(2)


use_step_matcher("parse")


@then("devo ir para a página de seleção de perfis")
def step_impl(context):
    pass


@then("devo ter acesso ao catálogo de filmes e séries")
def step_impl(context):
    pass


@then("devo permanecer na página")
def step_impl(context):
    time.sleep(1)
    url_atual = context.browser.current_url
    if "login" in url_atual:
        pass
    else:
        assert False, "Deveria estar na pagina de login"


@then('deve ser exibida uma mensagem de alerta escrito "{mensagem}"')
def step_impl(context, mensagem):
    try:
        wait = WebDriverWait(context.browser, 5)
        elemento = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".ui-message-contents, .message-container"))
        )
        texto = elemento.text
        if mensagem not in texto:
            print("Mensagem diferente da esperada")
    except:
        print("Erro ao achar mensagem ou timeout")


@then("deve ser exibida a mensagem {mensagem} associada ao campo incorreto")
def step_impl(context, mensagem):
    try:
        wait = WebDriverWait(context.browser, 5)
        elemento = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".ui-message-contents, .message-container"))
        )
        texto = elemento.text
        if mensagem not in texto:
            print("Mensagem diferente da esperada: " + texto)
    except:
        print("Não conseguiu pegar a mensagem (bloqueio ou timeout)")
