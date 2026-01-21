# Jogo do Dinossauro 🦖

Um jogo estilo Chrome Dino criado em Python com Pygame!

## 📋 Descrição

Este é um jogo inspirado no clássico dinossauro do Chrome. Desvie dos obstáculos, acumule pontos e veja sua pontuação aumentar conforme a dificuldade aumenta!

## 🎮 Como Jogar

- **ESPAÇO** - Pular
- **ESC** - Sair
- Desvie dos cactos e acumule o máximo de pontos possível!

## 🚀 Requisitos

- Python 3.7+
- Pygame

## 📦 Instalação

1. Clone este repositório:
```bash
git clone https://github.com/SEU_USUARIO/jogo-dinossauro.git
cd jogo-dinossauro
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## ▶️ Executar o Jogo

```bash
python jogo.py
```

## 🎨 Adicionar Imagens

Para personalizar o jogo com suas próprias imagens:

1. Coloque as imagens na pasta do projeto:
   - `dino.png` - Imagem do dinossauro (50x50 px recomendado)
   - `obstaculo.png` - Imagem do obstáculo/cacto (30x50 px recomendado)

2. Use formato PNG para melhor qualidade com transparência

Se não tiver imagens, o jogo funcionará com shapes geométricos padrão!

## 🎯 Mecânicas do Jogo

- ⚡ Obstáculos ficam mais rápidos conforme você progride
- 📈 Sistema de dificuldade progressiva
- 🎯 Contador de velocidade em tempo real
- 💾 Sistema de pontuação

## 📁 Estrutura do Projeto

```
jogo-dinossauro/
├── jogo.py              # Arquivo principal
├── dino.png             # Imagem do dinossauro (opcional)
├── obstaculo.png        # Imagem do obstáculo (opcional)
├── requirements.txt     # Dependências
├── README.md            # Este arquivo
└── .gitignore          # Arquivos a ignorar no Git
```

## 🔧 Personalizações

Você pode modificar facilmente:

- **Velocidade inicial**: Altere `self.velocidade_base` na classe `Jogo`
- **Tamanho da tela**: Mude `LARGURA` e `ALTURA` no topo do arquivo
- **Cores**: Altere as constantes `BRANCO`, `PRETO`, `CINZA`
- **Dificuldade**: Ajuste `self.intervalo_spawn`

## 📝 Licença

Este projeto está disponível sob a licença MIT.

## 👨‍💻 Autor

Criado com ❤️ em Python

## 🐛 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues e pull requests.

---

**Divirta-se jogando!** 🎮
