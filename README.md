# Ex.06 Restaurant Website
# Date: 23.04.2026
# Name: K.SriSaran Karthik
# Reg No: 212224230275
# AIM:
To develop a static Restaurant website to display the food items and services provided by them.

# DESIGN STEPS:
## Step 1:
Requirement collection.

## Step 2:
Creating the layout using HTML and CSS.

## Step 3:
Updating the sample content.

## Step 4:
Choose the appropriate style and color scheme.

## Step 5:
Validate the layout in various browsers.

## Step 6:
Validate the HTML code.

## Step 7:
Publish the website in the given URL.

# PROGRAM:
## PROGRAM:
```
Index.html

<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Home — Le Pavillon du Futboll</title>
  <link rel="stylesheet" href="styles.css">
  <style>
    /* ── FEATURE STRIP ── */
    .features {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      background: var(--dark3);
      border-top: 1px solid rgba(201,168,76,0.08);
    }
    .feature-item {
      padding: 3.5rem 2.5rem;
      border-right: 1px solid rgba(201,168,76,0.08);
      text-align: center;
      transition: background 0.4s;
    }
    .feature-item:last-child { border-right: none; }
    .feature-item:hover { background: rgba(201,168,76,0.04); }
    .feature-icon {
      font-size: 2.2rem;
      margin-bottom: 1rem;
      display: block;
    }
    .feature-item h3 {
      font-family: var(--font-display);
      font-size: 1.3rem;
      font-weight: 400;
      color: var(--cream);
      margin-bottom: 0.6rem;
    }
    .feature-item p {
      font-size: 0.7rem;
      color: var(--cream2);
      opacity: 0.55;
      line-height: 1.9;
      letter-spacing: 0.04em;
    }

    /* ── SPECIALS ── */
    .specials {
      padding: 7rem 3rem;
      background: var(--dark);
      max-width: 1300px;
      margin: 0 auto;
    }
    .specials-header {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      margin-bottom: 4rem;
      gap: 2rem;
      flex-wrap: wrap;
    }
    .specials-header h2 {
      font-family: var(--font-display);
      font-size: clamp(2.5rem, 5vw, 4rem);
      font-weight: 300;
      color: var(--cream);
      line-height: 1;
    }
    .specials-header h2 em { font-style: italic; color: var(--gold); }
    .specials-header a {
      font-size: 0.65rem;
      letter-spacing: 0.25em;
      text-transform: uppercase;
      color: var(--gold);
      text-decoration: none;
      border-bottom: 1px solid rgba(201,168,76,0.4);
      padding-bottom: 2px;
      transition: border-color 0.3s;
      white-space: nowrap;
    }
    .specials-header a:hover { border-color: var(--gold); }

    .specials-grid {
      display: grid;
      grid-template-columns: 2fr 1fr 1fr;
      grid-template-rows: auto auto;
      gap: 2px;
    }
    .special-card {
      position: relative;
      overflow: hidden;
      background: var(--dark3);
      min-height: 280px;
    }
    .special-card.large { grid-row: 1 / 3; min-height: 560px; }
    .special-card img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      position: absolute;
      inset: 0;
      transition: transform 0.7s ease;
      filter: brightness(0.65) saturate(1.2);
    }
    .special-card:hover img { transform: scale(1.07); filter: brightness(0.5) saturate(1.4); }
    .special-info {
      position: absolute;
      bottom: 0; left: 0; right: 0;
      padding: 1.5rem;
      background: linear-gradient(to top, rgba(0,0,0,0.95) 0%, transparent 100%);
      transform: translateY(4px);
      transition: transform 0.4s;
    }
    .special-card:hover .special-info { transform: translateY(0); }
    .special-info h3 {
      font-family: var(--font-display);
      font-size: 1.3rem;
      font-weight: 300;
      color: var(--cream);
    }
    .special-info .price {
      font-family: var(--font-display);
      font-size: 1rem;
      color: var(--gold);
      margin-top: 0.3rem;
    }
    .special-badge {
      position: absolute;
      top: 1rem; right: 1rem;
      background: var(--gold);
      color: var(--black);
      font-size: 0.55rem;
      font-weight: 700;
      letter-spacing: 0.15em;
      text-transform: uppercase;
      padding: 0.3rem 0.7rem;
    }
    .special-gradient {
      position: absolute;
      inset: 0;
      opacity: 0;
      transition: opacity 0.4s;
    }
    .special-card:nth-child(1) .special-gradient { background: linear-gradient(135deg, rgba(192,57,43,0.5), rgba(124,77,188,0.3)); }
    .special-card:nth-child(2) .special-gradient { background: linear-gradient(135deg, rgba(26,138,123,0.5), rgba(201,168,76,0.3)); }
    .special-card:nth-child(3) .special-gradient { background: linear-gradient(135deg, rgba(124,77,188,0.5), rgba(192,57,43,0.3)); }
    .special-card:nth-child(4) .special-gradient { background: linear-gradient(135deg, rgba(201,168,76,0.4), rgba(26,138,123,0.4)); }
    .special-card:hover .special-gradient { opacity: 1; }

    /* ── QUOTE ── */
    .quote-section {
      padding: 7rem 3rem;
      text-align: center;
      background:
        radial-gradient(ellipse at 20% 50%, rgba(26,138,123,0.1) 0%, transparent 50%),
        radial-gradient(ellipse at 80% 50%, rgba(201,168,76,0.06) 0%, transparent 50%),
        var(--black);
      border-top: 1px solid rgba(201,168,76,0.08);
      border-bottom: 1px solid rgba(201,168,76,0.08);
    }
    .quote-mark {
      font-family: var(--font-display);
      font-size: 8rem;
      line-height: 0;
      color: var(--gold);
      opacity: 0.3;
      display: block;
      margin-bottom: -1rem;
    }
    .quote-section blockquote {
      font-family: var(--font-display);
      font-style: italic;
      font-size: clamp(1.8rem, 3.5vw, 3rem);
      font-weight: 300;
      color: var(--cream);
      max-width: 800px;
      margin: 0 auto 1.5rem;
      line-height: 1.35;
    }
    .quote-section cite {
      font-size: 0.65rem;
      letter-spacing: 0.3em;
      text-transform: uppercase;
      color: var(--gold);
    }

    @media (max-width: 900px) {
      .features { grid-template-columns: 1fr; }
      .feature-item { border-right: none; border-bottom: 1px solid rgba(201,168,76,0.08); }
      .specials-grid { grid-template-columns: 1fr; }
      .special-card.large { min-height: 350px; grid-row: auto; }
    }
  </style>
</head>
<body>

  <nav>
    <a href="index.html" class="nav-brand">Le Pavillon</a>
    <ul>
      <li><a href="index.html" class="active">Home</a></li>
      <li><a href="menu.html">Menu</a></li>
      <li><a href="admin.html">Team</a></li>
      <li><a href="contact.html">Contact</a></li>
    </ul>
  </nav>

  <!-- HERO -->
  <section class="home-hero">
    <div class="hero-bg-text">Wings</div>
    <div class="hero-orb hero-orb-1"></div>
    <div class="hero-orb hero-orb-2"></div>
    <div class="hero-content">
      <div class="hero-eyebrow">Est. 2024 &nbsp;·&nbsp; Fine Dining</div>
      <h1>Wings<em>Restaurant</em></h1>
      <p class="hero-tagline">"Wings the Flavor, One Bite at a Time"</p>
      <div class="hero-cta">
        <a href="menu.html" class="btn-primary"><span>Explore Menu</span></a>
        <a href="contact.html" class="btn-outline">Reserve a Table</a>
      </div>
    </div>
    <div class="hero-scroll">
      <span>Scroll</span>
      <span class="arrow">↓</span>
    </div>
  </section>

  <!-- OFFER STRIP -->
  <section class="offer">
    <h2>Limited Time Special</h2>
    <h3>Buy One Entrée, Get One 50% Off</h3>
  </section>

  <!-- FEATURES -->
  <div class="features page-fade">
    <div class="feature-item">
      <span class="feature-icon">🍽️</span>
      <h3>Signature Cuisine</h3>
      <p>Each dish is a masterpiece crafted by our award-winning head chef using only the finest seasonal ingredients.</p>
    </div>
    <div class="feature-item">
      <span class="feature-icon">🥂</span>
      <h3>Curated Experience</h3>
      <p>From intimate dinners to lavish celebrations, every moment is tailored to your taste and occasion.</p>
    </div>
    <div class="feature-item">
      <span class="feature-icon">🌿</span>
      <h3>Farm to Table</h3>
      <p>We partner with local farmers to bring you the freshest produce, supporting community and quality alike.</p>
    </div>
  </div>

  <!-- CHEF SPECIALS -->
  <section class="specials">
    <div class="specials-header">
      <h2>Chef's <em>Specials</em></h2>
      <a href="menu.html">View Full Menu →</a>
    </div>
    <div class="specials-grid">
      <div class="special-card large">
        <img src="chickentikka.jpg" alt="Grilled Chicken">
        <div class="special-gradient"></div>
        <div class="special-badge">Chef's Pick</div>
        <div class="special-info">
          <h3>Grilled Herb Chicken</h3>
          <p class="price">$25</p>
        </div>
      </div>
      <div class="special-card">
        <img src="pasta.jpg" alt="Carbonara">
        <div class="special-gradient"></div>
        <div class="special-info">
          <h3>Carbonara Pasta</h3>
          <p class="price">$15</p>
        </div>
      </div>
      <div class="special-card">
        <img src="fish.jpg" alt="Salmon">
        <div class="special-gradient"></div>
        <div class="special-badge">Seasonal</div>
        <div class="special-info">
          <h3>Grilled Salmon</h3>
          <p class="price">$22</p>
        </div>
      </div>
      <div class="special-card">
        <img src="dessert.jpg" alt="Dessert">
        <div class="special-gradient"></div>
        <div class="special-info">
          <h3>Chocolate Lava Cake</h3>
          <p class="price">$9</p>
        </div>
      </div>
      <div class="special-card">
        <img src="sushi.jpg" alt="Sushi">
        <div class="special-gradient"></div>
        <div class="special-info">
          <h3>California Roll</h3>
          <p class="price">$18</p>
        </div>
      </div>
    </div>
  </section>

  <!-- QUOTE -->
  <section class="quote-section">
    <span class="quote-mark">"</span>
    <blockquote>Food is not just eating energy. It's an experience.</blockquote>
    <cite>— Kylian Mbappé, Head Chef</cite>
  </section>

  <footer>
    <div class="footer-brand">Le Pavillon du Futboll</div>
    <div>
      <div class="footer-links">
        <a href="index.html">Home</a>
        <a href="menu.html">Menu</a>
        <a href="admin.html">Team</a>
        <a href="contact.html">Contact</a>
      </div>
    </div>
    <p>K. SRISARAN KARTHIK · 212224230275</p>
  </footer>

  <script>
    // Stagger intersection observer
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry, i) => {
        if (entry.isIntersecting) {
          entry.target.style.animationDelay = (i * 0.1) + 's';
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 });
    document.querySelectorAll('.stagger-in').forEach(el => observer.observe(el));
  </script>
</body>
</html>


```

