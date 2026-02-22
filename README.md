# SubChecker 🔎

![SubChecker Banner](./images/banner.png)

---

## 📌 Sobre

**SubChecker** é uma ferramenta desenvolvida para automação de recon em programas de **Vulnerability Disclosure Program (VDP)** e Bug Bounty.

Ela implementa um fluxo automatizado de descoberta e validação de subdomínios, reduzindo ruído e preparando alvos para etapas posteriores do pipeline ofensivo.

---

## ⚙️ Como Funciona

Fluxo interno:

1. Executa o `subfinder`
2. Salva todos os subdomínios encontrados em um arquivo
3. Lê o arquivo linha por linha
4. Valida cada subdomínio
5. Gera um novo arquivo contendo apenas subdomínios válidos

---

## 🚀 Funcionalidades

- Integração automática com subfinder
- Extração organizada de resultados
- Validação ativa de subdomínios
- Geração de arquivo limpo apenas com hosts válidos
- Ideal para automação em VDP e Bug Bounty
- Pipeline-ready

---

## 🛠️ Requisitos

- Linux (testado no Arch Linux)
- Go instalado
- Subfinder instalado

Instalação do subfinder:

```bash
go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest
```

Verifique:

```bash
subfinder -version
```

---

## 📦 Instalação

```bash
git clone https://github.com/seuusuario/SubChecker.git
cd SubChecker
chmod +x subchecker
```

---

## 🔎 Uso

```bash
./subchecker -d exemplo.com
```

Fluxo executado:

```bash
subfinder -d exemplo.com -o subs.txt
```

Saída gerada:

```
subs.txt           # Todos os subdomínios encontrados
valid_subs.txt     # Apenas subdomínios válidos
```

---

## 🔥 Pipeline Recomendada

```bash
./subchecker -d target.com
httpx -l valid_subs.txt
nuclei -l valid_subs.txt
```

---

## 🎯 Casos de Uso

- VDP Hunting
- Bug Bounty Recon
- Automação de Recon
- Pré-filtragem antes de scanners pesados
- Redução de ruído em targets grandes

---

## 🧠 Arquitetura Simplificada

```
      [ Target Domain ]
              │
              ▼
        [ Subfinder ]
              │
              ▼
           subs.txt
              │
              ▼
[ SubChecker Validation Engine ]
              │
              ▼
         valid_subs.txt
```

---

## ⚠️ Aviso Legal

Esta ferramenta foi desenvolvida para uso ético e ambientes autorizados (VDP, Bug Bounty ou laboratórios próprios).

O uso indevido é de responsabilidade exclusiva do usuário.

---

## 👨‍💻 Autor

Felipe Barbosa(Hanamaru) 
Offensive Security • Recon Automation • Tool Development

---

## ⭐ Contribuição

Pull requests são bem-vindos.  
Sugestões e melhorias são incentivadas.

---

## 🏴 Philosophy

> Automate the noise. Focus on the signal.

