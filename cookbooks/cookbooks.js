/* Mark Talks Health — cookbook pages: buy buttons (Stripe via mth-checkout), look-inside lightbox, phone buy bar.
   A buy button:  <button class="btn" data-buy="book-cancer">…</button>
   Guests can buy: Stripe asks for the email and the account is made after payment. */
(function(){
  var BOOKS={
    "book-cancer":{ name:"The Anti-Cancer Diet", page:"/cookbooks/anti-cancer-diet", file:"book-cancer/The-Anti-Cancer-Diet.pdf", cover:"/media/cookbooks/anti-cancer/cover.webp", price:"$19", was:"$29" },
    "book-heart":{ name:"The Heart Disease Diet", page:"/cookbooks/heart-disease-diet", file:"book-heart/The-Heart-Disease-Diet.pdf", cover:"/media/cookbooks/heart/cover.webp", price:"$19", was:"$29" },
    "book-sugar":{ name:"The Diabetes Diet", page:"/cookbooks/diabetes-diet", file:"book-sugar/The-Diabetes-Diet.pdf", cover:"/media/cookbooks/sugar/cover.webp", price:"$19", was:"$29" },
    "book-gut":{ name:"The Gut Healing Diet", page:"/cookbooks/gut-healing-diet", file:"book-gut/The-Gut-Healing-Diet.pdf", cover:"/media/cookbooks/gut/cover.webp", price:"$19", was:"$29" },
    "book-glp1":{ name:"The GLP-1 High-Protein Diet", page:"/cookbooks/glp1-high-protein-diet", file:"book-glp1/The-GLP-1-High-Protein-Diet.pdf", cover:"/media/cookbooks/glp1/cover.webp", price:"$19", was:"$29" },
    "book-protein":{ name:"The High-Protein Dessert Book", page:"/cookbooks/high-protein-desserts", file:"book-protein/The-High-Protein-Dessert-Book.pdf", cover:"/media/cookbooks/protein/cover.webp", price:"$12", was:"$19" },
    "book-fiber":{ name:"Gut-Friendly Desserts", page:"/cookbooks/gut-friendly-desserts", file:"book-fiber/Gut-Friendly-Desserts.pdf", cover:"/media/cookbooks/fiber/cover.webp", price:"$12", was:"$19" },
    "book-comfort":{ name:"Weight Loss Comfort Food", page:"/cookbooks/weight-loss-comfort-food", file:"book-comfort/Weight-Loss-Comfort-Food.pdf", cover:"/media/cookbooks/comfort/cover.webp", price:"$12", was:"$19" },
    "book-desserts":{ name:"Over-the-Top Desserts", page:"/cookbooks/over-the-top-desserts", file:"book-desserts/Over-the-Top-Desserts.pdf", cover:"/media/cookbooks/over-desserts/cover.webp", price:"$19", was:"$29" },
    "book-savory":{ name:"Over-the-Top Comfort Food", page:"/cookbooks/over-the-top-comfort-food", file:"book-savory/Over-the-Top-Comfort-Food.pdf", cover:"/media/cookbooks/over-comfort/cover.webp", price:"$19", was:"$29" }
  };
  window.MTH_BOOKS=BOOKS;

  async function buy(k,btn){
    var old=btn&&btn.innerHTML;
    if(btn){ btn.disabled=true; btn.textContent="Opening secure checkout…"; }
    try{
      await MTH.ready;
      if(MTH.user&&MTH.owns(k)){ location.href="/cookbooks/#mine"; return; }
      MTH.track&&MTH.track("checkout",k);
      var j=await MTH.fn("mth-checkout",{ product:k, return_base:location.origin+"/cookbooks/" });
      if(j&&j.already){ location.href="/cookbooks/#mine"; return; }
      if(j&&j.url){ location.href=j.url; return; }
      throw new Error((j&&(j.message||j.error))||"no url");
    }catch(e){
      console.warn("[cookbook] checkout",e);
      if(btn){ btn.disabled=false; btn.innerHTML=old; }
      alert("Checkout couldn't open. Please check your connection and try again.");
    }
  }
  document.addEventListener("click",function(e){
    var b=e.target.closest("[data-buy]"); if(b){ e.preventDefault(); buy(b.getAttribute("data-buy"),b); return; }
    var z=e.target.closest("[data-zoom]"); if(z){ var lb=document.querySelector(".cb-lb"); if(lb){ lb.querySelector("img").src=z.getAttribute("data-zoom"); lb.classList.add("on"); } return; }
    if(e.target.closest(".cb-lb")){ document.querySelector(".cb-lb").classList.remove("on"); }
    var a=e.target.closest("[data-slide]"); if(a){ var row=document.querySelector(".cb-inside"); if(row) row.scrollBy({ left:(a.getAttribute("data-slide")==="next"?1:-1)*row.clientWidth*.8, behavior:"smooth" }); }
  });
  document.addEventListener("keydown",function(e){ if(e.key==="Escape"){ var lb=document.querySelector(".cb-lb.on"); if(lb) lb.classList.remove("on"); } });

  /* phone buy bar: shows once the hero's buy button scrolls away */
  window.addEventListener("DOMContentLoaded",function(){
    var bar=document.querySelector(".cb-sticky"), hero=document.querySelector("[data-hero-buy]"), end=document.querySelector("#get");
    if(!bar||!hero||!("IntersectionObserver" in window)) return;
    var heroOut=false, endIn=false, set=function(){ bar.classList.toggle("on",heroOut&&!endIn); };
    new IntersectionObserver(function(es){ heroOut=!es[0].isIntersecting; set(); }).observe(hero);
    if(end) new IntersectionObserver(function(es){ endIn=es[0].isIntersecting; set(); }).observe(end);
    var y=document.getElementById("y"); if(y) y.textContent=new Date().getFullYear();
  });

  /* signed URL for a book the member owns (course-files bucket, readable only by owners) */
  window.MTH_BOOK_URL=async function(k){
    await MTH.ready; var B=BOOKS[k]; if(!B||!MTH.user||!MTH.owns(k)) return null;
    var r=await MTH.sb.storage.from("course-files").createSignedUrl(B.file,3600,{ download:B.name+" - Mark Talks Health.pdf" });
    return r&&r.data?r.data.signedUrl:null;
  };
})();