```
Menu.html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Menu — Le Pavillon du Futboll</title>
  <link rel="stylesheet" href="styles.css">
  <style>
    .menu-filters {
      display: flex;
      justify-content: center;
      gap: 0.5rem;
      padding: 2.5rem 2rem;
      background: var(--dark);
      flex-wrap: wrap;
    }
    .filter-btn {
      font-family: var(--font-body);
      font-size: 0.6rem;
      letter-spacing: 0.22em;
      text-transform: uppercase;
      padding: 0.6rem 1.5rem;
      border: 1px solid rgba(201,168,76,0.25);
      background: transparent;
      color: var(--cream2);
      cursor: pointer;
      transition: all 0.3s;
    }
    .filter-btn:hover,
    .filter-btn.active {
      background: var(--gold);
      color: var(--black);
      border-color: var(--gold);
    }

    .menu-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
      gap: 2px;
      background: var(--black);
      padding: 2px;
    }

    .no-img-placeholder {
      width: 100%;
      height: 65%;
      background: var(--dark3);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 3.5rem;
      border-bottom: 1px solid rgba(201,168,76,0.08);
    }

    .menu-item-card {
      background: var(--dark2);
      position: relative;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      cursor: pointer;
      transition: transform 0.4s ease;
    }
    .menu-item-card:hover { transform: scale(1.01); z-index: 2; }
    .menu-item-card img {
      width: 100%;
      height: 200px;
      object-fit: cover;
      transition: transform 0.6s ease, filter 0.4s;
      filter: brightness(0.85) saturate(1.1);
    }
    .menu-item-card:hover img { transform: scale(1.08); filter: brightness(0.7) saturate(1.3); }
    .menu-item-card .card-body { padding: 1.5rem 1.5rem 2rem; background: var(--dark2); flex: 1; position: relative; }
    .menu-item-card .card-body::before {
      content: '';
      position: absolute;
      top: 0; left: 1.5rem; right: 1.5rem;
      height: 1px;
      background: linear-gradient(to right, transparent, var(--gold), transparent);
      opacity: 0.35;
    }
    .menu-item-card h3 {
      font-family: var(--font-display);
      font-size: 1.35rem;
      font-weight: 400;
      color: var(--cream);
      margin-bottom: 0.4rem;
    }
    .menu-item-card p {
      font-size: 0.7rem;
      color: var(--cream2);
      opacity: 0.65;
      line-height: 1.75;
    }
    .price-tag {
      font-family: var(--font-display);
      font-size: 1.4rem;
      color: var(--gold);
      margin-top: 0.8rem;
      display: block;
    }
    .category-chip {
      position: absolute;
      top: 1rem; left: 1rem;
      font-size: 0.5rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      padding: 0.25rem 0.7rem;
      font-weight: 600;
      font-family: var(--font-body);
    }
    .chip-main   { background: rgba(192,57,43,0.9);  color: #fff; }
    .chip-pasta  { background: rgba(26,138,123,0.9);  color: #fff; }
    .chip-salad  { background: rgba(46,125,50,0.9);   color: #fff; }
    .chip-grill  { background: rgba(201,168,76,0.9);  color: #000; }
    .chip-pizza  { background: rgba(230,81,0,0.9);    color: #fff; }
    .chip-sushi  { background: rgba(38,50,56,0.9);    color: #fff; border: 1px solid rgba(201,168,76,0.3); }
    .chip-dessert{ background: rgba(136,14,79,0.9);   color: #fff; }
    .chip-soup   { background: rgba(183,28,28,0.9);   color: #fff; }
    .chip-sandwich{background: rgba(62,39,35,0.9);    color: #fff; border: 1px solid rgba(201,168,76,0.3); }
    .chip-taco   { background: rgba(245,127,23,0.9);  color: #000; }
    .chip-ice    { background: rgba(3,169,244,0.9);   color: #fff; }
    .chip-fish   { background: rgba(1,87,155,0.9);    color: #fff; }
  </style>
</head>
<body>
  <nav>
    <a href="index.html" class="nav-brand">Le Pavillon</a>
    <ul>
      <li><a href="index.html">Home</a></li>
      <li><a href="menu.html" class="active">Menu</a></li>
      <li><a href="admin.html">Team</a></li>
      <li><a href="contact.html">Contact</a></li>
    </ul>
  </nav>

  <section class="content-hero no-img">
    <div class="content-hero-inner">
      <div class="eyebrow">Curated for You</div>
      <h1>Our Menu</h1>
    </div>
  </section>

  <div class="menu-filters">
    <button class="filter-btn active" data-filter="all">All</button>
    <button class="filter-btn" data-filter="main">Mains</button>
    <button class="filter-btn" data-filter="pasta">Pasta</button>
    <button class="filter-btn" data-filter="grill">Grill</button>
    <button class="filter-btn" data-filter="salad">Salads</button>
    <button class="filter-btn" data-filter="dessert">Desserts</button>
    <button class="filter-btn" data-filter="soup">Soup</button>
  </div>

  <section class="menu-grid" id="menuGrid">

    <div class="menu-item-card" data-category="main">
      <div class="no-img-placeholder">🍔</div>
      <span class="category-chip chip-main">Main</span>
      <div class="card-body">
        <h3>Classic Burger</h3>
        <p>Juicy chicken patty with fresh toppings, served with golden fries and house sauce.</p>
        <span class="price-tag">$12</span>
      </div>
    </div>

    <div class="menu-item-card" data-category="pasta">
      <div class="no-img-placeholder">🍝</div>
      <span class="category-chip chip-pasta">Pasta</span>
      <div class="card-body">
        <h3>Carbonara Pasta</h3>
        <p>Creamy Roman-style sauce with pancetta, aged Pecorino, and fresh cracked pepper.</p>
        <span class="price-tag">$15</span>
      </div>
    </div>

    <div class="menu-item-card" data-category="salad">
      <div class="no-img-placeholder">🥗</div>
      <span class="category-chip chip-salad">Salad</span>
      <div class="card-body">
        <h3>Caesar Salad</h3>
        <p>Crisp romaine hearts with house-made Caesar dressing, parmesan, and sourdough croutons.</p>
        <span class="price-tag">$8</span>
      </div>
    </div>

    <div class="menu-item-card" data-category="grill">
      <div class="no-img-placeholder">🍗</div>
      <span class="category-chip chip-grill">Grill</span>
      <div class="card-body">
        <h3>Grilled Chicken</h3>
        <p>Juicy free-range chicken cooked with fresh herb butter, lemon zest, and garlic confit.</p>
        <span class="price-tag">$25</span>
      </div>
    </div>

    <div class="menu-item-card" data-category="main">
      <div class="no-img-placeholder">🍕</div>
      <span class="category-chip chip-pizza">Pizza</span>
      <div class="card-body">
        <h3>Margherita Pizza</h3>
        <p>Fresh buffalo mozzarella and San Marzano tomato on a thin stone-baked crust with basil.</p>
        <span class="price-tag">$14</span>
      </div>
    </div>

    <div class="menu-item-card" data-category="main">
      <div class="no-img-placeholder">🍣</div>
      <span class="category-chip chip-sushi">Sushi</span>
      <div class="card-body">
        <h3>California Roll</h3>
        <p>Imitation crab, creamy avocado, and crisp cucumber wrapped in seasoned sushi rice.</p>
        <span class="price-tag">$18</span>
      </div>
    </div>

    <div class="menu-item-card" data-category="dessert">
      <div class="no-img-placeholder">🍫</div>
      <span class="category-chip chip-dessert">Dessert</span>
      <div class="card-body">
        <h3>Chocolate Lava Cake</h3>
        <p>Warm dark chocolate cake with a flowing molten center, served with vanilla bean ice cream.</p>
        <span class="price-tag">$9</span>
      </div>
    </div>

    <div class="menu-item-card" data-category="soup">
      <div class="no-img-placeholder">🍲</div>
      <span class="category-chip chip-soup">Soup</span>
      <div class="card-body">
        <h3>Tomato Basil Soup</h3>
        <p>Hearty slow-roasted tomato blend with fresh basil, served with a toasted brioche soldiers.</p>
        <span class="price-tag">$6</span>
      </div>
    </div>

    <div class="menu-item-card" data-category="main">
      <div class="no-img-placeholder">🥪</div>
      <span class="category-chip chip-sandwich">Sandwich</span>
      <div class="card-body">
        <h3>Turkey Club Sandwich</h3>
        <p>Layered sliced turkey, smoked bacon, crisp lettuce, tomato, and house aioli on sourdough.</p>
        <span class="price-tag">$10</span>
      </div>
    </div>

    <div class="menu-item-card" data-category="main">
      <div class="no-img-placeholder">🌮</div>
      <span class="category-chip chip-taco">Taco</span>
      <div class="card-body">
        <h3>Spiced Chicken Taco</h3>
        <p>Cumin-spiced pulled chicken, pickled jalapeño, and chipotle crema in warm soft tortillas.</p>
        <span class="price-tag">$11</span>
      </div>
    </div>

    <div class="menu-item-card" data-category="dessert">
      <div class="no-img-placeholder">🍨</div>
      <span class="category-chip chip-ice">Dessert</span>
      <div class="card-body">
        <h3>Vanilla Sundae</h3>
        <p>Three scoops of Madagascar vanilla ice cream with warm caramel, whipped cream, and wafer.</p>
        <span class="price-tag">$7</span>
      </div>
    </div>

    <div class="menu-item-card" data-category="grill">
      <div class="no-img-placeholder">🐟</div>
      <span class="category-chip chip-fish">Grill</span>
      <div class="card-body">
        <h3>Grilled Salmon</h3>
        <p>Atlantic salmon fillet with lemon-herb crust, served with asparagus and saffron beurre blanc.</p>
        <span class="price-tag">$22</span>
      </div>
    </div>

  </section>

  <footer>
    <div class="footer-brand">Le Pavillon du Futboll</div>
    <div>
      <div class="footer-links">
        <a href="index.html">Home</a>
        <a href="menu.html">Menu</a>
        <a href="admin.html">Team</a>
        <a href="contact.html">Contact</a>
      </div>
    </div>
    <p>K. SRISARAN KARTHIK · 212224230275</p>
  </footer>

  <script>
    // Filter logic
    const btns = document.querySelectorAll('.filter-btn');
    const cards = document.querySelectorAll('.menu-item-card');

    btns.forEach(btn => {
      btn.addEventListener('click', () => {
        btns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const filter = btn.dataset.filter;
        cards.forEach(card => {
          const match = filter === 'all' || card.dataset.category === filter;
          card.style.display = match ? 'flex' : 'none';
          card.style.animation = match ? 'pageFadeIn 0.4s ease both' : '';
        });
      });
    });
  </script>
</body>
</html>


```


