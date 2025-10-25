from flask import Flask, render_template_string, send_file
import os

app = Flask(__name__)

HTML_PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>🎉 Happy Birthday Niraj! 🎂</title>
  <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap" rel="stylesheet">
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      background: linear-gradient(135deg, #ff9a9e 0%, #fad0c4 99%, #fad0c4 100%);
      font-family: 'Poppins', sans-serif;
      color: white;
      min-height: 100vh;
      overflow-x: hidden;
      text-align: center;
    }

    .container {
      max-width: 1200px;
      margin: 0 auto;
      padding: 20px;
      position: relative;
      z-index: 2;
    }

    header {
      padding: 40px 20px;
    }

    h1 {
      font-size: 4em;
      margin-bottom: 20px;
      animation: glow 1.5s ease-in-out infinite alternate;
      text-shadow: 3px 3px 6px rgba(0,0,0,0.3);
    }

    .subtitle {
      font-size: 1.5em;
      margin-bottom: 30px;
      animation: fadeIn 2s ease-in-out;
      opacity: 0.9;
    }

    .birthday-person {
      font-size: 2.5em;
      color: #ff007f;
      font-weight: 700;
      margin: 20px 0;
      animation: bounce 2s infinite;
    }

    .cake-container {
      margin: 30px 0;
    }

    .cake {
      font-size: 6em;
      animation: bounce 1.5s infinite alternate;
      display: inline-block;
      cursor: pointer;
      transition: transform 0.3s;
    }

    .cake:hover {
      transform: scale(1.2) rotate(10deg);
    }

    .controls {
      margin: 30px 0;
    }

    button {
      background: linear-gradient(45deg, #ff6b8a, #ff007f);
      border: none;
      border-radius: 25px;
      color: white;
      padding: 15px 30px;
      cursor: pointer;
      font-size: 1.2em;
      font-weight: 600;
      transition: all 0.3s ease;
      margin: 10px;
      box-shadow: 0 4px 15px rgba(255, 107, 138, 0.4);
    }

    button:hover {
      transform: scale(1.1);
      box-shadow: 0 6px 20px rgba(255, 107, 138, 0.6);
    }

    .counter {
      font-size: 1.2em;
      margin: 20px 0;
      background: rgba(255, 255, 255, 0.2);
      padding: 10px 20px;
      border-radius: 20px;
      display: inline-block;
    }

    .wish-section {
      background: rgba(255, 255, 255, 0.1);
      padding: 30px;
      border-radius: 20px;
      margin: 40px auto;
      max-width: 600px;
      backdrop-filter: blur(10px);
    }

    .wish-text {
      font-size: 1.3em;
      line-height: 1.6;
      margin-bottom: 20px;
    }

    .gift-box {
      font-size: 3em;
      cursor: pointer;
      animation: float 3s ease-in-out infinite;
      display: inline-block;
      margin: 20px;
    }

    .message {
      display: none;
      background: rgba(255, 255, 255, 0.9);
      color: #ff6b8a;
      padding: 20px;
      border-radius: 15px;
      margin: 20px auto;
      max-width: 500px;
      font-weight: 600;
    }

    /* Animations */
    @keyframes glow {
      from { 
        text-shadow: 0 0 10px #ff007f, 0 0 20px #ff007f, 0 0 30px #ff007f;
      }
      to { 
        text-shadow: 0 0 20px #ff66b2, 0 0 30px #ff3399, 0 0 40px #ff007f;
      }
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(20px); }
      to { opacity: 1; transform: translateY(0); }
    }

    @keyframes bounce {
      0%, 100% { transform: translateY(0); }
      50% { transform: translateY(-20px); }
    }

    @keyframes float {
      0%, 100% { transform: translateY(0px) rotate(0deg); }
      50% { transform: translateY(-10px) rotate(5deg); }
    }

    /* Balloons */
    .balloon {
      position: absolute;
      bottom: -150px;
      width: 60px;
      height: 80px;
      background-color: #ff6b8a;
      border-radius: 50%;
      animation: floatUp 8s ease-in infinite;
      opacity: 0.8;
      z-index: 1;
    }

    .balloon:before {
      content: "";
      position: absolute;
      bottom: -15px;
      left: 50%;
      width: 3px;
      height: 40px;
      background: #fff;
      transform: translateX(-50%);
    }

    @keyframes floatUp {
      0% { transform: translateY(0) rotate(0deg); }
      100% { transform: translateY(-120vh) rotate(360deg); }
    }

    /* Confetti */
    .confetti {
      position: absolute;
      width: 12px;
      height: 12px;
      background-color: hsl(var(--hue), 100%, 70%);
      top: -10px;
      animation: fall 5s linear infinite;
      z-index: 1;
    }

    @keyframes fall {
      to { transform: translateY(100vh) rotate(720deg); }
    }

    /* Fireworks */
    .firework {
      position: absolute;
      width: 4px;
      height: 4px;
      background: #fff;
      border-radius: 50%;
      animation: explode 1.5s ease-out infinite;
    }

    @keyframes explode {
      0% { transform: translateY(100vh) scale(1); opacity: 1; }
      100% { transform: translateY(var(--y)) translateX(var(--x)) scale(0); opacity: 0; }
    }

    /* Responsive */
    @media (max-width: 768px) {
      h1 { font-size: 2.5em; }
      .birthday-person { font-size: 2em; }
      .cake { font-size: 4em; }
    }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <h1>🎉 Happy Birthday! 🎂</h1>
      <div class="subtitle">It's your special day!</div>
      <div class="birthday-person">Niraj</div>
    </header>

    <div class="cake-container">
      <div class="cake" onclick="makeWish()">🍰</div>
    </div>

    <div class="controls">
      <button onclick="playMusic()">🎵 Play Birthday Music</button>
      <button onclick="showFireworks()">🎆 Launch Fireworks</button>
      <button onclick="addBalloons()">🎈 More Balloons</button>
      <button onclick="shareWish()">💝 Share Your Wish</button>
    </div>

    <div class="counter">
      Clicks: <span id="clickCount">0</span> | Balloons: <span id="balloonCount">20</span>
    </div>

    <div class="wish-section">
      <div class="wish-text">
        "May your birthday be filled with laughter, joy, and wonderful memories. 
        Here's to another year of amazing adventures and happiness! 🥳"
      </div>
      <div class="gift-box" onclick="openGift()">🎁</div>
      <div id="giftMessage" class="message">
        You are amazing! Wishing you all the best today and always! 💫
      </div>
    </div>

    <audio id="birthdaySong" loop>
      <source src="/static/birthday-song.mp3" type="audio/mpeg">
    </audio>
  </div>

  <script>
    let clickCount = 0;
    let balloonCount = 20;
    let isPlaying = false;

    // Initialize balloons and confetti
    function createBalloons(count) {
      const colors = ['#ff6b8a', '#ffd166', '#06d6a0', '#118ab2', '#ef476f', '#9b5de5', '#f15bb5', '#00bbf9'];
      for (let i = 0; i < count; i++) {
        setTimeout(() => {
          let balloon = document.createElement('div');
          balloon.classList.add('balloon');
          balloon.style.left = Math.random() * 100 + 'vw';
          balloon.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
          balloon.style.animationDuration = (6 + Math.random() * 6) + 's';
          balloon.style.animationDelay = (Math.random() * 2) + 's';
          document.body.appendChild(balloon);
        }, i * 100);
      }
    }

    function createConfetti(count) {
      for (let i = 0; i < count; i++) {
        let confetti = document.createElement('div');
        confetti.classList.add('confetti');
        confetti.style.left = Math.random() * 100 + 'vw';
        confetti.style.setProperty('--hue', Math.floor(Math.random() * 360));
        confetti.style.animationDelay = Math.random() * 3 + 's';
        confetti.style.animationDuration = (3 + Math.random() * 4) + 's';
        document.body.appendChild(confetti);
      }
    }

    function createFireworks() {
      for (let i = 0; i < 50; i++) {
        let firework = document.createElement('div');
        firework.classList.add('firework');
        firework.style.left = Math.random() * 100 + 'vw';
        firework.style.setProperty('--x', (Math.random() - 0.5) * 200 + 'px');
        firework.style.setProperty('--y', Math.random() * 100 + 'vh');
        firework.style.animationDelay = Math.random() * 2 + 's';
        firework.style.backgroundColor = `hsl(${Math.random() * 360}, 100%, 60%)`;
        document.body.appendChild(firework);
        
        setTimeout(() => {
          firework.remove();
        }, 1500);
      }
    }

    // Event functions
    function playMusic() {
      const song = document.getElementById('birthdaySong');
      if (isPlaying) {
        song.pause();
        isPlaying = false;
      } else {
        song.play().catch(e => console.log('Audio play failed:', e));
        isPlaying = true;
      }
    }

    function showFireworks() {
      createFireworks();
      updateCounter();
    }

    function addBalloons() {
      createBalloons(10);
      balloonCount += 10;
      document.getElementById('balloonCount').textContent = balloonCount;
      updateCounter();
    }

    function makeWish() {
      alert('🎂 Make a wish! May all your dreams come true! 🌟');
      updateCounter();
    }

    function openGift() {
      const message = document.getElementById('giftMessage');
      message.style.display = 'block';
      message.style.animation = 'fadeIn 1s ease-in';
      updateCounter();
    }

    function shareWish() {
      const wish = prompt("What's your birthday wish? 💫");
      if (wish) {
        alert(`Your wish: "${wish}" ✨\nMay it come true!`);
      }
      updateCounter();
    }

    function updateCounter() {
      clickCount++;
      document.getElementById('clickCount').textContent = clickCount;
    }

    // Initialize
    document.addEventListener('DOMContentLoaded', function() {
      createBalloons(20);
      createConfetti(30);
      
      // Auto-start music (with user interaction)
      setTimeout(() => {
        document.querySelector('button').style.animation = 'pulse 2s infinite';
      }, 2000);
    });

    // Add some interactive background effects
    document.addEventListener('click', function(e) {
      if (e.target.tagName === 'BODY') {
        createConfetti(5);
      }
    });
  </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_PAGE)

@app.route("/static/<path:filename>")
def serve_static(filename):
    # You can add actual static file serving here
    return "Static file", 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000, debug=True)