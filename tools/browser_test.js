/* 在浏览器页面上下文一次性跑完交互闭环（含音标/例句展示） */
(function(){
  var R = [];
  function log(label, cond, extra){ R.push((cond?'PASS':'FAIL')+' | '+label+(extra?' | '+extra:'')); }
  function $(id){ return document.getElementById(id); }
  function click(el){ if(el && el.onclick) el.onclick(); }

  // 0. 重置为干净状态
  S.words = BUILTIN.words.slice(); S.progress = {}; S.log = {};
  S.pwd = '000000'; S.dailyGoal = 10; S.scope = 'all'; save();

  // 1. 锁定页
  tempUnlocked=false; renderLock();
  log('锁定页可见', !$('lockView').classList.contains('hidden'));
  log('默认目标10词', S.dailyGoal===10, '实际 '+S.dailyGoal);
  log('未完成目标不能进桌面', !canEnterDesktop() && $('unlockAction').classList.contains('hidden'));

  // 2. 错误密码
  $('pwdInput').value='9999';
  click($('unlockBtn'));
  log('错误密码有提示', /密码错误/.test($('pwdMsg').textContent), $('pwdMsg').textContent);

  // 3. 正确密码（临时解锁）
  $('pwdInput').value='000000';
  click($('unlockBtn'));
  log('正确密码解锁', /正确/.test($('pwdMsg').textContent), $('pwdMsg').textContent);
  log('临时解锁后可进桌面', tempUnlocked && canEnterDesktop() && !$('unlockAction').classList.contains('hidden'));
  log('提示注明息屏失效', /息屏/.test($('unlockHint').textContent), $('unlockHint').textContent);

  // 3a. 修改密码：必须先验证旧密码
  var m = $('setMsg');
  $('oldPwd').value='111111'; $('newPwd').value='123456';
  click($('setPwdBtn'));
  log('旧密码错误则拒绝修改', S.pwd==='000000' && /当前密码不正确/.test(m.textContent), 'pwd='+S.pwd+' msg='+m.textContent);
  $('oldPwd').value='000000'; $('newPwd').value='';
  click($('setPwdBtn'));
  log('新密码为空则拒绝', S.pwd==='000000' && /不能为空/.test(m.textContent), m.textContent);
  $('oldPwd').value='000000'; $('newPwd').value='123456';
  click($('setPwdBtn'));
  log('验证旧密码后可改新密码', S.pwd==='123456' && /成功/.test(m.textContent), 'pwd='+S.pwd+' msg='+m.textContent);
  S.pwd='000000'; // 还原，避免影响后续断言

  // 3b. 息屏 -> 亮屏，临时解锁失效
  onScreenOff();
  log('息屏后临时解锁失效', !tempUnlocked && !canEnterDesktop() && $('unlockAction').classList.contains('hidden'));
  onScreenOn();
  log('亮屏回到锁定页', !$('lockView').classList.contains('hidden'));

  // 4. 进入学习
  click($('startBtn'));
  log('学习页可见', !$('studyView').classList.contains('hidden'));
  log('第1词为balance', $('recallWord').textContent==='balance', $('recallWord').textContent);
  log('步骤①主动回忆', !$('stepRecall').classList.contains('hidden'));
  log('回忆页显示音标', /美/.test($('recallPhonetic').innerHTML) && /英/.test($('recallPhonetic').innerHTML), $('recallPhonetic').textContent);
  log('回忆页显示阶段标签', $('recallStage').textContent.length>0, $('recallStage').textContent);

  // 5. 揭示答案
  click($('recallDone'));
  log('步骤②揭示答案', !$('stepReveal').classList.contains('hidden'));
  log('显示中文释义', $('revealMeaning').textContent.length>0, $('revealMeaning').textContent);
  log('揭示页显示音标', /美/.test($('revealPhonetic').innerHTML));
  log('揭示页显示例句', /例句/.test($('revealExamples').innerHTML) && $('revealExamples').children.length>0, '例句数 '+$('revealExamples').children.length);

  // 6. 自评完全说对
  var b5=document.querySelector('#stepReveal button[data-grade="5"]');
  click(b5);
  log('步骤③选择题出现', !$('stepQuiz').classList.contains('hidden'));
  log('生成4个选项', $('quizOpts').children.length===4, '实际 '+$('quizOpts').children.length);
  log('选择题显示音标', /\//.test($('quizQ').innerHTML));
  log('记忆曲线已记录', prog('balance').rep===1 && prog('balance').interval===1, JSON.stringify(prog('balance')));

  // 7. 找一个错误选项点击
  var wrongOpt=null;
  Array.prototype.forEach.call($('quizOpts').children,function(c){ if(c.textContent!==current.meaning && !wrongOpt) wrongOpt=c; });
  wrongOpt.onclick();
  log('答错有明显提示', /答错了/.test($('quizMsg').textContent), $('quizMsg').textContent);
  log('答错显示正确答案', $('quizMsg').textContent.indexOf(current.meaning)>=0);
  log('答后显示例句巩固', $('quizExample').children.length>0, '例句数 '+$('quizExample').children.length);
  log('今日进度+1', (S.log[today()]||{}).done===1, JSON.stringify(S.log[today()]));

  // 8. 下一词
  click($('quizNext'));
  log('进入第2词', $('recallWord').textContent!=='balance', $('recallWord').textContent);

  // 9. 词库/设置页
  click($('toMenuBtn'));
  log('菜单页可见', !$('menuView').classList.contains('hidden'));
  log('概览总词数4984', $('ovTotal').textContent==='4984', $('ovTotal').textContent);
  log('分阶段统计正确', $('ovMine').textContent==='143' && $('ovKet').textContent==='1719' && $('ovPet').textContent==='1469' && $('ovJunior').textContent==='323' && $('ovSenior').textContent==='1116' && $('ovFce').textContent==='214',
      [$('ovMine').textContent,$('ovKet').textContent,$('ovPet').textContent,$('ovJunior').textContent,$('ovSenior').textContent,$('ovFce').textContent].join('/'));
  log('预览带音标', /\//.test($('ovList').innerHTML));

  // 10. 分阶段范围切换
  $('scopeSel').value='junior'; $('scopeSel').onchange();
  var jq=pickToday();
  log('切到初中范围生效', S.scope==='junior' && jq.length>0 && jq.every(function(x){return x.source==='junior';}), '实际 '+jq.length+' 词');
  $('scopeSel').value='all'; $('scopeSel').onchange();

  // 11. 导入新词（模拟后续拍照加词，保留音标例句）
  document.querySelector('.tab[data-tab="import"]').onclick();
  var before=S.words.length;
  $('importText').value=JSON.stringify({words:[{word:'resilient',meaning:'有韧性的',phonetic:'rɪˈzɪliənt',examples:[{en:'She is resilient.',cn:'她很有韧性。'}]}]});
  click($('importBtn'));
  log('导入新词成功', S.words.length===before+1, '从'+before+'到'+S.words.length);
  log('导入有成功提示', /成功导入/.test($('importMsg').textContent), $('importMsg').textContent);
  var last=S.words[S.words.length-1];
  log('导入保留音标', last.phonetic==='rɪˈzɪliənt', last.phonetic);
  log('导入保留例句', last.examples && last.examples.length===1, JSON.stringify(last.examples));

  // 12. 完成当天目标 -> 永久解锁当日 -> 进入桌面 -> 息屏仍保持
  S.log[today()]={done:S.dailyGoal}; save(); renderLock();
  log('达标后可进桌面', isDayDone() && canEnterDesktop() && !$('unlockAction').classList.contains('hidden'));
  log('达标提示今日有效', /今天/.test($('unlockHint').textContent), $('unlockHint').textContent);
  log('进入桌面被允许', goDesktop()===true && window.__wordlockGoDesktop===true);
  onScreenOff();
  log('息屏后当日解锁仍有效', isDayDone() && canEnterDesktop() && !$('unlockAction').classList.contains('hidden'));

  return R.join('\n');
})()
