/**
 * 짤 제목 심사 → 구글 시트 자동 저장 (Apps Script 웹 앱)
 *
 * 설치:
 * 1. 시트 "짤 제목 심사 데이터" 열기 → 확장 프로그램 → Apps Script
 * 2. 이 파일 내용을 통째로 붙여넣고 저장
 * 3. 배포 → 새 배포 → 유형: 웹 앱
 *    - 실행 계정: 나
 *    - 액세스 권한: 모든 사용자
 * 4. 권한 허용 후 나오는 "웹 앱 URL"(…/exec)을 Claude에게 전달
 *
 * 페이지는 제목 하나를 평가할 때마다 한 줄을 보낸다. 같은 세션·같은 제목이 여러 줄이면 마지막 줄이 최종 답.
 */
const SHEET_ID = '176Z4sTUJdwu07lIFH2tfK4eFVn1zXXBj0UmHiww3rA4';
const TAB = 'v3 응답';
const RATINGS = ['웃김', '괜찮음', '별로'];
const CTAB = '댓글';

function clip(v, n) {
  const s = String(v == null ? '' : v).slice(0, n);
  return /^[=+\-@]/.test(s) ? "'" + s : s;  // 수식으로 해석되지 않게
}

function doPost(e) {
  let d;
  try { d = JSON.parse(e.postData.contents); } catch (err) { return out({ ok: false, error: 'bad json' }); }
  if (d.type === 'comment') return addComment(d);
  if (d.type === 'quiz') return addQuiz(d);
  if (d.type === 'htype') return addType(d);
  if (d.type === 'hbonus') return addBonus(d);
  if (d.type === 'hfive') return addFive(d);
  if (d.type === 'dictfb') return addDictFb(d);
  if (!/^[A-Z]\d{2,3}$/.test(d.id || '') || RATINGS.indexOf(d.r) < 0) return out({ ok: false, error: 'bad row' });
  const lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    SpreadsheetApp.openById(SHEET_ID).getSheetByName(TAB).appendRow([
      new Date(), clip(d.nick, 20), clip(d.sid, 12), d.id, d.id[0],
      clip(d.img, 12), clip(d.cap, 60), d.r, clip(d.why, 12), clip(d.memo, 200),
      Number(d.pos) || '', Number(d.sec) || '',
      Number(d.age) || '', clip(d.gender, 8), clip(d.from, 20), d.seen ? 1 : 0, Number(d.round) || 1, Number(d.len) || '', clip(d.sugg, 60)
    ]);
  } finally { lock.releaseLock(); }
  return out({ ok: true });
}

// 판이 끝난 뒤 보여 줄 집계: 제목별 응답 수, 웃김 수, 최근 한마디 (욕설 걸러서)
const BAD = /(시발|씨발|ㅅㅂ|병신|ㅂㅅ|좆|존나|개새|새끼|미친놈|미친년|느금|니애미|애미|애비|틀딱|한남|김치녀|장애|fuck|shit)/i;
// 판이 끝난 뒤 다는 댓글: 닉네임만 받는다 (실명·연락처 없음)
function addComment(d) {
  const txt = String(d.text || '').trim(), nick = String(d.cnick || '').trim() || '익명';
  if (!/^[A-Z]\d{2,3}$/.test(d.id || '') || !txt || txt.length > 100) return out({ ok: false, error: 'bad comment' });
  if (BAD.test(txt) || BAD.test(nick)) return out({ ok: false, error: 'blocked' });
  const lock = LockService.getScriptLock(); lock.waitLock(30000);
  try {
    const ss = SpreadsheetApp.openById(SHEET_ID);
    const sh = ss.getSheetByName(CTAB) || ss.insertSheet(CTAB);
    if (sh.getLastRow() === 0) sh.appendRow(['시각', '제목 ID', '닉네임', '댓글', '세션', '짤']);
    sh.appendRow([new Date(), d.id, clip(nick, 12), clip(txt, 100), clip(d.sid, 12), clip(d.img, 12)]);
  } finally { lock.releaseLock(); }
  try { CacheService.getScriptCache().remove('stats'); } catch (err) {}
  return out({ ok: true });
}

