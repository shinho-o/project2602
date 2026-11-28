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

function clip(v, n) {
  const s = String(v == null ? '' : v).slice(0, n);
  return /^[=+\-@]/.test(s) ? "'" + s : s;  // 수식으로 해석되지 않게
}

function doPost(e) {
  let d;
  try { d = JSON.parse(e.postData.contents); } catch (err) { return out({ ok: false, error: 'bad json' }); }
  if (!/^[VFA]\d{2,3}$/.test(d.id || '') || RATINGS.indexOf(d.r) < 0) return out({ ok: false, error: 'bad row' });
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    SpreadsheetApp.openById(SHEET_ID).getSheetByName(TAB).appendRow([
      new Date(), clip(d.nick, 20), clip(d.sid, 12), d.id, d.id[0],
      clip(d.img, 12), clip(d.cap, 60), d.r, clip(d.why, 10), clip(d.memo, 80),
      Number(d.pos) || '', Number(d.sec) || ''
    ]);
  } finally { lock.releaseLock(); }
  return out({ ok: true });
}

function doGet() { return out({ ok: true, msg: 'alive' }); }

function out(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
