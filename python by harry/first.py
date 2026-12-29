import pyjokes
joke = pyjokes.get_joke()
print(joke)
# import math
# import random
# import sys
# import pygame

# WIDTH, HEIGHT = 800, 520
# FPS = 60


# def make_glow(radius: int, color: tuple[int, int, int]) -> pygame.Surface:
#   size = radius * 2
#   surf = pygame.Surface((size, size), pygame.SRCALPHA)
#   for r in range(radius, 0, -2):
#     alpha = int(110 * (1 - r / radius) ** 2)
#     pygame.draw.circle(surf, (*color, alpha), (radius, radius), r)
#   return surf


# def make_background() -> pygame.Surface:
#   bg = pygame.Surface((WIDTH, HEIGHT))
#   for y in range(HEIGHT):
#     t = y / HEIGHT
#     r = int(10 + 18 * t)
#     g = int(14 + 20 * t)
#     b = int(32 + 38 * t)
#     pygame.draw.line(bg, (r, g, b), (0, y), (WIDTH, y))
#   return bg


# def main() -> None:
#   pygame.init()
#   screen = pygame.display.set_mode((WIDTH, HEIGHT))
#   pygame.display.set_caption("Neon Drift")
#   clock = pygame.time.Clock()
#   font = pygame.font.SysFont("consolas,dejavusans,arial", 22, bold=True)
#   big_font = pygame.font.SysFont("consolas,dejavusans,arial", 42, bold=True)

#   bg = make_background()
#   world = pygame.Surface((WIDTH, HEIGHT))
#   ship_glow = make_glow(42, (60, 220, 255))
#   orb_glow = make_glow(28, (255, 210, 70))
#   hazard_glow = make_glow(30, (255, 70, 110))

#   stars = [
#       [
#           random.uniform(0, WIDTH),
#           random.uniform(0, HEIGHT),
#           random.uniform(25, 110),
#           random.randint(1, 3),
#       ]
#       for _ in range(75)
#   ]

#   def reset() -> dict:
#     return {
#         "x": WIDTH * 0.5,
#         "y": HEIGHT * 0.65,
#         "vx": 0.0,
#         "vy": 0.0,
#         "angle": -math.pi / 2,
#         "score": 0,
#         "alive": True,
#         "shake": 0.0,
#         "orb": [
#             random.uniform(70, WIDTH - 70),
#             random.uniform(70, HEIGHT - 70),
#         ],
#         "hazards": [],
#         "spawn_timer": 0.6,
#         "particles": [],
#     }

#   state = reset()
#   elapsed = 0.0

#   def burst(
#       x: float, y: float, color: tuple[int, int, int], count: int
#   ) -> None:
#     for _ in range(count):
#       ang = random.uniform(0, math.tau)
#       spd = random.uniform(60, 260)
#       life = random.uniform(0.25, 0.55)
#       state["particles"].append([
#           x,
#           y,
#           math.cos(ang) * spd,
#           math.sin(ang) * spd,
#           life,
#           life,
#           color,
#       ])

#   running = True
#   while running:
#     dt = min(clock.tick(FPS) / 1000.0, 0.05)
#     elapsed += dt

#     for event in pygame.event.get():
#       if event.type == pygame.QUIT:
#         running = False
#       elif event.type == pygame.KEYDOWN:
#         if event.key == pygame.K_ESCAPE:
#           running = False
#         elif event.key == pygame.K_r and not state["alive"]:
#           state = reset()

#     for s in stars:
#       s[1] += s[2] * dt
#       if s[1] > HEIGHT:
#         s[0] = random.uniform(0, WIDTH)
#         s[1] = -4

#     if state["alive"]:
#       keys = pygame.key.get_pressed()
#       ix = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (
#           keys[pygame.K_LEFT] or keys[pygame.K_a]
#       )
#       iy = (keys[pygame.K_DOWN] or keys[pygame.K_s]) - (
#           keys[pygame.K_UP] or keys[pygame.K_w]
#       )
#       length = math.hypot(ix, iy)
#       if length > 0:
#         ix /= length
#         iy /= length
#         state["angle"] = math.atan2(iy, ix)
#         tx = state["x"] - math.cos(state["angle"]) * 16
#         ty = state["y"] - math.sin(state["angle"]) * 16
#         state["particles"].append([
#             tx + random.uniform(-3, 3),
#             ty + random.uniform(-3, 3),
#             -ix * 90 + random.uniform(-25, 25),
#             -iy * 90 + random.uniform(-25, 25),
#             0.22,
#             0.22,
#             (80, 230, 255),
#         ])

#       accel = 1350.0
#       drag = math.exp(-4.2 * dt)
#       state["vx"] = (state["vx"] + ix * accel * dt) * drag
#       state["vy"] = (state["vy"] + iy * accel * dt) * drag
#       state["x"] = max(24, min(WIDTH - 24, state["x"] + state["vx"] * dt))
#       state["y"] = max(24, min(HEIGHT - 24, state["y"] + state["vy"] * dt))

