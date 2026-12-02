/**
 * Email yourself a daily list of overdue invoices from a Google Sheet.
 * Sheet "Invoices": data from row 4, columns A..L =
 * Invoice # | Client ID | Project ID | Issue date | Due date | Amount | Paid date | Paid amount | Client name | Balance | Status | Days overdue
 * Setup: Extensions > Apps Script, paste, save, Run once and allow access,
 * then Triggers > add trigger for emailOverdueSummary > Time-driven > Day timer.
 */
function emailOverdueSummary() {
  const sheet = SpreadsheetApp.getActive().getSheetByName('Invoices');
  const lastRow = sheet.getLastRow();
  if (lastRow < 4) return;
  const rows = sheet.getRange(4, 1, lastRow - 3, 12).getValues();
  const overdue = rows.filter(r => r[10] === 'Overdue');
  if (overdue.length === 0) return;
  const lines = overdue.map(r => r[0] + ' | ' + r[8] + ' | balance ' + r[9] + ' | ' + r[11] + ' days overdue');
  GmailApp.sendEmail(Session.getActiveUser().getEmail(), overdue.length + ' overdue invoice(s)', lines.join('\n'));
}