// 판 끝난 뒤 AI 맞히기 게임 기록
function addQuiz(d) {
  if (!/^[A-Z]\d{2,3}$/.test(d.h || '') || !/^[A-Z]\d{2,3}$/.test(d.a || '')) return out({ ok: false, error: 'bad quiz' });
  const lock = LockService.getScriptLock(); lock.waitLock(30000);
  try {
    const ss = SpreadsheetApp.openById(SHEET_ID);
    const sh = ss.getSheetByName('맞히기') || ss.insertSheet('맞히기');
    if (sh.getLastRow() === 0) sh.appendRow(['시각', '세션', '짤', '사람 제목 ID', 'AI 제목 ID', '고른 ID', '정답', '나이', '성별']);
    sh.appendRow([new Date(), clip(d.sid, 12), clip(d.img, 12), d.h, d.a, clip(d.pick, 6), d.ok ? 1 : 0, Number(d.age) || '', clip(d.gender, 8)]);
  } finally { lock.releaseLock(); }
  return out({ ok: true });
}

// 유머 유형 테스트 (속은 조건 짝 고르기): 사진 하나 고를 때마다 한 줄. pick = 고른 조건 글자, 0 = 둘 다 별로
function addType(d) {
  const C = /^[PQRTMWVU]$/;  // V·U: 새 조건 자리
  if (!/^fr_\d{3}$/.test(d.img || '') || !C.test(d.lc || '') || !C.test(d.rc || '') || (d.mc && !C.test(d.mc)) || !(C.test(d.pick || '') || d.pick === '0')) return out({ ok: false, error: 'bad type row' });
  const lock = LockService.getScriptLock(); lock.waitLock(30000);
  try {
    const ss = SpreadsheetApp.openById(SHEET_ID);
    const sh = ss.getSheetByName('유형 테스트') || ss.insertSheet('유형 테스트');
    if (sh.getLastRow() === 0) sh.appendRow(['시각', '세션', '짤', '왼쪽 조건', '오른쪽 조건', '고른 조건', '왼쪽 유형', '오른쪽 유형', '순서', '초', '나이', '성별', '경로']);
    sh.appendRow([new Date(), clip(d.sid, 12), d.img, d.lc, d.rc, d.pick, Number(d.lt) || 0, Number(d.rt) || 0,
      Number(d.pos) || '', Number(d.sec) || '', Number(d.age) || '', clip(d.gender, 8), clip(d.from, 20),
      d.mc || '', Number(d.mt) || 0]);  // 가운데 보기 (3개 보기부터)
  } finally { lock.releaseLock(); }
  return out({ ok: true });
}

// 유형 테스트 2판 (수정 21): 새 사진 40장, 조건 P·K·J·J2·J3 중 셋, 가장 재밌음 + 가장 별로 + 말투 어색 표시
function addFive(d) {
  const C = /^(P|K|J|J2|J3)$/;
  const tone = String(d.awk || '').split(',').filter(x => x);
  if (!/^[A-Za-z0-9_]{3,20}$/.test(d.img || '') || !C.test(d.lc || '') || !C.test(d.mc || '') || !C.test(d.rc || '') ||
      !(C.test(d.best || '') || d.best === '0') || (d.worst && !C.test(d.worst)) || tone.some(x => !C.test(x))) return out({ ok: false, error: 'bad five row' });
  const lock = LockService.getScriptLock(); lock.waitLock(30000);
  try {
    const ss = SpreadsheetApp.openById(SHEET_ID);
    const sh = ss.getSheetByName('유형 테스트 2') || ss.insertSheet('유형 테스트 2');
    if (sh.getLastRow() === 0) sh.appendRow(['시각', '세션', '짤', '왼쪽 조건', '가운데 조건', '오른쪽 조건', '가장 재밌음', '가장 별로', '말투 어색', '왼쪽 유형', '가운데 유형', '오른쪽 유형', '순서', '초', '나이', '성별', '경로']);
    sh.appendRow([new Date(), clip(d.sid, 12), d.img, d.lc, d.mc, d.rc, d.best, d.worst || '', tone.join(','),
      Number(d.lt) || 0, Number(d.mt) || 0, Number(d.rt) || 0, Number(d.pos) || '', Number(d.sec) || '',
      Number(d.age) || '', clip(d.gender, 8), clip(d.from, 20)]);
  } finally { lock.releaseLock(); }
  return out({ ok: true });
}

// 유형 테스트 결과 화면의 추천 제목 O/X (1등 유형 3개 + 다른 유형 2개 섞음)
function addBonus(d) {
  if (!/^fr_\d{3}$/.test(d.img || '') || [0, 1].indexOf(Number(d.liked)) < 0) return out({ ok: false, error: 'bad bonus row' });
  const lock = LockService.getScriptLock(); lock.waitLock(30000);
  try {
    const ss = SpreadsheetApp.openById(SHEET_ID);
    const sh = ss.getSheetByName('유형 추천') || ss.insertSheet('유형 추천');
    if (sh.getLastRow() === 0) sh.appendRow(['시각', '세션', '짤', '제목 유형', '1등 유형', '깐깐형', 'O(1)/X(0)', '순서', '나이', '성별', '경로']);
    sh.appendRow([new Date(), clip(d.sid, 12), d.img, Number(d.ct) || 0, Number(d.top) || 0, Number(d.strict) ? 1 : 0, Number(d.liked),
      Number(d.pos) || '', Number(d.age) || '', clip(d.gender, 8), clip(d.from, 20)]);
  } finally { lock.releaseLock(); }
  return out({ ok: true });
}

