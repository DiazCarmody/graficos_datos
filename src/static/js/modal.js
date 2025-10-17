const open = document.getElementById("open");
const open2 = document.getElementById("open2");
const open3 = document.getElementById("open3");
const open4 = document.getElementById("open4");
const open5 = document.getElementById("open5");
const open6 = document.getElementById("open6");
const open7 = document.getElementById("open7");
const modal_container = document.getElementById("modal_container");
const modal_container2 = document.getElementById("modal_container2");
const modal_container3 = document.getElementById("modal_container3");
const modal_container4 = document.getElementById("modal_container4");
const modal_container5 = document.getElementById("modal_container5");
const modal_container6 = document.getElementById("modal_container6");
const modal_container7 = document.getElementById("modal_container7");
const close = document.getElementById("close");
const close2 = document.getElementById("close2");
const close3 = document.getElementById("close3");
const close4 = document.getElementById("close4");
const close5 = document.getElementById("close5");
const close6 = document.getElementById("close6");
const close7 = document.getElementById("close7");
/*Open de modal */
/*if("click" = open)*/
open.addEventListener("click", ()=> {
  modal_container2.classList.remove("show");
  modal_container3.classList.remove("show");
  modal_container4.classList.remove("show");
  modal_container5.classList.remove("show");
  modal_container6.classList.remove("show");
  modal_container7.classList.remove("show"); 
  modal_container.classList.add("show");
});
open2.addEventListener("click", ()=> {
  modal_container.classList.remove("show");
  modal_container3.classList.remove("show");
  modal_container4.classList.remove("show");
  modal_container5.classList.remove("show");
  modal_container6.classList.remove("show");
  modal_container7.classList.remove("show");
  modal_container2.classList.add("show");
});
open3.addEventListener("click", ()=> {
  modal_container2.classList.remove("show");
  modal_container.classList.remove("show");
  modal_container4.classList.remove("show");
  modal_container5.classList.remove("show");
  modal_container6.classList.remove("show");
  modal_container7.classList.remove("show");
  modal_container3.classList.add("show");
});
open4.addEventListener("click", ()=> {
  modal_container2.classList.remove("show");
  modal_container3.classList.remove("show");
  modal_container.classList.remove("show");
  modal_container5.classList.remove("show");
  modal_container6.classList.remove("show");
  modal_container7.classList.remove("show");
  modal_container4.classList.add("show");
});
open5.addEventListener("click", ()=> {
  modal_container2.classList.remove("show");
  modal_container3.classList.remove("show");
  modal_container4.classList.remove("show");
  modal_container.classList.remove("show");
  modal_container6.classList.remove("show");
  modal_container7.classList.remove("show");
  modal_container5.classList.add("show");
});
open6.addEventListener("click", ()=> {
  modal_container2.classList.remove("show");
  modal_container3.classList.remove("show");
  modal_container4.classList.remove("show");
  modal_container5.classList.remove("show");
  modal_container.classList.remove("show");
  modal_container7.classList.remove("show");
  modal_container6.classList.add("show");
});
open7.addEventListener("click", ()=> {
  modal_container2.classList.remove("show");
  modal_container3.classList.remove("show");
  modal_container4.classList.remove("show");
  modal_container5.classList.remove("show");
  modal_container6.classList.remove("show");
  modal_container.classList.remove("show");
  modal_container7.classList.add("show");
});
/*fin Open de modal */
/* Close de modal*/
close.addEventListener("click", ()=> {
  modal_container.classList.remove("show");
});
close2.addEventListener("click", ()=> {
  modal_container2.classList.remove("show");
});
close3.addEventListener("click", ()=> {
  modal_container3.classList.remove("show");
});
close4.addEventListener("click", ()=> {
  modal_container4.classList.remove("show");
});
close5.addEventListener("click", ()=> {
  modal_container5.classList.remove("show");
});
close6.addEventListener("click", ()=> {
  modal_container6.classList.remove("show");
});
close7.addEventListener("click", ()=> {
  modal_container7.classList.remove("show");
});
/* Close de modal*/