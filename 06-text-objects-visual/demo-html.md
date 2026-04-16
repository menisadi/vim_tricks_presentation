<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Recipe Collection</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header>
        <nav class="main-nav">
            <ul>
                <li><a href="/">Home</a></li>
                <li><a href="/recipes">Recipes</a></li>
                <li><a href="/about">About</a></li>
                <li><a href="/contact">Contact Us</a></li>
            </ul>
        </nav>
        <h1>The Weekend Kitchen</h1>
        <p class="tagline">Simple recipes for busy people</p>
    </header>

    <main>
        <article class="recipe-card">
            <h2>Classic Tomato Soup</h2>
            <div class="meta">
                <span class="prep-time">Prep: 15 min</span>
                <span class="cook-time">Cook: 30 min</span>
                <span class="servings">Serves: 4</span>
            </div>
            <p class="description">A rich and creamy tomato soup that comes together
            in under an hour. Perfect for cold winter evenings.</p>
            <ul class="ingredients">
                <li>2 cans (28oz) whole peeled tomatoes</li>
                <li>1 medium onion, diced</li>
                <li>3 cloves garlic, minced</li>
                <li>2 tablespoons olive oil</li>
                <li>1 cup heavy cream</li>
                <li>Fresh basil leaves</li>
            </ul>
            <ol class="instructions">
                <li>Heat olive oil in a large pot over medium heat.</li>
                <li>Saute onion until <em>translucent</em>, about 5 minutes.</li>
                <li>Add garlic and cook for <strong>1 minute</strong> more.</li>
                <li>Add tomatoes and simmer for <span class="highlight">20 minutes</span>.</li>
                <li>Blend until smooth, stir in cream, and season to taste.</li>
            </ol>
        </article>

        <article class="recipe-card">
            <h2>Garlic Bread</h2>
            <div class="meta">
                <span class="prep-time">Prep: 5 min</span>
                <span class="cook-time">Cook: 10 min</span>
            </div>
            <p>The <b>perfect</b> side dish. Crispy on the outside,
            <i>soft and buttery</i> on the inside.</p>
            <table class="nutrition">
                <thead>
                    <tr>
                        <th>Nutrient</th>
                        <th>Amount</th>
                        <th>Daily Value</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Calories</td>
                        <td>210</td>
                        <td>10%</td>
                    </tr>
                    <tr>
                        <td>Fat</td>
                        <td>12g</td>
                        <td>15%</td>
                    </tr>
                    <tr>
                        <td>Carbs</td>
                        <td>22g</td>
                        <td>8%</td>
                    </tr>
                </tbody>
            </table>
        </article>
    </main>

    <footer>
        <div class="footer-content">
            <p>&copy; 2025 The Weekend Kitchen. All rights reserved.</p>
            <a href="mailto:hello@weekendkitchen.com">hello@weekendkitchen.com</a>
        </div>
    </footer>
</body>
</html>
