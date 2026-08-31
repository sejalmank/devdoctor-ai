const score = Number("{{ health_score }}");

const circle = document.querySelector(".ring-progress");

if(circle){

    const radius = 90;

    const circumference = 2 * Math.PI * radius;

    const offset = circumference - (score / 100) * circumference;

    circle.style.strokeDashoffset = offset;
}

// =============================
// Health Score Circular Gauge
// =============================

const gauge = document.querySelector(".health-gauge");

if (gauge) {

    const score = Number(gauge.dataset.score);

    const circle = document.querySelector(".ring-progress");

    const radius = 90;
    const circumference = 2 * Math.PI * radius;

    circle.style.strokeDasharray = circumference;

    const offset = circumference - (score / 100) * circumference;

    circle.style.strokeDashoffset = offset;
}


// =============================
// Architecture Score Bar
// =============================

const architectureFill = document.querySelector(".score-fill");

if (architectureFill) {

    architectureFill.style.width =
        architectureFill.dataset.score + "%";

}

// ===============================
// Floating Hero Health Card
// ===============================

const heroHealth = document.querySelector(".hero-health");

if(heroHealth){

    let angle = 0;

    setInterval(()=>{

        angle += 0.03;

        heroHealth.style.transform =
        `translateY(${Math.sin(angle)*6}px)`;

    },30);

}

// ===============================
// Dashboard Card Mouse Glow
// ===============================

document.querySelectorAll(".dash-card").forEach(card=>{

    card.addEventListener("mousemove",(e)=>{

        const rect = card.getBoundingClientRect();

        const x = e.clientX - rect.left;

        const y = e.clientY - rect.top;

        card.style.background =
        `radial-gradient(circle at ${x}px ${y}px,
        rgba(124,58,237,.18),
        rgba(18,24,42,.75) 65%)`;

    });

    card.addEventListener("mouseleave",()=>{

        card.style.background =
        "rgba(18,24,42,.75)";

    });

});

// ===============================
// Stats Counter
// ===============================

document.querySelectorAll(".stat-card h3").forEach(counter=>{

    const target = Number(counter.innerText);

    if(isNaN(target)) return;

    let current = 0;

    const speed = Math.max(10,target/80);

    const update=()=>{

        current += speed;

        if(current>=target){

            counter.innerText=target;

            return;

        }

        counter.innerText=Math.floor(current);

        requestAnimationFrame(update);

    }

    update();

});

// ===============================
// Architecture Cards
// ===============================

const architectureCards =
document.querySelectorAll(".architecture-card");

const architectureObserver =
new IntersectionObserver(entries=>{

    entries.forEach(entry=>{

        if(entry.isIntersecting){

            entry.target.style.opacity=1;

            entry.target.style.transform="translateY(0)";

        }

    });

},{threshold:.2});

architectureCards.forEach((card,index)=>{

    card.style.opacity=0;

    card.style.transform="translateY(40px)";

    card.style.transition=`.5s ${index*.08}s`;

    architectureObserver.observe(card);

});

// ===============================
// Ripple Effect
// ===============================

document.querySelectorAll(".primary-btn,.secondary-btn")
.forEach(button=>{

button.addEventListener("click",function(e){

const circle=document.createElement("span");

const rect=this.getBoundingClientRect();

const size=Math.max(rect.width,rect.height);

circle.style.width=size+"px";

circle.style.height=size+"px";

circle.style.left=(e.clientX-rect.left-size/2)+"px";

circle.style.top=(e.clientY-rect.top-size/2)+"px";

circle.className="ripple";

this.appendChild(circle);

setTimeout(()=>{

circle.remove();

},600);

});

});

// ===============================
// Scroll Reveal
// ===============================

const reveal=document.querySelectorAll(

".stat-card,.dash-card,.gauge-card,.architecture-card"

);

const observer=new IntersectionObserver(entries=>{

entries.forEach(entry=>{

if(entry.isIntersecting){

entry.target.classList.add("show");

}

});

},{threshold:.15});

reveal.forEach(el=>{

el.classList.add("hidden");

observer.observe(el);

});

// ===============================
// Recommended Structure
// ===============================

const structures = {

    django: [
        "📁 Project",
        "├── manage.py",
        "├── requirements.txt",
        "├── README.md",
        "├── project/",
        "├── app/",
        "├── templates/",
        "├── static/",
        "└── media/"
    ],

    flask: [
        "📁 Project",
        "├── app.py",
        "├── requirements.txt",
        "├── README.md",
        "├── templates/",
        "├── static/",
        "├── models.py",
        "└── routes.py"
    ],

    fastapi: [
        "📁 Project",
        "├── main.py",
        "├── requirements.txt",
        "├── README.md",
        "├── app/",
        "├── routers/",
        "├── models/",
        "└── schemas/"
    ]

};

const frameworkSelect = document.getElementById("frameworkSelect");
const recommendedTree = document.getElementById("recommendedTree");

if (frameworkSelect && recommendedTree) {

    function updateStructure() {

        const framework = frameworkSelect.value;

        recommendedTree.innerHTML = "";

        structures[framework].forEach(item => {

            const div = document.createElement("div");
            div.className = "tree-file";
            div.textContent = item;

            recommendedTree.appendChild(div);

        });

    }

    updateStructure();

    frameworkSelect.addEventListener("change", updateStructure);

}