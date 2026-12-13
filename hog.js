// scikit-image HOG: unsigned gradients, hard orientation bins, L2-Hys blocks.
function hog(image) {
  const hist = new Float32Array(7*7*9);
  for(let y=0;y<28;y++) for(let x=0;x<28;x++) {
    const i=y*28+x, gy=y===0||y===27?0:Math.fround(image[i+28]-image[i-28]), gx=x===0||x===27?0:Math.fround(image[i+1]-image[i-1]);
    let a=Math.atan2(gy,gx)*180/Math.PI; a=(a+180)%180;
    const b=Math.min(8,Math.floor(a/20)), j=(Math.floor(y/4)*7+Math.floor(x/4))*9+b;
    hist[j]+=Math.hypot(gy,gx)/16;
  }
  const out=new Float32Array(1296); let p=0;
  for(let y=0;y<6;y++) for(let x=0;x<6;x++) {
    let v=[]; for(let dy=0;dy<2;dy++) for(let dx=0;dx<2;dx++) for(let b=0;b<9;b++) v.push(hist[((y+dy)*7+x+dx)*9+b]);
    let norm=Math.sqrt(v.reduce((s,a)=>s+a*a,0)+1e-10); v=v.map(a=>Math.min(.2,a/norm)); norm=Math.sqrt(v.reduce((s,a)=>s+a*a,0)+1e-10);
    for(const a of v) out[p++]=a/norm;
  } return out;
}
if(typeof module!=='undefined') module.exports=hog;
