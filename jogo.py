import pygame
import random
import sys

# Inicializar Pygame
pygame.init()

# Configurações da tela
LARGURA = 800
ALTURA = 400
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Jogo do Dinossauro")
RELOGIO = pygame.time.Clock()
FPS = 60

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
CINZA = (200, 200, 200)

# Fonte
FONTE = pygame.font.Font(None, 36)
FONTE_GRANDE = pygame.font.Font(None, 72)


class Dinossauro(pygame.sprite.Sprite):
    """Classe para o dinossauro do jogador"""
    
    def __init__(self, x, y):
        super().__init__()
        # Tentar carregar imagem, senão usar retângulo padrão
        try:
            self.image = pygame.image.load("dino.png")
            self.image = pygame.transform.scale(self.image, (50, 50))
        except:
            self.image = pygame.Surface((30, 50))
            self.image.fill(PRETO)
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # Física
        self.velocidade_y = 0
        self.gravidade = 0.6
        self.pulou = False
        self.forca_pulo = -15
        self.chao_y = y
        
    def pular(self):
        """Fazer o dinossauro pular"""
        if not self.pulou:
            self.velocidade_y = self.forca_pulo
            self.pulou = True
    
    def atualizar(self):
        """Atualizar posição do dinossauro"""
        # Aplicar gravidade
        self.velocidade_y += self.gravidade
        self.rect.y += self.velocidade_y
        
        # Verificar se está no chão
        if self.rect.y >= self.chao_y:
            self.rect.y = self.chao_y
            self.velocidade_y = 0
            self.pulou = False
    
    def desenhar(self, superficie):
        """Desenhar o dinossauro"""
        superficie.blit(self.image, self.rect)


class Obstaculo(pygame.sprite.Sprite):
    """Classe para os obstáculos (cactos)"""
    
    def __init__(self, x, y, velocidade):
        super().__init__()
        # Tentar carregar imagem, senão usar retângulo padrão
        try:
            self.image = pygame.image.load("obstaculo.png")
            self.image = pygame.transform.scale(self.image, (30, 50))
        except:
            self.image = pygame.Surface((20, 40))
            self.image.fill(PRETO)
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.velocidade = velocidade
    
    def atualizar(self):
        """Atualizar posição do obstáculo"""
        self.rect.x -= self.velocidade
    
    def desenhar(self, superficie):
        """Desenhar o obstáculo"""
        superficie.blit(self.image, self.rect)


class Jogo:
    """Classe principal do jogo"""
    
    def __init__(self):
        self.running = True
        self.game_over = False
        self.pontuacao = 0
        self.velocidade_base = 5
        self.velocidade_obstaculos = self.velocidade_base
        
        # Criar dinossauro
        self.dinossauro = Dinossauro(50, ALTURA - 100)
        
        # Lista de obstáculos
        self.obstaculos = []
        
        # Spawn de obstáculos
        self.contador_spawn = 0
        self.intervalo_spawn = 120  # Frames entre spawns
        
        # Posição da linha do chão
        self.chao_y = ALTURA - 50
    
    def processar_eventos(self):
        """Processar eventos do teclado"""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.running = False
                sys.exit()
            
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    if not self.game_over:
                        self.dinossauro.pular()
                    else:
                        # Reiniciar jogo
                        self.__init__()
    
    def spaw_obstaculo(self):
        """Criar novo obstáculo"""
        self.contador_spawn += 1
        
        if self.contador_spawn >= self.intervalo_spawn:
            novo_obstaculo = Obstaculo(LARGURA, ALTURA - 90, self.velocidade_obstaculos)
            self.obstaculos.append(novo_obstaculo)
            self.contador_spawn = 0
            
            # Aumentar dificuldade (reduzir intervalo)
            if self.intervalo_spawn > 60:
                self.intervalo_spawn -= 1
    
    def verificar_colisoes(self):
        """Verificar colisões entre dinossauro e obstáculos"""
        for obstaculo in self.obstaculos:
            if self.dinossauro.rect.colliderect(obstaculo.rect):
                self.game_over = True
    
    def atualizar(self):
        """Atualizar lógica do jogo"""
        if not self.game_over:
            # Atualizar dinossauro
            self.dinossauro.atualizar()
            
            # Spaw de obstáculos
            self.spaw_obstaculo()
            
            # Atualizar obstáculos
            for obstaculo in self.obstaculos:
                obstaculo.atualizar()
                
                # Remover obstáculos que saíram da tela
                if obstaculo.rect.x < -50:
                    self.obstaculos.remove(obstaculo)
                    self.pontuacao += 1
                    
                    # Aumentar velocidade conforme pontuação
                    self.velocidade_obstaculos = self.velocidade_base + (self.pontuacao * 0.1)
            
            # Verificar colisões
            self.verificar_colisoes()
    
    def desenhar(self):
        """Desenhar elementos da tela"""
        TELA.fill(BRANCO)
        
        # Desenhar linha do chão
        pygame.draw.line(TELA, PRETO, (0, self.chao_y), (LARGURA, self.chao_y), 2)
        
        # Desenhar dinossauro
        self.dinossauro.desenhar(TELA)
        
        # Desenhar obstáculos
        for obstaculo in self.obstaculos:
            obstaculo.desenhar(TELA)
        
        # Desenhar pontuação
        texto_pontuacao = FONTE.render(f"Pontos: {self.pontuacao}", True, PRETO)
        TELA.blit(texto_pontuacao, (10, 10))
        
        # Desenhar velocidade
        velocidade_display = int(self.velocidade_obstaculos)
        texto_velocidade = FONTE.render(f"Velocidade: {velocidade_display}", True, PRETO)
        TELA.blit(texto_velocidade, (LARGURA - 250, 10))
        
        # Desenhar Game Over
        if self.game_over:
            texto_game_over = FONTE_GRANDE.render("GAME OVER", True, PRETO)
            texto_restart = FONTE.render("Pressione ESPAÇO para reiniciar", True, PRETO)
            
            rect_game_over = texto_game_over.get_rect(center=(LARGURA // 2, ALTURA // 2 - 50))
            rect_restart = texto_restart.get_rect(center=(LARGURA // 2, ALTURA // 2 + 50))
            
            TELA.blit(texto_game_over, rect_game_over)
            TELA.blit(texto_restart, rect_restart)
        
        pygame.display.flip()
    
    def executar(self):
        """Loop principal do jogo"""
        while self.running:
            self.processar_eventos()
            self.atualizar()
            self.desenhar()
            RELOGIO.tick(FPS)
        
        pygame.quit()


if __name__ == "__main__":
    jogo = Jogo()
    jogo.executar()