```

Admin.html

<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Our Team — Le Pavillon du Futboll</title>
  <link rel="stylesheet" href="styles.css">
  <style>
    .team-section {
      padding: 5rem 3rem 7rem;
      background: var(--dark);
    }

    .team-intro {
      max-width: 600px;
      margin: 0 auto 5rem;
      text-align: center;
    }
    .team-intro .eyebrow {
      font-size: 0.62rem;
      letter-spacing: 0.4em;
      text-transform: uppercase;
      color: var(--gold);
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 1rem;
      margin-bottom: 1rem;
    }
    .team-intro .eyebrow::before,
    .team-intro .eyebrow::after {
      content: '';
      width: 30px;
      height: 1px;
      background: var(--gold);
      opacity: 0.5;
    }
    .team-intro h2 {
      font-family: var(--font-display);
      font-size: clamp(2.5rem, 5vw, 4rem);
      font-weight: 300;
      color: var(--cream);
      margin-bottom: 1rem;
    }
    .team-intro h2 em { font-style: italic; color: var(--gold); }
    .team-intro p {
      font-size: 0.75rem;
      color: var(--cream2);
      opacity: 0.6;
      line-height: 2;
      letter-spacing: 0.04em;
    }

    .team-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 2px;
      background: var(--black);
    }

    .admin-card {
      background: var(--dark2);
      overflow: hidden;
      display: flex;
      flex-direction: column;
      border: none;
      transition: all 0.4s ease;
      position: relative;
    }
    .admin-card::before {
      content: '';
      position: absolute;
      top: 0; left: 0; right: 0;
      height: 3px;
      background: var(--gold);
      transform: scaleX(0);
      transform-origin: left;
      transition: transform 0.4s ease;
      z-index: 2;
    }
    .admin-card:hover::before { transform: scaleX(1); }

    .admin-img-wrap {
      position: relative;
      overflow: hidden;
    }
    .admin-card img {
      width: 100%;
      aspect-ratio: 3/4;
      object-fit: cover;
      object-position: top;
      filter: grayscale(40%) brightness(0.85);
      transition: all 0.6s ease;
      display: block;
    }
    .admin-card:hover img {
      filter: grayscale(0%) brightness(0.95);
      transform: scale(1.04);
    }

    .admin-img-overlay {
      position: absolute;
      inset: 0;
      background: linear-gradient(to bottom, transparent 40%, rgba(13,13,13,0.95) 100%);
    }

    .admin-number {
      position: absolute;
      top: 1rem; right: 1rem;
      font-family: var(--font-display);
      font-size: 3rem;
      font-weight: 300;
      color: rgba(201,168,76,0.2);
      line-height: 1;
      pointer-events: none;
    }

    .admin-card .card-body {
      padding: 1.8rem 2rem 2.2rem;
      background: var(--dark2);
    }
    .admin-card .card-body::before { display: none; }

    .role-badge {
      display: inline-block;
      font-size: 0.52rem;
      letter-spacing: 0.22em;
      text-transform: uppercase;
      color: var(--black);
      background: var(--gold);
      padding: 0.22rem 0.8rem;
      margin-bottom: 0.8rem;
      font-weight: 600;
      font-family: var(--font-body);
    }
    /* Color-coded roles */
    .badge-ceo     { background: var(--gold); }
    .badge-manager { background: #1a8a7b; color: #fff; }
    .badge-chef    { background: #c0392b; color: #fff; }
    .badge-waiter  { background: #7c4dbc; color: #fff; }
    .badge-finance { background: #1a5276; color: #fff; }
    .badge-maint   { background: #4a235a; color: #fff; }

    .admin-card h3 {
      font-family: var(--font-display);
      font-size: 1.7rem;
      font-weight: 300;
      color: var(--cream);
      margin-bottom: 0.5rem;
      line-height: 1.1;
    }
    .admin-card p {
      font-size: 0.7rem;
      color: var(--cream2);
      opacity: 0.6;
      line-height: 1.8;
      letter-spacing: 0.04em;
    }

    .admin-placeholder {
      width: 100%;
      aspect-ratio: 3/4;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 5rem;
    }
    .placeholder-ceo     { background: linear-gradient(135deg, rgba(201,168,76,0.15), rgba(8,8,8,1)); }
    .placeholder-manager { background: linear-gradient(135deg, rgba(26,138,123,0.15), rgba(8,8,8,1)); }
    .placeholder-chef    { background: linear-gradient(135deg, rgba(192,57,43,0.15), rgba(8,8,8,1)); }
    .placeholder-waiter  { background: linear-gradient(135deg, rgba(124,77,188,0.15), rgba(8,8,8,1)); }
    .placeholder-finance { background: linear-gradient(135deg, rgba(26,82,118,0.15), rgba(8,8,8,1)); }
    .placeholder-maint   { background: linear-gradient(135deg, rgba(74,35,90,0.15), rgba(8,8,8,1)); }
  </style>
</head>
<body>

  <nav>
    <a href="index.html" class="nav-brand">Le Pavillon</a>
    <ul>
      <li><a href="index.html">Home</a></li>
      <li><a href="menu.html">Menu</a></li>
      <li><a href="admin.html" class="active">Team</a></li>
      <li><a href="contact.html">Contact</a></li>
    </ul>
  </nav>

  <section class="content-hero no-img">
    <div class="content-hero-inner">
      <div class="eyebrow">Meet the People</div>
      <h1>Our Team</h1>
    </div>
  </section>

  <section class="team-section page-fade">
    <div class="team-intro">
      <div class="eyebrow">The Visionaries</div>
      <h2>Passion on <em>Every Plate</em></h2>
      <p>Behind every extraordinary dining experience is an extraordinary team. Our crew brings together decades of expertise, passion, and a relentless pursuit of culinary perfection.</p>
    </div>

    <div class="team-grid">

      <div class="admin-card">
        <div class="admin-img-wrap">
          <div class="admin-placeholder placeholder-ceo">👨‍💼</div>
          <div class="admin-img-overlay"></div>
          <div class="admin-number">01</div>
        </div>
        <div class="card-body">
          <span class="role-badge badge-ceo">Chief Executive Officer</span>
          <h3>SriSaran Karthik</h3>
          <p>Visionary leader and founder. SriSaran built Le Pavillon from the ground up, driven by a passion for connecting people through extraordinary food and unforgettable experiences.</p>
        </div>
      </div>

      <div class="admin-card">
        <div class="admin-img-wrap">
          <div class="admin-placeholder placeholder-manager">🌟</div>
          <div class="admin-img-overlay"></div>
          <div class="admin-number">02</div>
        </div>
        <div class="card-body">
          <span class="role-badge badge-manager">General Manager</span>
          <h3>Leo Messi</h3>
          <p>With the same precision that made him a legend on the field, Leo orchestrates the seamless operation of every department, ensuring every guest leaves with a story to tell.</p>
        </div>
      </div>

      <div class="admin-card">
        <div class="admin-img-wrap">
          <div class="admin-placeholder placeholder-chef">👨‍🍳</div>
          <div class="admin-img-overlay"></div>
          <div class="admin-number">03</div>
        </div>
        <div class="card-body">
          <span class="role-badge badge-chef">Head Chef</span>
          <h3>Kylian Mbappé</h3>
          <p>As fast in the kitchen as on the pitch, Kylian brings explosive creativity to every dish. His philosophy is simple: only the finest ingredients, treated with the utmost respect.</p>
        </div>
      </div>

      <div class="admin-card">
        <div class="admin-img-wrap">
          <div class="admin-placeholder placeholder-waiter">🤵</div>
          <div class="admin-img-overlay"></div>
          <div class="admin-number">04</div>
        </div>
        <div class="card-body">
          <span class="role-badge badge-waiter">Waitstaff Supervisor</span>
          <h3>Cristiano Ronaldo</h3>
          <p>CR7 brings his legendary work ethic and drive for perfection to every guest interaction. Under his leadership, our service team has won multiple hospitality excellence awards.</p>
        </div>
      </div>

      <div class="admin-card">
        <div class="admin-img-wrap">
          <div class="admin-placeholder placeholder-finance">📊</div>
          <div class="admin-img-overlay"></div>
          <div class="admin-number">05</div>
        </div>
        <div class="card-body">
          <span class="role-badge badge-finance">Accounts Manager</span>
          <h3>Pep Guardiola</h3>
          <p>Tactically brilliant both on and off the field, Pep oversees all financial strategy with the same analytical precision that made him the world's most celebrated coach.</p>
        </div>
      </div>

      <div class="admin-card">
        <div class="admin-img-wrap">
          <div class="admin-placeholder placeholder-maint">🔧</div>
          <div class="admin-img-overlay"></div>
          <div class="admin-number">06</div>
        </div>
        <div class="card-body">
          <span class="role-badge badge-maint">Maintenance Manager</span>
          <h3>Neymar JR</h3>
          <p>Neymar's flair for style extends beyond the pitch — he ensures that Le Pavillon's facilities are not just functional but impeccably elegant and always in pristine condition.</p>
        </div>
      </div>

    </div>
  </section>

  <footer>
    <div class="footer-brand">Le Pavillon du Futboll</div>
    <div>
      <div class="footer-links">
        <a href="index.html">Home</a>
        <a href="menu.html">Menu</a>
        <a href="admin.html">Team</a>
        <a href="contact.html">Contact</a>
      </div>
    </div>
    <p>K. SRISARAN KARTHIK · 212224230275</p>
  </footer>

</body>
</html>


```


