// =======================================
// Smart Lender JavaScript
// =======================================

const form = document.getElementById("loanForm");

if(form){

form.addEventListener("submit",function(e){

const button=document.querySelector(".btn-primary");

button.innerHTML="⏳ Predicting...";

button.disabled=true;

});

}

// =======================================
// Reset Button Animation
// =======================================

const resetBtn=document.querySelector(".btn-outline-light");

if(resetBtn){

resetBtn.addEventListener("click",function(){

setTimeout(()=>{

alert("Form Reset Successfully!");

},200);

});

}

// =======================================
// Input Validation
// =======================================

const numbers=document.querySelectorAll("input[type='number']");

numbers.forEach(function(input){

input.addEventListener("input",function(){

if(this.value<0){

this.value=0;

}

});

});

// =======================================
// Smooth Scroll
// =======================================

window.scrollTo({

top:0,

behavior:"smooth"

});