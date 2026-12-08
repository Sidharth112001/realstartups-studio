// node build_platform_doc.js spec.json out.docx
const fs=require('fs');const d=require('docx');
const S=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const F='Arial',W=9026; // A4 text width in DXA with 1-inch margins
const run=(t,o={})=>new d.TextRun({text:t,font:o.mono?'Consolas':F,size:o.size||22,bold:o.bold,color:o.color});
const para=(t,o={})=>new d.Paragraph({children:[run(t,o)],spacing:{after:o.after??120},...(o.p||{})});
const cell=(t,w,head)=>new d.TableCell({width:{size:w,type:d.WidthType.DXA},margins:{top:80,bottom:80,left:120,right:120},
  shading:head?{type:d.ShadingType.CLEAR,fill:'EFEFEF',color:'auto'}:undefined,children:[para(t,{bold:head,after:0})]});
const box={top:{style:d.BorderStyle.SINGLE,size:6,color:'BBBBBB',space:4},bottom:{style:d.BorderStyle.SINGLE,size:6,color:'BBBBBB',space:4},
  left:{style:d.BorderStyle.SINGLE,size:6,color:'BBBBBB',space:4},right:{style:d.BorderStyle.SINGLE,size:6,color:'BBBBBB',space:4}};
const kids=[para(S.title,{size:40,bold:true,p:{heading:d.HeadingLevel.TITLE}}),para(S.subtitle||'',{color:'666666',after:240})];
for(const sec of S.sections){
  kids.push(new d.Paragraph({heading:d.HeadingLevel.HEADING_1,children:[run(sec.heading,{size:30,bold:true})]}));
  for(const b of sec.blocks){
    if(b.h) kids.push(new d.Paragraph({heading:d.HeadingLevel.HEADING_2,children:[run(b.h,{size:24,bold:true})]}));
    if(b.p) kids.push(para(b.p));
    if(b.bullets) b.bullets.forEach(t=>kids.push(para(t,{p:{numbering:{reference:'b',level:0}},after:60})));
    if(b.check) b.check.forEach(t=>kids.push(para('☐  '+t,{after:80})));
    if(b.copy){ // ready-to-paste text: one paragraph per line, boxed, with an optional label and character count
      if(b.label) kids.push(para(b.label+(b.count?`  (${[...b.copy].length} characters)`:''),{bold:true,after:60}));
      b.copy.split('\n').forEach((l,i,a)=>kids.push(new d.Paragraph({border:box,shading:{type:d.ShadingType.CLEAR,fill:'F6F6F6',color:'auto'},
        spacing:{after:i==a.length-1?200:0},children:[run(l||' ',{mono:true,size:21})]})));}
    if(b.table){const cw=b.widths||[2700,W-2700];
      kids.push(new d.Table({width:{size:W,type:d.WidthType.DXA},columnWidths:cw,
        rows:b.table.map((r,i)=>new d.TableRow({children:r.map((t,j)=>cell(t,cw[j],i==0&&b.header))}))}),para('',{after:120}));}
  }
}
const hs=(sz)=>({run:{font:F,size:sz,bold:true},paragraph:{spacing:{before:240,after:120},keepNext:true}});
const doc=new d.Document({creator:'@therealstartups',title:S.title,
  styles:{default:{document:{run:{font:F,size:22}},title:{run:{font:F,size:40,bold:true},paragraph:{spacing:{before:0,after:60},keepNext:true}},
    heading1:hs(30),heading2:hs(24)}},
  numbering:{config:[{reference:'b',levels:[{level:0,format:d.LevelFormat.BULLET,text:'•',alignment:d.AlignmentType.LEFT,
    style:{paragraph:{indent:{left:540,hanging:270}}}}]}]},
  sections:[{properties:{page:{margin:{top:1440,bottom:1440,left:1440,right:1440}}},children:kids}]});
d.Packer.toBuffer(doc).then(b=>fs.writeFileSync(process.argv[3],b));