```
Contact.html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Contact — Le Pavillon du Futboll</title>
  <link rel="stylesheet" href="styles.css">
  <style>
    .contact-wrapper {
      padding: 6rem 3rem 8rem;
      background: var(--dark);
    }
    .contact-top-label {
      text-align: center;
      margin-bottom: 5rem;
    }
    .contact-top-label .eyebrow {
      font-size: 0.62rem;
      letter-spacing: 0.4em;
      text-transform: uppercase;
      color: var(--gold);
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 1rem;
      margin-bottom: 0.8rem;
    }
    .contact-top-label .eyebrow::before,
    .contact-top-label .eyebrow::after {
      content: '';
      width: 30px;
      height: 1px;
      background: var(--gold);
      opacity: 0.5;
    }
    .contact-top-label h2 {
      font-family: var(--font-display);
      font-size: clamp(2.5rem, 5vw, 4.5rem);
      font-weight: 300;
      color: var(--cream);
    }
    .contact-top-label h2 em { font-style: italic; color: var(--gold); }

    .contact-layout {
      max-width: 1100px;
      margin: 0 auto;
      display: grid;
      grid-template-columns: 1fr 1.2fr;
      gap: 6rem;
      align-items: start;
    }

    /* INFO SIDE */
    .info-side h3 {
      font-family: var(--font-display);
      font-size: 2rem;
      font-weight: 300;
      color: var(--cream);
      margin-bottom: 0.5rem;
    }
    .info-side > p {
      font-size: 0.72rem;
      color: var(--cream2);
      opacity: 0.55;
      line-height: 2;
      margin-bottom: 2.5rem;
    }

    .contact-item {
      display: flex;
      align-items: flex-start;
      gap: 1.2rem;
      padding: 1.4rem 0;
      border-bottom: 1px solid rgba(201,168,76,0.1);
      transition: all 0.3s;
    }
    .contact-item:hover { padding-left: 0.5rem; border-bottom-color: rgba(201,168,76,0.4); }
    .contact-item:last-child { border-bottom: none; }

    .contact-icon {
      width: 46px; height: 46px;
      border: 1px solid rgba(201,168,76,0.35);
      display: flex; align-items: center; justify-content: center;
      font-size: 1.1rem;
      color: var(--gold);
      flex-shrink: 0;
      transition: all 0.3s;
    }
    .contact-item:hover .contact-icon {
      background: var(--gold);
      color: var(--black);
    }

    .contact-text .contact-label {
      font-size: 0.54rem;
      letter-spacing: 0.28em;
      text-transform: uppercase;
      color: var(--gold);
      margin-bottom: 0.35rem;
    }
    .contact-text .contact-value {
      font-family: var(--font-display);
      font-size: 1.05rem;
      color: var(--cream);
      line-height: 1.4;
    }
    .contact-text .contact-value a {
      color: var(--cream);
      text-decoration: none;
      transition: color 0.3s;
    }
    .contact-text .contact-value a:hover { color: var(--gold); }

    .hours-grid {
      margin-top: 2.5rem;
      border: 1px solid rgba(201,168,76,0.12);
      padding: 1.5rem;
      background: var(--dark3);
    }
    .hours-title {
      font-size: 0.6rem;
      letter-spacing: 0.3em;
      text-transform: uppercase;
      color: var(--gold);
      margin-bottom: 1rem;
    }
    .hour-row {
      display: flex;
      justify-content: space-between;
      font-size: 0.72rem;
      padding: 0.5rem 0;
      border-bottom: 1px solid rgba(201,168,76,0.06);
      color: var(--cream2);
    }
    .hour-row:last-child { border-bottom: none; }
    .hour-row .day { opacity: 0.55; }
    .hour-row .time { color: var(--gold); font-family: var(--font-display); font-size: 0.85rem; }
    .hour-row.today { background: rgba(201,168,76,0.06); margin: 0 -1.5rem; padding: 0.5rem 1.5rem; }

    /* FORM SIDE */
    .form-side {}
    .form-side h3 {
      font-family: var(--font-display);
      font-size: 2rem;
      font-weight: 300;
      color: var(--cream);
      margin-bottom: 0.4rem;
    }
    .form-side > p {
      font-size: 0.7rem;
      color: var(--cream2);
      opacity: 0.55;
      line-height: 1.9;
      margin-bottom: 2rem;
    }

    .form-group { margin-bottom: 1.5rem; }
    .form-group label {
      display: block;
      font-size: 0.55rem;
      letter-spacing: 0.28em;
      text-transform: uppercase;
      color: var(--gold);
      margin-bottom: 0.5rem;
    }
    .form-group input,
    .form-group textarea,
    .form-group select {
      width: 100%;
      background: var(--dark3);
      border: 1px solid rgba(201,168,76,0.18);
      color: var(--cream);
      font-family: var(--font-body);
      font-size: 0.82rem;
      font-weight: 300;
      letter-spacing: 0.04em;
      padding: 0.9rem 1.1rem;
      outline: none;
      transition: border-color 0.3s, box-shadow 0.3s;
      appearance: none;
      -webkit-appearance: none;
    }
    .form-group input:focus,
    .form-group textarea:focus,
    .form-group select:focus {
      border-color: var(--gold);
      box-shadow: 0 0 0 2px rgba(201,168,76,0.08);
    }
    .form-group textarea { min-height: 120px; resize: vertical; }
    .form-group select option { background: var(--dark3); }

    .form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }

    .btn-submit {
      width: 100%;
      padding: 1rem;
      background: var(--gold);
      color: var(--black);
      font-family: var(--font-body);
      font-size: 0.62rem;
      font-weight: 700;
      letter-spacing: 0.32em;
      text-transform: uppercase;
      border: none;
      cursor: pointer;
      transition: all 0.35s;
      margin-top: 0.5rem;
      position: relative;
      overflow: hidden;
    }
    .btn-submit::before {
      content: '';
      position: absolute;
      inset: 0;
      background: var(--gold-light);
      transform: scaleX(0);
      transform-origin: left;
      transition: transform 0.35s ease;
    }
    .btn-submit:hover::before { transform: scaleX(1); }
    .btn-submit span { position: relative; z-index: 1; }

    .form-note {
      font-size: 0.6rem;
      color: var(--cream2);
      opacity: 0.4;
      text-align: center;
      margin-top: 0.8rem;
      letter-spacing: 0.06em;
      line-height: 1.7;
    }

    .toast {
      position: fixed;
      bottom: 2rem; right: 2rem;
      background: var(--dark3);
      border: 1px solid var(--gold);
      color: var(--cream);
      padding: 1rem 1.8rem;
      font-size: 0.7rem;
      letter-spacing: 0.1em;
      transform: translateY(100px);
      opacity: 0;
      transition: all 0.4s ease;
      z-index: 9999;
    }
    .toast.show { transform: translateY(0); opacity: 1; }

    /* MAP */
    .map-section {
      height: 400px;
      background: var(--dark3);
      position: relative;
      overflow: hidden;
      border-top: 1px solid rgba(201,168,76,0.1);
    }
    .map-grid {
      position: absolute; inset: 0;
      background-image:
        linear-gradient(rgba(201,168,76,0.06) 1px, transparent 1px),
        linear-gradient(90deg, rgba(201,168,76,0.06) 1px, transparent 1px);
      background-size: 60px 60px;
    }
    .map-roads {
      position: absolute; inset: 0;
      background-image:
        linear-gradient(rgba(201,168,76,0.15) 2px, transparent 2px),
        linear-gradient(90deg, rgba(201,168,76,0.15) 2px, transparent 2px);
      background-size: 300px 300px;
    }
    .map-center {
      position: absolute;
      top: 50%; left: 50%;
      transform: translate(-50%, -50%);
      text-align: center;
    }
    .map-pin-icon {
      font-size: 3rem;
      display: block;
      animation: pinBounce 2s ease-in-out infinite;
    }
    @keyframes pinBounce {
      0%,100% { transform: translateY(0); }
      50%      { transform: translateY(-10px); }
    }
    .map-label {
      margin-top: 0.5rem;
      background: var(--dark2);
      border: 1px solid rgba(201,168,76,0.3);
      padding: 0.5rem 1.2rem;
      font-size: 0.65rem;
      letter-spacing: 0.15em;
      color: var(--gold);
      white-space: nowrap;
    }
    .map-pulse {
      position: absolute;
      width: 100px; height: 100px;
      border-radius: 50%;
      border: 2px solid rgba(201,168,76,0.3);
      animation: pulse 2.5s ease-out infinite;
    }
    @keyframes pulse {
      0%   { transform: scale(0.5); opacity: 1; }
      100% { transform: scale(2.5); opacity: 0; }
    }

    @media (max-width: 900px) {
      .contact-layout { grid-template-columns: 1fr; gap: 3rem; }
      .form-row { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>

  <nav>
    <a href="index.html" class="nav-brand">Le Pavillon</a>
    <ul>
      <li><a href="index.html">Home</a></li>
      <li><a href="menu.html">Menu</a></li>
      <li><a href="admin.html">Team</a></li>
      <li><a href="contact.html" class="active">Contact</a></li>
    </ul>
  </nav>

  <section class="content-hero no-img">
    <div class="content-hero-inner">
      <div class="eyebrow">We'd Love to Hear From You</div>
      <h1>Contact Us</h1>
    </div>
  </section>

  <section class="contact-wrapper page-fade">
    <div class="contact-top-label">
      <div class="eyebrow">Get in Touch</div>
      <h2>Visit <em>Us Today</em></h2>
    </div>

    <div class="contact-layout">
      <!-- INFO SIDE -->
      <div class="info-side">
        <h3>Find Us</h3>
        <p>We'd love to welcome you. Whether it's a spontaneous visit or a planned celebration, our doors are always open.</p>

        <div class="contact-item">
          <div class="contact-icon">📍</div>
          <div class="contact-text">
            <div class="contact-label">Address</div>
            <div class="contact-value">123 Main St, Food City<br>FC 12345, United States</div>
          </div>
        </div>

        <div class="contact-item">
          <div class="contact-icon">📞</div>
          <div class="contact-text">
            <div class="contact-label">Phone</div>
            <div class="contact-value"><a href="tel:+15551234567">+1 555-123-4567</a></div>
          </div>
        </div>

        <div class="contact-item">
          <div class="contact-icon">✉️</div>
          <div class="contact-text">
            <div class="contact-label">Email</div>
            <div class="contact-value"><a href="mailto:atsrisarankarthik@gmail.com">atsrisarankarthik@gmail.com</a></div>
          </div>
        </div>

        <div class="contact-item">
          <div class="contact-icon">🌐</div>
          <div class="contact-text">
            <div class="contact-label">Social</div>
            <div class="contact-value">@LepavilonFutboll</div>
          </div>
        </div>

        <div class="hours-grid">
          <div class="hours-title">Opening Hours</div>
          <div class="hour-row"><span class="day">Monday – Tuesday</span><span class="time">Closed</span></div>
          <div class="hour-row today"><span class="day">Wednesday – Thursday</span><span class="time">12:00 – 22:00</span></div>
          <div class="hour-row"><span class="day">Friday – Saturday</span><span class="time">12:00 – 23:30</span></div>
          <div class="hour-row"><span class="day">Sunday</span><span class="time">11:00 – 21:00</span></div>
        </div>
      </div>

      <!-- FORM SIDE -->
      <div class="form-side">
        <h3>Make a Reservation</h3>
        <p>Reserve your table in advance to ensure the perfect experience. Our team will confirm your booking within 24 hours.</p>

        <div id="contactForm">
          <div class="form-row">
            <div class="form-group">
              <label>First Name</label>
              <input type="text" placeholder="John">
            </div>
            <div class="form-group">
              <label>Last Name</label>
              <input type="text" placeholder="Doe">
            </div>
          </div>
          <div class="form-group">
            <label>Email Address</label>
            <input type="email" placeholder="john@example.com">
          </div>
          <div class="form-group">
            <label>Phone Number</label>
            <input type="tel" placeholder="+1 555 000 0000">
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>Date</label>
              <input type="date">
            </div>
            <div class="form-group">
              <label>Party Size</label>
              <select>
                <option>1 person</option>
                <option>2 people</option>
                <option selected>3–4 people</option>
                <option>5–6 people</option>
                <option>7+ people</option>
              </select>
            </div>
          </div>
          <div class="form-group">
            <label>Special Requests</label>
            <textarea placeholder="Dietary requirements, anniversaries, special seating..."></textarea>
          </div>
          <button class="btn-submit" onclick="handleSubmit()"><span>Reserve My Table</span></button>
          <p class="form-note">By submitting this form you agree to our privacy policy. We never share your details with third parties.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- MAP -->
  <div class="map-section">
    <div class="map-grid"></div>
    <div class="map-roads"></div>
    <div class="map-center">
      <div class="map-pulse"></div>
      <span class="map-pin-icon">📍</span>
      <div class="map-label">Le Pavillon du Futboll · 123 Main St</div>
    </div>
  </div>

  <footer>
    <div class="footer-brand">Le Pavillon du Futboll</div>
    <div>
      <div class="footer-links">
        <a href="index.html">Home</a>
        <a href="menu.html">Menu</a>
        <a href="admin.html">Team</a>
        <a href="contact.html">Contact</a>
      </div>
    </div>
    <p>K. SRISARAN KARTHIK · 212224230275</p>
  </footer>

  <div class="toast" id="toast">✦ Your reservation request has been sent!</div>

  <script>
    function handleSubmit() {
      const toast = document.getElementById('toast');
      toast.classList.add('show');
      setTimeout(() => toast.classList.remove('show'), 3500);
    }
  </script>
</body>
</html>

```
# OUTPUT:
![alt text](fwadexp6ss1.jpg)
![alt text](fwadexp6ss2.jpg)
![alt text](fwadexp6ss3.jpg)
![alt text](fwadexp6ss4.jpg)
![alt text](fwadexp6ss5.jpg)
![alt text](fwadexp6ss6.jpg)
![alt text](fwadexp6ss7.jpg)
![alt text](fwadexp6ss8.jpg)
![alt text](fwadexp6ss9.jpg)
![alt text](fwadexp6ss10.jpg)
# RESULT:
The program for designing software company website using HTML and CSS is completed successfully.
