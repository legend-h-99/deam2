import { chromium } from "playwright";
import { writeFile } from "node:fs/promises";
import { resolve } from "node:path";

const output = resolve("public/docs/deem-official-data-summary.pdf");

const rows = [
  ["اسم الجمعية", "جمعية ديم للطفولة"],
  ["الاسم الإنجليزي", "Deem Childhood Association"],
  ["نوع المنظمة", "جمعية أهلية"],
  ["رقم الترخيص", "1000824700"],
  ["الرقم الوطني الموحد", "7052656068"],
  ["تاريخ الترخيص", "2025-11-20"],
  ["سريان الترخيص", "2029-11-20"],
  ["رقم قرار التسجيل", "ED035243"],
  ["تاريخ قرار التسجيل", "1447/05/30هـ"],
  ["رقم خطاب تشكيل المجلس", "PTEB035242"],
  ["تاريخ خطاب تشكيل المجلس", "1447/05/29هـ"],
  ["الجهة المشرفة", "وزارة الموارد البشرية والتنمية الاجتماعية"],
  ["التصنيف", "المجموعة الرابعة: الخدمات الاجتماعية"],
  ["المقر", "منطقة جازان - مدينة جازان"],
  ["رقم الجمعية", "0533083416"],
  ["البريد الإلكتروني", "info@deem.org.sa"],
  ["الحساب البنكي", "بنك البلاد"],
  ["آيبان الجمعية", "SA5915000999146236880016"],
];

const board = [
  ["عبدربه أحمد علي حكمي", "رئيس مجلس الإدارة"],
  ["فهد عبدالرحمن بن محمد حكمي", "نائب رئيس مجلس الإدارة"],
  ["يحيى محمد عبدالله حكمي", "عضو مجلس إدارة"],
  ["صالح محمد عثمان عريشي", "عضو مجلس إدارة"],
  ["رحمة حسن عبدالله راجحي", "عضو مجلس إدارة"],
];

const objectives = [
  "تأهيل متخصص في مجال مراحل الطفولة.",
  "تعزيز قدرات الطفل في الجوانب المعرفية والسلوكية.",
  "تقديم برامج ومجالات تربوية ومهارية للطفل.",
  "تمكين المربين والباحثين في تربية الطفل.",
  "توعية المجتمع بخصوص مراحل الطفولة وتحدياتها ومشكلاتها.",
];

const docs = [
  "ترخيص جمعية ديم",
  "قرار تسجيل جمعية ديم",
  "خطاب تشكيل مجلس الإدارة",
  "اللائحة الأساسية الحالية",
];

const html = `<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8" />
  <title>ملف البيانات الرسمية لجمعية ديم</title>
  <style>
    @page { size: A4; margin: 18mm; }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Arial", "Tahoma", sans-serif;
      color: #17313a;
      background: #fff;
      line-height: 1.7;
    }
    .cover {
      border: 2px solid #0d8b8b;
      border-radius: 18px;
      padding: 28px;
      background: linear-gradient(135deg, #f4fbfb, #fbf7ff);
      margin-bottom: 22px;
    }
    h1 {
      margin: 0 0 10px;
      color: #0c4a56;
      font-size: 30px;
    }
    h2 {
      margin: 24px 0 10px;
      color: #7b4aac;
      font-size: 20px;
      border-bottom: 1px solid #d9c7e8;
      padding-bottom: 8px;
    }
    p { margin: 0; }
    table {
      width: 100%;
      border-collapse: collapse;
      margin-top: 10px;
      page-break-inside: avoid;
    }
    th, td {
      border: 1px solid #d8e5e7;
      padding: 9px 11px;
      vertical-align: top;
      font-size: 13px;
    }
    th {
      width: 32%;
      background: #eef8f8;
      color: #0c4a56;
      text-align: right;
    }
    ul {
      margin: 8px 0 0;
      padding: 0 22px 0 0;
    }
    li { margin: 5px 0; }
    .note {
      margin-top: 18px;
      padding: 12px 14px;
      border-right: 5px solid #7b4aac;
      background: #fbf7ff;
      font-size: 12px;
    }
    .footer {
      margin-top: 24px;
      color: #637982;
      font-size: 11px;
      text-align: center;
    }
  </style>
</head>
<body>
  <section class="cover">
    <h1>ملف البيانات الرسمية لجمعية ديم للطفولة</h1>
    <p>ملخص مستخرج من ملفات الترخيص وقرار التسجيل وخطاب تشكيل مجلس الإدارة واللائحة الأساسية الحالية.</p>
    <p>تاريخ إعداد الملف: 15 يونيو 2026</p>
  </section>

  <h2>بيانات الجمعية</h2>
  <table>
    <tbody>
      ${rows.map(([label, value]) => `<tr><th>${label}</th><td>${value}</td></tr>`).join("")}
    </tbody>
  </table>

  <h2>أعضاء مجلس الإدارة</h2>
  <table>
    <tbody>
      ${board.map(([name, role]) => `<tr><th>${role}</th><td>${name}</td></tr>`).join("")}
    </tbody>
  </table>

  <h2>أهداف الجمعية حسب اللائحة الأساسية</h2>
  <ul>
    ${objectives.map((item) => `<li>${item}</li>`).join("")}
  </ul>

  <h2>الملفات الرسمية المرتبطة</h2>
  <ul>
    ${docs.map((item) => `<li>${item}</li>`).join("")}
  </ul>

  <div class="note">
    تم حجب أرقام الهوية الوطنية وأرقام الجوال الشخصية الخاصة بالأعضاء من هذا الملخص العام حفاظا على الخصوصية، مع بقاء الملفات الأصلية محفوظة ضمن وثائق الموقع.
  </div>

  <div class="footer">جمعية ديم للطفولة - ملف بيانات رسمي مختصر</div>
</body>
</html>`;

await writeFile(resolve("public/docs/deem-official-data-summary.html"), html, "utf8");

const browser = await chromium.launch();
const page = await browser.newPage();
await page.setContent(html, { waitUntil: "load" });
await page.pdf({
  path: output,
  format: "A4",
  printBackground: true,
  preferCSSPageSize: true,
});
await browser.close();

console.log(output);