function doGet(e) {
  if (!e || !e.parameter || !e.parameter.stats) return out({ ok: true, msg: 'alive' });
  const cache = CacheService.getScriptCache();
  const hit = cache.get('stats');
  if (hit) return ContentService.createTextOutput(hit).setMimeType(ContentService.MimeType.JSON);
  const rows = SpreadsheetApp.openById(SHEET_ID).getSheetByName(TAB).getDataRange().getValues();
  const last = {};  // 세션+제목별 마지막 답
  for (let i = 1; i < rows.length; i++) {
    const r = rows[i]; if (!r[3] || /^A9/.test(r[3])) continue;
    last[r[2] + '|' + r[3]] = { id: r[3], r: r[7], memo: String(r[9] || ''), t: i };
  }
  const st = {};
  Object.keys(last).forEach(k => {
    const x = last[k]; const s = st[x.id] || (st[x.id] = { n: 0, f: 0, c: [] });
    s.n++; if (x.r === '웃김') s.f++;
  });
  const ct = SpreadsheetApp.openById(SHEET_ID).getSheetByName(CTAB);
  if (ct) {
    const cr = ct.getDataRange().getValues();
    for (let i = cr.length - 1; i >= 1; i--) {
      const id = cr[i][1], nick = String(cr[i][2] || '익명'), txt = String(cr[i][3] || '');
      if (!id || BAD.test(txt) || BAD.test(nick)) continue;
      const s = st[id] || (st[id] = { n: 0, f: 0, c: [] });
      if (s.c.length < 5) s.c.push([nick, txt]);
    }
  }
  const json = JSON.stringify({ ok: true, stats: st });
  try { cache.put('stats', json, 60); } catch (err) {}
  return ContentService.createTextOutput(json).setMimeType(ContentService.MimeType.JSON);
}

function out(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

// ── 매일 백업: 시트 전체를 드라이브에 사본으로 저장 (폴더 "짤 제목 백업") ──
// 설치: Apps Script 편집기에서 installBackupTrigger 를 한 번 실행 (권한 허용)
function dailyBackup() {
  const ss = SpreadsheetApp.openById(SHEET_ID);
  const it = DriveApp.getFoldersByName('짤 제목 백업');
  const folder = it.hasNext() ? it.next() : DriveApp.createFolder('짤 제목 백업');
  const name = '짤 제목 심사 백업 ' + Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyy-MM-dd');
  DriveApp.getFileById(ss.getId()).makeCopy(name, folder);
}
function installBackupTrigger() {
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === 'dailyBackup').forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('dailyBackup').timeBased().everyDays(1).atHour(4).inTimezone('Asia/Seoul').create();
}


// 어휘·밈 사전 피드백 (/dict/): 단어별 맞아요·좀 달라요·이제 안 써요, 한 줄 의견, 빠진 말 제보. 이름·연락처는 받지 않는다
function addDictFb(d) {
  const V = /^(ok|diff|old|new)$/;
  const word = String(d.word || '').trim(), note = String(d.note || '').trim();
  if (!V.test(d.vote || '') || !word || word.length > 40 || note.length > 200) return out({ ok: false, error: 'bad dict row' });
  if (BAD.test(word) || BAD.test(note)) return out({ ok: false, error: 'blocked' });
  const lock = LockService.getScriptLock(); lock.waitLock(30000);
  try {
    const ss = SpreadsheetApp.openById(SHEET_ID);
    const sh = ss.getSheetByName('사전 피드백') || ss.insertSheet('사전 피드백');
    if (sh.getLastRow() === 0) sh.appendRow(['시각', '세션', '단어', '의견', '한 줄', '분야']);
    const label = { ok: '맞아요', diff: '좀 달라요', old: '이제 안 써요', new: '빠진 말 제보' }[d.vote];
    sh.appendRow([new Date(), clip(d.sid, 12), clip(word, 40), label, clip(note, 200), clip(d.sec, 30)]);
  } finally { lock.releaseLock(); }
  return out({ ok: true });
}
