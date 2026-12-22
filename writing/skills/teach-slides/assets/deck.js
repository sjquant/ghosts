// Use the same center and dimensions for drawing and routing. Trusted SVG markup only.
function actor(id,x,y,w,h){
 if(!id||![x,y,w,h].every(Number.isFinite)||w<=0||h<=0)throw Error('Invalid actor: '+id)
 return {id,x,y,w,h}
}
function connect(a,b,label,{axis='y',color='#62c5ff',offset=0,animate=true,size=19}={}){
 if(!a||!b||a.id===b.id||!label.trim()||!['x','y'].includes(axis))throw Error('Name both endpoints and the message')
 const vertical=axis==='y',len=vertical?'h':'w',cross=vertical?'w':'h',other=vertical?'x':'y'
 const dir=Math.sign(b[axis]-a[axis])
 const start=a[axis]+dir*a[len]/2,end=b[axis]-dir*b[len]/2
 if((end-start)*dir<20||Math.abs(offset)>=Math.min(a[cross],b[cross])/2)throw Error('No clear port: '+a.id+' → '+b.id)
 const u=a[other]+offset,v=b[other]+offset,mid=(start+end)/2
 const point=(p,q)=>vertical?[q,p]:[p,q]
 const [x,y]=point(end,v),[tx,ty]=point(mid,(u+v)/2)
 const d='M'+point(start,u)+' C'+point(mid,u)+' '+point(mid,v)+' '+point(end-dir*5,v)
 const angle=vertical?dir*90:dir>0?0:180
 return '<g data-from="'+a.id+'" data-to="'+b.id+'" fill="'+color+'">'+
 '<path d="'+d+'" stroke="'+color+'" stroke-width="3" fill="none" pathLength="1" class="'+(animate?'trace':'')+'"/>'+
 '<path transform="translate('+x+' '+y+') rotate('+angle+')" d="M0 0L-12 -6V6Z"/>'+
 '<text x="'+tx+'" y="'+ty+'" dy=".33em" font-size="'+size+'" text-anchor="middle" stroke="#090b10" stroke-width="8" paint-order="stroke">'+label+'</text></g>'
}
// Pass trusted author-written markup. A draw function returns [viewBox, SVG contents].
// A text-only beat takes one advance, just like a diagram.
function beat(kind,headline,line=''){
 return ['',headline,line,null,kind]
}
function present(slides){
 const $=s=>document.querySelector(s)
 let index=0
 function show(i){
  index=Math.min(slides.length-1,Math.max(0,i))
  const [,title,caption,draw,kind]=slides[index]
  const stage=$('main')
  if(kind)stage.dataset.beat=kind
  else delete stage.dataset.beat
  $('figure').hidden=!!kind
  $('p').hidden=!caption
  $('h1').textContent=title
  if(kind){
   $('figure').replaceChildren()
  }else{
   const [view,body]=draw(innerWidth<innerHeight)
   $('figure').innerHTML='<svg role="img" viewBox="'+view+'">'+body+'</svg>'
   $('svg').setAttribute('aria-label',title)
  }
  $('p').innerHTML=caption
  $('output').textContent=(index+1)+' / '+slides.length
  $('footer span').hidden=index!==0
  $('progress').value=(index+1)/slides.length
 }
 function move(i){
  if(i>=0 && i<slides.length && i!==index)show(i)
 }
 $('main').addEventListener('click',e=>{
  if(e.target.closest('footer,a,button,select,input,textarea,[contenteditable]') || !getSelection().isCollapsed)return
  move(index+(e.clientX<innerWidth*.25?-1:1))
 })
 addEventListener('keydown',e=>{
  if(e.altKey || e.ctrlKey || e.metaKey || e.target.closest?.('button,select,input,textarea,[contenteditable]'))return
  const target={' ':index+(e.shiftKey?-1:1),PageDown:index+1,PageUp:index-1,ArrowRight:index+1,ArrowLeft:index-1,Home:0,End:slides.length-1}[e.key]
  if(target!==undefined){e.preventDefault();if(!e.repeat)move(target)}
 })
 addEventListener('resize',()=>show(index))
 show(0)
}
