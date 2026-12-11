(async function () {
  'use strict';
  await window.AeroAuth.ready;
  const session=window.AeroAuth.requireAuth();if(!session)return;
  const admin=session.role==='admin',member=admin||session.role==='user', $=id=>document.getElementById(id);
  const show=(id,value)=>$(id).classList.toggle('hidden',!value);
  $('workspaceLabel').textContent=admin?'Admin Workspace':member?'User Workspace':'Scenario Library';
  $('userRoleBadge').textContent=admin?'ADMIN':member?'USER':'GUEST · PREVIEW';if(admin)$('userRoleBadge').classList.add('admin');
  $('userEmailDisplay').textContent=member?session.email:'Observer Mode';
  $('roleInstructionText').textContent=admin?'Manage user access and run full simulation exercises.':member?'Select a simulation, configure voices and schedule playback.':'Watch a watermarked 25-second preview.';
  $('scn01DurationBadge').textContent=member?'FULL ACCESS · 02:30':'25-SECOND PREVIEW';
  $('btnLaunchScn01').textContent=member?'Open Simulation →':'Watch Preview →';
  show('workspaceOverview',member);show('adminManagementCard',admin);show('btnAccountReset',member&&session.passwordProvider);
  $('btnAccountReset').onclick=()=>window.AeroAuth.resetPassword(session.email);
  $('btnLogout').onclick=window.AeroAuth.logout;
  $('btnLaunchScn01').onclick=()=>{window.location.href='player.html?scenario=scn-01';};
  function clock(){$('liveSystemClock').textContent=new Date().toLocaleTimeString('en-GB',{hour12:false});}clock();setInterval(clock,1000);
  if(!admin)return;
  const collection=window.AeroFirebase.db.collection('users');
  let page=0,cursors=[null],last=null,busy=false;
  const info=message=>{$('userManagementStatus').textContent=message;};
  function lock(value){busy=value;for(const id of ['btnRefreshUsers','btnPreviousUsers','btnNextUsers','btnCloseUsers'])$(id).disabled=value;for(const b of $('userRows').querySelectorAll('button'))b.disabled=value;}
  function cell(row,value){const td=document.createElement('td');td.textContent=value;row.append(td);return td;}
  async function load(){if(busy)return;lock(true);info('Loading registered accounts…');$('userRows').replaceChildren();last=null;
    try{let q=collection.orderBy(window.firebase.firestore.FieldPath.documentId()).limit(50);if(cursors[page])q=q.startAfter(cursors[page]);const snap=await q.get({source:'server'});last=snap.docs.length===50?snap.docs.at(-1):null;
      for(const doc of snap.docs){const data=doc.data(),row=document.createElement('tr');const account=cell(row,data.email||doc.id);if(data.displayName){const small=document.createElement('small');small.textContent=data.displayName;account.append(small);}cell(row,data.role==='admin'?'Admin':data.role==='user'?'User':'Unrecognized');cell(row,data.active===true?'Active':'Inactive');const action=cell(row,'');
        if(data.role==='user'&&doc.id!==session.uid){const b=document.createElement('button');b.type='button';b.className='btn btn-outline-sm';b.textContent=data.active===true?'Suspend':'Activate';b.onclick=async()=>{if(busy||!window.confirm(`${b.textContent} access for ${data.email||doc.id}?`))return;lock(true);try{await collection.doc(doc.id).update({active:data.active!==true});lock(false);await load();info('Account access updated.');}catch(_){lock(false);info('Update rejected or unavailable. Refresh and try again.');}};action.append(b);}else action.textContent='Console managed';$('userRows').append(row);}
      info(snap.docs.length?`${snap.docs.length} accounts on this page.`:'No accounts on this page.');
    }catch(_){info('Could not load accounts. Check connection and Firestore permissions.');}
    finally{lock(false);$('userPageLabel').textContent=`Page ${page+1}`;$('btnPreviousUsers').disabled=page===0;$('btnNextUsers').disabled=!last;}
  }
  $('btnManageUsers').onclick=()=>{show('userManagement',true);show('scenarioGrid',false);load();};
  $('btnCloseUsers').onclick=()=>{show('userManagement',false);show('scenarioGrid',true);};
  $('btnRefreshUsers').onclick=()=>load();$('btnPreviousUsers').onclick=()=>{if(page>0&&!busy){page--;load();}};$('btnNextUsers').onclick=()=>{if(last&&!busy){cursors[page+1]=last;page++;load();}};
})();
