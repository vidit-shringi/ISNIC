const read=id=>document.getElementById(id).value.trim().toLowerCase()
const valid=s=>/^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$/.test(s)
document.querySelector('#name').oninput=()=>document.querySelector('#preview').textContent=(read('name')||'my-lab')+'.projects.internshield.in'
document.querySelector('form').onsubmit=e=>{
  e.preventDefault()
  const name=read('name'), target=read('target'), owner=read('owner')
  const error=document.querySelector('#error')
  if(!valid(name)||['admin','www','api','mail','login','support','internshield','isnic','ims','auth','accounts','security'].includes(name)||name.startsWith('xn--')){
    error.textContent='Choose a non-reserved name using letters, digits and internal hyphens.'
    return
  }
  const parts=target.split('.')
  if(parts.length<3||!parts.every(valid)||!['pages.dev','github.io','vercel.app','netlify.app'].includes(parts.slice(-2).join('.'))){
    error.textContent='Enter a project hostname on pages.dev, github.io, vercel.app or netlify.app.'
    return
  }
  if(!valid(owner)||owner.includes('--')){error.textContent='Check your GitHub username.';return}
  const data=new URLSearchParams({filename:'domains/'+name+'.json',value:JSON.stringify({owner,target},null,2)+'\n'})
  location.assign('https://github.com/vidit-shringi/ISNIC/new/main?'+data)
}
