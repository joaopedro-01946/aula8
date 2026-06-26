#1
import re

def tokenizar_mensagem(texto: str) -> list:
    # Garante o texto em minúsculas e usa regex para isolar apenas as palavras
    tokens = re.findall(r'\b\w+\b', texto.lower())
    return tokens

# Exemplo de uso
mensagem = "O cliente entrou em contato para saber sobre o envio do produto."
print(tokenizar_mensagem(mensagem))

#2
from collections import Counter

def contar_frequencia(texto: str) -> dict:
    palavras = texto.lower().split()
    return dict(Counter(palavras))

# Exemplo de uso
avaliacao = "excelente produto excelente atendimento entrega rápida e produto de qualidade"
print(contar_frequencia(avaliacao))

#3
def verificar_critico(mensagem: str) -> str:
    gatilhos = ["ruim", "péssimo", "erro", "falha", "defeito"]
    # Verifica de forma eficiente se qualquer gatilho está presente no texto
    if any(gatilho in mensagem.lower() for gatilho in gatilhos):
        return "Prioridade Alta"
    return "Prioridade Normal"

# Exemplo de uso
print(verificar_critico("O sistema apresentou um ERRO ao processar o pagamento."))

#4
def remover_stopwords(texto: str) -> list:
    stopwords = ["o", "a", "os", "as", "de", "do", "da", "para", "com", "foi", "em", "um", "uma"]
    palavras = texto.lower().split()
    # Mantém na lista apenas as palavras que NÃO são stopwords
    filtrado = [p for p in palavras if p not in stopwords]
    return filtrado

# Exemplo de uso
print(remover_stopwords("O produto foi enviado para a casa do cliente com rapidez"))

#5
def classificar_sentimento(comentario: str) -> str:
    comentario_limpo = comentario.lower()
    positivas = ["ótimo", "bom", "excelente", "amei", "perfeito"]
    negativas = ["ruim", "insatisfeito", "lento", "odiei", "péssimo"]
    
    score_pos = sum(1 for p in positivas if p in comentario_limpo)
    score_neg = sum(1 for p in negativas if p in comentario_limpo)
    
    if score_pos > score_neg:
        return "Positivo"
    elif score_neg > score_pos:
        return "Negativo"
    return "Neutro"

# Exemplo de uso
print(classificar_sentimento("O produto é ótimo, mas o atendimento foi lento."))

#6
def rotear_atendimento(frase: str) -> str:
    frase_alvo = frase.lower()
    
    if "cancelar" in frase_alvo or "cancelamento" in frase_alvo:
        return "Roteado para: Retenção"
    elif "erro" in frase_alvo or "bug" in frase_alvo or "falha" in frase_alvo:
        return "Roteado para: Suporte Técnico"
    elif "pagamento" in frase_alvo or "boleto" in frase_alvo or "cartão" in frase_alvo:
        return "Roteado para: Financeiro"
    else:
        return "Roteado para: Atendimento Geral"

# Exemplo de uso
print(rotear_atendimento("Não consigo pagar meu boleto do mês."))

#7
from collections import Counter

def top_reclamacoes(texto_feedbacks: str, top_n: int = 3) -> list:
    stopwords = ["o", "a", "do", "da", "de", "esse", "toda", "muito", "além", "está", "e"]
    # Remove pontuação básica ao separar as palavras
    palavras = [p.strip(".,!?") for p in texto_feedbacks.lower().split()]
    filtradas = [p for p in palavras if p not in stopwords and p != ""]
    
    return Counter(filtradas).most_common(top_n)

# Exemplo de uso
reclamacoes = "O aplicativo fecha sozinho toda hora. Esse erro de fechar sozinho incomoda muito."
print(top_reclamacoes(reclamacoes, top_n=2))

#8
def classificar_categoria(mensagem: str) -> str:
    mensagem_alvo = mensagem.lower()
    chaves_suporte = ["senha", "login", "sistema", "computador", "acesso", "bug"]
    chaves_financeiro = ["faturamento", "nota fiscal", "pagamento", "preço", "cobrança", "boleto"]
    
    if any(c in mensagem_alvo for c in chaves_suporte):
        return "Suporte Técnico"
    elif any(c in mensagem_alvo for c in chaves_financeiro):
        return "Financeiro"
    return "Outros / Não Identificado"

# Exemplo de uso
print(classificar_categoria("Esqueci minha senha de acesso."))

#9
import string

def normalizar_texto(texto_bruto: str) -> str:
    # Transforma em minúsculas
    texto_minusculo = texto_bruto.lower()
    # Remove pontuações de forma performática
    texto_limpo = texto_minusculo.translate(str.maketrans('', '', string.punctuation))
    return texto_limpo

# Exemplo de uso
print(normalizar_texto("Olá! O produto chegou antes do prazo, porém... veio com defeito?!"))

#10
def pipeline_analise_satisfacao(feedback: str) -> str:
    # 1. Definição do léxico de termos base
    positivas = ["satisfeito", "bom", "adorei", "rápido", "recomendo", "perfeito"]
    negativas = ["insatisfeito", "ruim", "demorou", "quebrado", "defeito", "péssimo"]
    
    # 2. Normalização e Limpeza
    texto_limpo = feedback.lower().replace(",", "").replace(".", "").replace("!", "")
    
    # 3. Tokenização
    tokens = texto_limpo.split()
    
    # 4. Processamento Condicional / Cálculo do Score
    score = 0
    for termo in tokens:
        if termo in positivas:
            score += 1
        elif termo in negativas:
            score -= 1
            
    # 5. Output de Classificação
    if score > 0:
        return f"Resultado: Cliente Satisfeito (Score: {score})"
    elif score < 0:
        return f"Resultado: Cliente Insatisfeito (Score: {score})"
    return f"Resultado: Neutro / Inconclusivo (Score: {score})"

# Exemplo de uso
avaliacao = "Estou muito satisfeito com o produto, o envio foi muito rápido!"
print(pipeline_analise_satisfacao(avaliacao))