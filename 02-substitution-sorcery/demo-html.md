# HTML Content to Clean Up

## Simple Inline Tags

<p>Welcome to our <strong>product page</strong>. We offer the <em>best widgets</em> in town.</p>

<h2>Featured Products</h2>

<ul>
<li><a href="/products/widget-a">Widget A</a> - Our flagship product</li>
<li><a href="/products/widget-b">Widget B</a> - Budget friendly option</li>
<li><a href="/products/gadget-pro">Gadget Pro</a> - For power users</li>
</ul>

## Multi-line Tags

<div class="card"
     id="product-1"
     data-category="widgets">
  <h3>Widget A</h3>
  <p>High-quality widget for everyday use.</p>
  <span class="price">$45.00</span>
</div>

<div class="card"
     id="product-2"
     data-category="gadgets">
  <h3>Gadget Pro</h3>
  <p>Professional grade gadget with extended warranty.</p>
  <span class="price">$89.00</span>
</div>

## Table with Entities

<table>
<tr><th>Operator</th><th>Meaning</th></tr>
<tr><td>&lt;</td><td>Less than</td></tr>
<tr><td>&gt;</td><td>Greater than</td></tr>
<tr><td>&amp;</td><td>Ampersand</td></tr>
<tr><td>&lt;=</td><td>Less than or equal</td></tr>
</table>

## Nested Tags

<section>
  <header>
    <nav>
      <a href="/">Home</a> | <a href="/about">About</a> | <a href="/contact">Contact</a>
    </nav>
  </header>
  <main>
    <article>
      <h1>Understanding Vim Substitution</h1>
      <p>Vim's <code>:s</code> command is one of the most powerful editing tools available.
      Combined with <code>:g</code>, it becomes a <strong>surgical text processor</strong>.</p>
    </article>
  </main>
  <footer>
    <p>&copy; 2025 Vim Tricks. All rights reserved.</p>
  </footer>
</section>

## Self-closing and BR/HR Tags

First paragraph.<br>
Second line of text.<br>
Third line continues here.<hr>
New section starts after the horizontal rule.<br>
<img src="logo.png" alt="Company Logo" /><br>
Final line of content.
