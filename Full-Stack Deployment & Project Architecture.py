<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>E-Commerce Product Catalog</title>

<style>
*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Arial,sans-serif;
}

body{
background:#f4f4f4;
}

header{
background:#0077ff;
color:white;
padding:20px;
text-align:center;
}

nav{
display:flex;
justify-content:center;
gap:15px;
margin-top:10px;
flex-wrap:wrap;
}

input,select{
padding:10px;
border:none;
border-radius:5px;
}

.container{
padding:20px;
max-width:1200px;
margin:auto;
}

.products{
display:grid;
grid-template-columns:repeat(auto-fit,minmax(250px,1fr));
gap:20px;
}

.card{
background:white;
padding:15px;
border-radius:10px;
box-shadow:0 2px 8px rgba(0,0,0,0.1);
text-align:center;
}

.card img{
width:100%;
height:180px;
object-fit:cover;
border-radius:10px;
}

.card h3{
margin:10px 0;
}

.card p{
margin:8px 0;
}

button{
padding:10px 15px;
background:#0077ff;
color:white;
border:none;
border-radius:5px;
cursor:pointer;
}

button:hover{
background:#005ecc;
}

.cart{
margin-top:30px;
background:white;
padding:20px;
border-radius:10px;
}

.cart-item{
display:flex;
justify-content:space-between;
margin:10px 0;
}

footer{
text-align:center;
padding:20px;
background:#0077ff;
color:white;
margin-top:20px;
}

@media(max-width:768px){
nav{
flex-direction:column;
}
}
</style>
</head>

<body>

<header>
<h1>E-Commerce Product Catalog</h1>

<nav>
<input type="text" id="search" placeholder="Search Products">

<select id="category">
<option value="All">All Categories</option>
<option value="Electronics">Electronics</option>
<option value="Fashion">Fashion</option>
<option value="Books">Books</option>
</select>
</nav>
</header>

<div class="container">

<div class="products" id="productList"></div>

<div class="cart">
<h2>Shopping Cart</h2>
<div id="cartItems"></div>
<h3 id="total">Total: ₹0</h3>
</div>

</div>

<footer>
<p>© 2026 E-Commerce Catalog</p>
</footer>

<script>

const products=[

{
id:1,
name:"Laptop",
price:50000,
category:"Electronics",
image:"https://images.unsplash.com/photo-1496181133206-80ce9b88a853"
},

{
id:2,
name:"Smartphone",
price:25000,
category:"Electronics",
image:"https://images.unsplash.com/photo-1511707171634-5f897ff02aa9"
},

{
id:3,
name:"T-Shirt",
price:799,
category:"Fashion",
image:"https://images.unsplash.com/photo-1521572163474-6864f9cf17ab"
},

{
id:4,
name:"Jeans",
price:1499,
category:"Fashion",
image:"https://images.unsplash.com/photo-1541099649105-f69ad21f3246"
},

{
id:5,
name:"Java Programming",
price:699,
category:"Books",
image:"https://images.unsplash.com/photo-1512820790803-83ca734da794"
},

{
id:6,
name:"Python Guide",
price:899,
category:"Books",
image:"https://images.unsplash.com/photo-1481627834876-b7833e8f5570"
}

];

let cart=JSON.parse(localStorage.getItem("cart"))||[];

const productList=document.getElementById("productList");

function displayProducts(data){

productList.innerHTML="";

data.forEach(product=>{

productList.innerHTML+=`
<div class="card">

<img src="${product.image}" alt="${product.name}">

<h3>${product.name}</h3>

<p>Category: ${product.category}</p>

<p>₹${product.price}</p>

<button onclick="addToCart(${product.id})">
Add to Cart
</button>

</div>
`;

});

}

function addToCart(id){

const product=products.find(p=>p.id===id);

cart.push(product);

localStorage.setItem("cart",JSON.stringify(cart));

displayCart();

}

function removeCart(index){

cart.splice(index,1);

localStorage.setItem("cart",JSON.stringify(cart));

displayCart();

}

function displayCart(){

const cartItems=document.getElementById("cartItems");

let total=0;

cartItems.innerHTML="";

cart.forEach((item,index)=>{

total+=item.price;

cartItems.innerHTML+=`
<div class="cart-item">

<span>${item.name} - ₹${item.price}</span>

<button onclick="removeCart(${index})">
Remove
</button>

</div>
`;

});

document.getElementById("total").innerText=
"Total: ₹"+total;

}

document.getElementById("search")
.addEventListener("input",filterProducts);

document.getElementById("category")
.addEventListener("change",filterProducts);

function filterProducts(){

const search=
document.getElementById("search")
.value.toLowerCase();

const category=
document.getElementById("category")
.value;

let filtered=products.filter(product=>{

const matchName=
product.name.toLowerCase().includes(search);

const matchCategory=
category==="All" ||
product.category===category;

return matchName && matchCategory;

});

displayProducts(filtered);

}

displayProducts(products);
displayCart();

</script>

</body>
</html>