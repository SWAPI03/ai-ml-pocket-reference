"""Rank ladder: how XP is earned, and the rank titles shown in the app.

XP comes from progress the app can see:
  LEARN_XP for each card marked as learned
  DRILL_XP for each fill-the-gap or spot-the-mistake drill solved

Each rank: r = rank letter, xp = XP needed, t = title, jp = Japanese title,
line = one-line description, color = badge colour.
"""

LEARN_XP = 10
DRILL_XP = 15

RANKS = [
    dict(r='F', xp=0, t='Data Wanderer', jp='データの旅人',
         line='Every journey starts with one card.', color='#8a93b8'),
    dict(r='E', xp=50, t='Feature Apprentice', jp='特徴量の見習い',
         line='You are collecting the basics.', color='#7ee081'),
    dict(r='D', xp=150, t='Gradient Walker', jp='勾配を歩む者',
         line='Step by step, your loss is going down.', color='#4fc1c6'),
    dict(r='C', xp=350, t='Epoch Knight', jp='エポックの騎士',
         line='Many rounds of training. The fundamentals hold.', color='#67b7ff'),
    dict(r='B', xp=650, t='Tensor Samurai', jp='テンソルの侍',
         line='Sharp, fast and ready for the interview.', color='#9d8cff'),
    dict(r='A', xp=1050, t='Attention Sage', jp='注意機構の賢者',
         line='You focus on what matters and ignore the noise.', color='#ff9e6b'),
    dict(r='S', xp=1550, t='Neural Shogun', jp='ニューラル将軍',
         line='You command the whole field.', color='#f7e463'),
    dict(r='SS', xp=2150, t='Latent Space Master', jp='潜在空間の達人',
         line='You see the hidden structure behind every problem.', color='#ff8fc7'),
    dict(r='SSS', xp=2800, t='The Singularity', jp='特異点',
         line='Nothing left to learn here. Go and build.', color='#fff3a8'),
]
