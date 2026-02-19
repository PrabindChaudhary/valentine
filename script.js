// Canvas setup for falling flowers
const canvas = document.getElementById('flowerCanvas');
const ctx = canvas.getContext('2d');
let width, height;
let particles = [];

function initCanvas() {
    width = window.innerWidth;
    height = window.innerHeight;
    canvas.width = width;
    canvas.height = height;
}
initCanvas();

// Flower particle class
class FlowerPetal {
    constructor() {
        this.reset();
    }
    
    reset() {
        this.x = Math.random() * width;
        this.y = Math.random() * -height;
        this.size = 12 + Math.floor(Math.random() * 20);
        this.speedY = 2 + Math.random() * 4;
        this.speedX = 0.5 - Math.random() * 1;
        this.rotation = Math.random() * 360;
        this.rotateSpeed = (Math.random() - 0.5) * 0.03;
        this.opacity = 0.6 + Math.random() * 0.4;
        const hues = [330, 350, 10, 20, 300, 280];
        this.color = `hsla(${hues[Math.floor(Math.random() * hues.length)]}, 85%, 70%, ${this.opacity})`;
    }
    
    update() {
        this.y += this.speedY;
        this.x += this.speedX;
        this.rotation += this.rotateSpeed;
        
        if (this.y > height + 50) {
            this.reset();
            this.y = -30;
        }
        if (this.x < -50) this.x = width + 20;
        if (this.x > width + 50) this.x = -20;
    }
    
    draw() {
        ctx.save();
        ctx.translate(this.x, this.y);
        ctx.rotate(this.rotation);
        ctx.globalAlpha = this.opacity;
        
        // Center
        ctx.beginPath();
        ctx.arc(0, 0, this.size * 0.3, 0, Math.PI * 2);
        ctx.fillStyle = `hsl(50, 80%, 70%)`;
        ctx.fill();
        
        // Petals
        ctx.fillStyle = this.color;
        for (let i = 0; i < 5; i++) {
            let angle = (i / 5) * Math.PI * 2;
            let px = Math.cos(angle) * this.size * 0.5;
            let py = Math.sin(angle) * this.size * 0.5;
            ctx.beginPath();
            ctx.ellipse(px, py, this.size * 0.3, this.size * 0.2, 0, 0, Math.PI * 2);
            ctx.fill();
        }
        ctx.restore();
    }
}

function initFlowers(count = 45) {
    particles = [];
    for (let i = 0; i < count; i++) {
        let f = new FlowerPetal();
        f.y = Math.random() * height;
        particles.push(f);
    }
}
initFlowers(45);

function animateFlowers() {
    ctx.clearRect(0, 0, width, height);
    for (let p of particles) {
        p.update();
        p.draw();
    }
    requestAnimationFrame(animateFlowers);
}
animateFlowers();

window.addEventListener('resize', () => {
    initCanvas();
    initFlowers(45);
});

// Button logic
const yesBtn = document.getElementById('yesBtn');
const noBtn = document.getElementById('noBtn');
const loveMsg = document.getElementById('loveMessage');

function moveNoButton() {
    const btnRect = noBtn.getBoundingClientRect();
    const maxX = window.innerWidth - btnRect.width - 20;
    const maxY = window.innerHeight - btnRect.height - 20;
    const minX = 10;
    const minY = 10;

    let newX = Math.random() * maxX + minX;
    let newY = Math.random() * maxY + minY;

    noBtn.classList.add('moved');
    noBtn.style.left = newX + 'px';
    noBtn.style.top = newY + 'px';
    
    // Send data to Python backend about button evasion
    fetch('track_evasion.php', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ action: 'no_button_evaded' })
    });
}

// Evasion handlers
noBtn.addEventListener('mouseenter', (e) => {
    e.preventDefault();
    moveNoButton();
});

noBtn.addEventListener('click', (e) => {
    e.preventDefault();
    moveNoButton();
});

noBtn.addEventListener('touchstart', (e) => {
    e.preventDefault();
    moveNoButton();
});

// Yes button logic
yesBtn.addEventListener('click', () => {
    loveMsg.classList.add('show');
    noBtn.style.opacity = '0.3';
    noBtn.disabled = true;
    noBtn.style.pointerEvents = 'none';
    
    // Fetch special message from Python backend
    fetch('get_valentine_message.py', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ choice: 'yes' })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById('pythonMessage').innerHTML = data.message;
    });
});

// Initial position
window.addEventListener('load', function() {
    noBtn.style.position = 'relative';
    noBtn.style.left = 'auto';
    noBtn.style.top = 'auto';
});