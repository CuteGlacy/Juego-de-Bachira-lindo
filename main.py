import random

WIDTH = 800
HEIGHT = 600

player = Actor("player",(400,500))

balon = Actor("balon")

tarjeta_roja = Actor("tarjeta_roja")

#Variables del juego
score = 0
game_over = False

def reset_balon():
  balon.pos = (random.randint(50, WIDTH - 50),0)

def reset_tarjeta_roja():
  tarjeta_roja.pos = (random.randint(50, WIDTH - 50),0)

reset_balon()
reset_tarjeta_roja()

def draw():
  screen.clear
  screen.fill((30,30,40))

  player.draw()
  balon.draw()
  tarjeta_roja.draw()

  screen.draw.text(f"Puntos: {score}",(10, 10), fontsize=40, color="white")

  if game_over:
    screen.draw.text(
      "GAME OVER",
      center=(WIDTH//2, HEIGHT//2),
      fontsize=80,
      color="red"
    )

def update():
  global score, game_over
  if game_over:
    if keyboard.r:
      game_over = False
      reset_balon()
      reset_tarjeta_roja()
      score = 0
    return
  if keyboard.left:
    player.x -= 5
  if keyboard.right:
    player.x += 5

  if player.x < 40:
    player.x = 40
  if player.x > WIDTH -40:
    player.x = WIDTH - 40

  move_balon()
  move_tarjeta_roja()

  check_collision()

def move_balon():
  balon.y += 4
  if balon.y > HEIGHT:
    reset_balon()

def move_tarjeta_roja():
  tarjeta_roja.y += 4
  if tarjeta_roja.y > HEIGHT:
    reset_tarjeta_roja()

def check_collision():
  global score, game_over
  if player.colliderect(balon):
    score += 1
    reset_balon()

  if player.colliderect(tarjeta_roja):
    game_over = True
  
