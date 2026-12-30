#!/usr/bin/env node
const fs=require('fs'),path=require('path');
const target=path.join(process.cwd(),process.argv[2]==='codex'?'.agents/skills/research-paper-writing':'.claude/skills/research-paper-writing');
fs.mkdirSync(path.dirname(target),{recursive:true});
fs.cpSync(path.join(__dirname,'..'),target,{recursive:true,filter:p=>!p.includes('node_modules')&&!p.endsWith('package.json')});
console.log('Installed to '+target);