#       ox, oy = state["orb"]
#       if math.hypot(state["x"] - ox, state["y"] - oy) < 28:
#         state["score"] += 1
#         state["shake"] = 4.0
#         burst(ox, oy, (255, 220, 90), 18)
#         state["orb"] = [
#             random.uniform(70, WIDTH - 70),
#             random.uniform(70, HEIGHT - 70),
#         ]

#       state["spawn_timer"] -= dt
#       if state["spawn_timer"] <= 0:
#         state["spawn_timer"] = max(0.38, 1.15 - state["score"] * 0.04)
#         hx = random.uniform(36, WIDTH - 36)
#         spd = random.uniform(135, 220) + state["score"] * 6
#         state["hazards"].append([hx, -24.0, spd, random.uniform(0, math.tau)])

#       for h in state["hazards"][:]:
#         h[1] += h[2] * dt
#         h[3] += 3.2 * dt
#         if math.hypot(state["x"] - h[0], state["y"] - h[1]) < 24:
#           state["alive"] = False
#           state["shake"] = 14.0
#           burst(state["x"], state["y"], (255, 90, 120), 34)
#         elif h[1] > HEIGHT + 30:
#           state["hazards"].remove(h)

#     for p in state["particles"][:]:
#       p[0] += p[2] * dt
#       p[1] += p[3] * dt
#       p[4] -= dt
#       if p[4] <= 0:
#         state["particles"].remove(p)

#     state["shake"] = max(0.0, state["shake"] - 28.0 * dt)

#     world.blit(bg, (0, 0))
#     for x, y, spd, size in stars:
#       shade = min(255, int(110 + spd * 1.2))
#       pygame.draw.circle(world, (shade, shade, 255), (int(x), int(y)), size)

#     for x, y, _, _, life, max_life, color in state["particles"]:
#       r = max(1, int(5 * (life / max_life)))
#       pygame.draw.circle(world, color, (int(x), int(y)), r)

#     ox, oy = state["orb"]
#     pulse = 1.0 + 0.14 * math.sin(elapsed * 6.0)
#     world.blit(
#         orb_glow, (ox - 28, oy - 28), special_flags=pygame.BLEND_RGB_ADD
#     )
#     pygame.draw.circle(
#         world, (255, 220, 90), (int(ox), int(oy)), int(10 * pulse)
#     )
#     pygame.draw.circle(
#         world, (255, 252, 230), (int(ox), int(oy)), int(5 * pulse)
#     )

#     for hx, hy, _, rot in state["hazards"]:
#       world.blit(
#           hazard_glow, (hx - 30, hy - 30), special_flags=pygame.BLEND_RGB_ADD
#       )
#       pts = [
#           (hx + math.cos(rot + i * math.pi / 2) * 14,
#            hy + math.sin(rot + i * math.pi / 2) * 14)
#           for i in range(4)
#       ]
#       pygame.draw.polygon(world, (255, 75, 115), pts)
#       pygame.draw.polygon(world, (255, 210, 220), pts, 2)

#     if state["alive"]:
#       sx, sy, ang = state["x"], state["y"], state["angle"]
#       world.blit(
#           ship_glow, (sx - 42, sy - 42), special_flags=pygame.BLEND_RGB_ADD
#       )
#       nose = (sx + math.cos(ang) * 18, sy + math.sin(ang) * 18)
#       left = (sx + math.cos(ang + 2.45) * 15, sy + math.sin(ang + 2.45) * 15)
#       tail = (sx + math.cos(ang + math.pi) * 7, sy + math.sin(ang + math.pi) * 7)
#       right = (sx + math.cos(ang - 2.45) * 15, sy + math.sin(ang - 2.45) * 15)
#       pygame.draw.polygon(world, (70, 225, 255), [nose, left, tail, right])
#       pygame.draw.polygon(world, (235, 252, 255), [nose, left, tail, right], 2)

#     hud = font.render(f"SCORE  {state['score']}", True, (230, 240, 255))
#     world.blit(hud, (18, 14))

#     if not state["alive"]:
#       over = big_font.render("GAME OVER", True, (255, 110, 140))
#       tip = font.render(
#           "Press R to restart  |  Esc to quit", True, (220, 230, 245)
#       )
#       world.blit(over, over.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 18)))
#       world.blit(tip, tip.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 26)))

#     ox_shake = (
#         int(random.uniform(-state["shake"], state["shake"]))
#         if state["shake"] > 0
#         else 0
#     )
#     oy_shake = (
#         int(random.uniform(-state["shake"], state["shake"]))
#         if state["shake"] > 0
#         else 0
#     )
#     screen.fill((8, 10, 22))
#     screen.blit(world, (ox_shake, oy_shake))
#     pygame.display.flip()

#   pygame.quit()
#   sys.exit()


# if __name__ == "__main__":
#   main()
