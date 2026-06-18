import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import {
  ArrowLeft,
  BookOpen,
  CalendarDays,
  Camera,
  CheckCircle2,
  ChevronLeft,
  Clock3,
  Download,
  Eye,
  FileCheck2,
  FileText,
  Gavel,
  HeartHandshake,
  Landmark,
  LockKeyhole,
  Mail,
  MapPin,
  Menu,
  MessageCircle,
  Phone,
  ShieldCheck,
  Sparkles,
  Target,
  User,
  UsersRound,
  X,
} from "lucide-react";
import { toast } from "sonner";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog";
import { Input } from "@/components/ui/input";
import {
  Select,
  SelectContent,
  SelectGroup,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Separator } from "@/components/ui/separator";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Toaster } from "@/components/ui/sonner";
import "./styles.css";

const nav = [
  ["الرئيسية", "home"],
  ["عن الجمعية", "about"],
  ["برامجنا", "programs"],
  ["الحوكمة", "governance"],
  ["المركز الإعلامي", "media"],
  ["شراكات", "partners"],
  ["تواصل معنا", "contact"],
];

const associationContact = {
  phone: "0533083416",
  email: "info@deem.org.sa",
  bank: "بنك البلاد",
  iban: "SA5915000999146236880016",
  social: [
    ["انستقرام", "deem.kids"],
    ["تويتر", "Deemkids"],
    ["تيك توك", "deem.kids"],
    ["سناب", "deem.kids"],
  ],
};

const officialData = {
  associationName: "جمعية ديم للطفولة",
  englishName: "Deem Childhood Association",
  licenseNumber: "1000824700",
  unifiedNationalNumber: "7052656068",
  licenseDate: "2025-11-20",
  licenseExpiry: "2029-11-20",
  registrationDecisionNumber: "ED035243",
  registrationDecisionDate: "1447/05/30هـ",
  boardLetterNumber: "PTEB035242",
  boardLetterDate: "1447/05/29هـ",
  organizationType: "جمعية أهلية",
  supervisingEntity: "وزارة الموارد البشرية والتنمية الاجتماعية",
  category: "المجموعة الرابعة: الخدمات الاجتماعية",
  headquarters: "منطقة جازان - مدينة جازان",
  scope: "حسب ما تحدده اللائحة الأساسية",
};

const bylawObjectives = [
  "تأهيل متخصص في مجال مراحل الطفولة.",
  "تعزيز قدرات الطفل في الجوانب المعرفية والسلوكية.",
  "تقديم برامج ومجالات تربوية ومهارية للطفل.",
  "تمكين المربين والباحثين في تربية الطفل.",
  "توعية المجتمع بخصوص مراحل الطفولة وتحدياتها ومشكلاتها.",
];

const bylawStructure = [
  ["الجمعية العمومية", "أعلى جهة داخل الجمعية وتمارس اختصاصات الاعتماد والانتخاب والرقابة."],
  ["مجلس الإدارة", "يتولى إدارة الجمعية وتحقيق أغراضها واعتماد الخطط واللوائح والأنظمة الداخلية."],
  ["اللجان المؤقتة", "لجان تشكلها الجمعية العمومية أو مجلس الإدارة وتحدد اختصاصاتها ومهامها."],
  ["الجهاز التنفيذي", "مسؤول عن تنفيذ الأعمال اليومية والبرامج واللوائح المعتمدة."],
];

const bylawMembershipRules = [
  ["أنواع العضوية", "عضوية شرفية، عضوية عادية، وعضوية فخرية وفق اللائحة."],
  ["اشتراك العضو العادي", "200 ريال سنويا وفق النص المستخرج من اللائحة."],
  ["حقوق العضو", "التصويت في الجمعية العمومية، تلقي معلومات النشاط، الاطلاع على المحاضر، والدعوة لاجتماع غير عادي وفق الضوابط."],
  ["عضوية الداعم", "ترتبط بدعم مالي أو عيني وفق ضوابط اللائحة، مع حقوق محددة في التصويت والاطلاع."],
  ["فقد العضوية", "قد تفقد العضوية بالانسحاب أو الوفاة أو فقد شرط العضوية أو التأخر عن السداد أو الإضرار بالجمعية."],
];

const bylawGovernanceRules = [
  ["اجتماع الجمعية العمومية", "تعقد الجمعية العمومية العادية مرة واحدة على الأقل سنويا، ويمكن عقد اجتماع غير عادي بطلب نظامي."],
  ["دعوة الاجتماعات", "تتضمن الدعوة جدول الأعمال ومكان وموعد الاجتماع، وترسل وفق المدد النظامية."],
  ["محاضر الاجتماعات", "تزود الجهة المختصة بصورة من محاضر اجتماع الجمعية العمومية خلال خمسة عشر يوما من تاريخ الاجتماع."],
  ["مجلس الإدارة", "لا يقل عدد أعضاء المجلس عن خمسة ولا يزيد على ثلاثة عشر، ولا يزيد عن 50% من عدد أعضاء الجمعية العمومية."],
  ["مدة المجلس", "مدة دورة مجلس الإدارة أربع سنوات وفق اللائحة وخطاب التشكيل."],
  ["اجتماعات المجلس", "يعقد مجلس الإدارة اجتماعات دورية منتظمة لا تقل عن أربعة اجتماعات في السنة."],
];

const bylawFinanceRules = [
  ["موارد الجمعية", "رسوم العضوية، الصدقات والهبات والوصايا، الزكاة إن كانت ضمن النشاط، الإيرادات، الإعانات، عوائد الاستثمار، الممتلكات، وما يخصصه صندوق الدعم."],
  ["السنة المالية", "تبدأ من 1 يناير وتنتهي في 31 ديسمبر، مع سنة أولى تبدأ من تاريخ الترخيص حتى ديسمبر."],
  ["مكافحة غسل الأموال", "تحتفظ الجمعية بسجلات ومستندات وبيانات أعضاء الجمعية والمؤسسين ومجلس الإدارة وفق المدد النظامية."],
  ["الحساب البنكي", "تودع أموال الجمعية في حساب بنكي باسم الجمعية، ويكون الصرف وفق قرارات وصلاحيات معتمدة."],
  ["المراجع الخارجي", "تتعاقد الجمعية مع مراجع حسابات خارجي مرخص وتزود المركز بالقوائم خلال المدد النظامية."],
  ["السجلات", "سجل العضوية، محاضر الجمعية العمومية، محاضر مجلس الإدارة، المستفيدين، الموظفين، الممتلكات، الإيصالات، الصرف، الاشتراكات، وأي سجلات لازمة."],
];

const officialDocs = [
  ["ترخيص جمعية ديم", "رقم الترخيص 1000824700", FileCheck2, "/docs/deem-license.pdf"],
  ["قرار تسجيل جمعية ديم", "رقم الصادر ED035243", Landmark, "/docs/deem-registration-decision.pdf"],
  ["خطاب تشكيل مجلس الإدارة", "رقم الصادر PTEB035242", UsersRound, "/docs/deem-board-formation-letter.pdf"],
  ["اللائحة الأساسية الحالية", "35 صفحة", FileText, "/docs/deem-current-basic-bylaw.pdf"],
  ["ملف البيانات الرسمية", "ملخص PDF مستخرج", FileText, "/docs/deem-official-data-summary.pdf"],
];

const goals = [
  ["الرؤية", "أن تكون ديم نموذجا وطنيا في تمكين الطفولة وبناء بيئات آمنة ومحفزة للنمو.", Eye],
  ["الرسالة", "تمكين الأطفال وأسرهم عبر برامج نوعية وشراكات فاعلة وخدمات مستدامة تحفظ الكرامة وتعزز الفرص.", Sparkles],
  ["أهدافنا", "تعزيز النمو الصحي والنفسي للأطفال، تحسين فرص التعليم، تنمية المهارات، وحماية الطفل.", Target],
];

const strategyPillars = [
  ["تمكين الطفل", "توسيع البرامج التعليمية والنفسية والاجتماعية للوصول إلى 22,000 مستفيد سنويا.", BookOpen],
  ["تعزيز الأسرة", "بناء مسارات إرشاد أسري وتوعية مجتمعية تساعد الأسر على توفير بيئة آمنة.", UsersRound],
  ["حوكمة الأثر", "قياس نتائج البرامج بمؤشرات واضحة وربط التقارير بالتحسين المستمر.", ShieldCheck],
  ["الشراكات المستدامة", "تفعيل شراكات نوعية مع الجهات الداعمة والمجتمعية لتوسيع نطاق المبادرات.", HeartHandshake],
];

const programs = [
  ["برنامج اللعب والتعلم", "تنمية المهارات المعرفية والاجتماعية لدى الأطفال من خلال اللعب الهادف.", "1,860 طفل"],
  ["برنامج التعليم والدعم الأكاديمي", "دعم التحصيل الدراسي وتوفير المهارات الأساسية للتعلم.", "32 مدرسة"],
  ["برنامج الإرشاد الأسري", "دعم الأسرة في بناء بيئة إيجابية وآمنة للنمو.", "52 ورشة"],
  ["برنامج الصحة النفسية", "تعزيز الوعي والدعم النفسي للأطفال واليافعين.", "740 جلسة"],
  ["برنامج الحقيبة المدرسية", "توفير أدوات التعلم للأطفال الأكثر احتياجا.", "3,400 حقيبة"],
  ["برنامج الطفل الرقمي", "توعية الأطفال بالاستخدام الآمن للتقنية والإنترنت.", "18 مدرسة"],
];

const stats = [
  ["18,420", "مستفيد خلال العام"],
  ["92%", "نسبة رضا المستفيدين"],
  ["36", "برنامج ومبادرة"],
  ["1,280", "متطوع وعضو"],
];

const gallery = [
  "ورشة مهارات القراءة",
  "لقاء الأسر المستفيدة",
  "توزيع حقائب تعليمية",
  "برنامج الطفل الرقمي",
  "ركن الرسم والإبداع",
  "جلسة دعم أسري",
];

const news = [
  ["ورشة مهارات الحياة للأطفال", "30 مايو 2026", "نفذت الجمعية ورشة تفاعلية لتنمية مهارات الحياة للأطفال في مدينة الرياض."],
  ["شراكة مجتمعية جديدة", "22 مايو 2026", "وقعت الجمعية اتفاقية شراكة مع إحدى الجهات لدعم برامج الطفولة."],
  ["ملتقى دعم الأسرة", "15 مايو 2026", "نظمت الجمعية ملتقى لدعم وتمكين الأسر ضمن برنامج الإرشاد الأسري."],
  ["مبادرة معا نحو طفولتهم", "05 مايو 2026", "أطلقت الجمعية مبادرة توعوية لحماية الطفل ورفع مستوى الوعي المجتمعي."],
];

const companies = [
  ["stc", "/partners/stc-logo.svg", "مساندة رقمية واتصالات", "stc-logo.svg"],
  ["SABIC", "/partners/sabic-logo.svg", "برامج مسؤولية اجتماعية", "sabic-logo.svg"],
  ["Aramco", "/partners/aramco-logo.svg", "مبادرات مجتمعية", "aramco-logo.svg"],
  ["Al Rajhi Bank", "/partners/alrajhi-bank-logo.svg", "تمكين مالي مجتمعي", "alrajhi-bank-logo.svg"],
  ["Mobily", "/partners/mobily-logo.svg", "دعم تقني وتوعوي", "mobily-logo.svg"],
];

const linkedPlatforms = [
  ["المركز الوطني لتنمية القطاع غير الربحي", "/nc-nonprofit.png", "جهة تنظيمية وإشرافية للقطاع غير الربحي في المملكة.", "مرجعية تنظيمية"],
  ["منصة إحسان", "/ehsan.jpeg", "منصة وطنية مرتبطة بالعمل الخيري والتكاملات المجتمعية.", "تكامل وطني"],
];

const PAGE_UPDATE_DATE = "09 يونيو 2026";

const siteUpdates = [
  ["تحديث شامل لكل الصفحات", PAGE_UPDATE_DATE, "مراجعة الصفحات الداخلية وتوحيد التبويبات وحالة التحديث."],
  ["تحديث صفحات العضوية", PAGE_UPDATE_DATE, "إضافة أعضاء الجمعية وأعضاء الجمعية العمومية من الملفات الرسمية مع حجب البيانات الشخصية."],
  ["تحديث قسم الشراكات", PAGE_UPDATE_DATE, "إبراز منصة إحسان والمركز الوطني وإضافة أسماء صور الشراكات."],
  ["تحديث صفحات الحوكمة", PAGE_UPDATE_DATE, "إضافة سجلات اعتماد وملاحظات متابعة لكل صفحة حوكمة وتقارير."],
];

const featureStrip = [
  ["حوكمة وشفافية", ShieldCheck],
  ["برامج نوعية", BookOpen],
  ["شراكات فاعلة", HeartHandshake],
  ["أثر مستدام", UsersRound],
];

const governance = [
  ["ترخيص جمعية ديم", "رقم 1000824700", FileCheck2, "/docs/deem-license.pdf"],
  ["قرار تسجيل جمعية ديم", "رقم ED035243", Landmark, "/docs/deem-registration-decision.pdf"],
  ["خطاب تشكيل مجلس الإدارة", "رقم PTEB035242", UsersRound, "/docs/deem-board-formation-letter.pdf"],
  ["اللائحة الأساسية الحالية", "35 صفحة", FileText, "/docs/deem-current-basic-bylaw.pdf"],
];

const governanceDisclosureItems = [
  ["إفصاح الحوكمة", "governance-disclosure", "93%", "آخر تحديث: يونيو 2026", "28 إفصاح منشور و18 ملاحظة مغلقة ضمن خطة التحسين."],
  ["التقارير", "reports", "9 ملفات", "تقرير سنوي ومالي وأثر", "تقارير أداء البرامج، مؤشرات المستفيدين، وملخصات المراجعة."],
  ["الخطط", "plans", "2026 - 2028", "مراجعة ربع سنوية", "خطة استراتيجية وتشغيلية وتحول رقمي وقياس أثر."],
  ["القوائم المالية", "financial-statements", "متطلبات اللائحة", "السنة المالية والسجلات", "متطلبات مالية مستخرجة من اللائحة الأساسية وتشمل الموارد والقوائم والمراجع."],
  ["اللائحة الأساسية", "basic-bylaw", "نسخة 1.3", "معتمدة ومنشورة", "أهداف الجمعية، العضوية، صلاحيات المجلس، وآليات الاجتماع."],
  ["اللوائح والسياسات", "policies", "14 سياسة", "11 سياسة منشورة", "سياسات الخصوصية، تعارض المصالح، الصلاحيات، وحفظ السجلات."],
  ["النموذج الشامل", "comprehensive-model", "14 قسما", "جاهز للعرض", "نموذج يجمع بيانات الجمعية والحوكمة والبرامج والتقارير في ملف واحد."],
  ["محاضر الجمعية", "assembly-minutes", "9 محاضر", "7 محاضر منشورة", "محاضر الجمعية العمومية واللجان مع ملخص القرارات والمتابعة."],
];

const governanceUpdates = [
  ["تحديث إفصاح الحوكمة", "09 يونيو 2026", "إضافة بطاقات الإفصاح، التقارير، الخطط، القوائم، اللوائح، والمحاضر."],
  ["تحديث صفحات الحوكمة", "09 يونيو 2026", "إظهار آخر تحديثات الصفحة داخل كل صفحة حوكمة وتقارير."],
  ["تحديث ملفات PDF", "15 يونيو 2026", "استبدال ملفات العرض بترخيص الجمعية وقرار التسجيل وخطاب المجلس واللائحة الأساسية الحالية."],
];

const partnershipUpdates = [
  ["تحديث صور الشراكات", "09 يونيو 2026", "إضافة خمس صور محلية بأسماء واضحة لكل شراكة."],
  ["إبراز المنصات الوطنية", "09 يونيو 2026", "إظهار المركز الوطني ومنصة إحسان في الصفحة الرئيسية."],
  ["تحديث بيانات الشراكات", "09 يونيو 2026", "إضافة أسماء الصور وسجل تحديثات الشراكات في الصفحة الداخلية."],
];

const members = [
  ["عبدربه أحمد علي حكمي", "رئيس مجلس الإدارة", "خطاب تشكيل المجلس رقم PTEB035242"],
  ["فهد عبدالرحمن بن محمد حكمي", "نائب رئيس مجلس الإدارة", "خطاب تشكيل المجلس رقم PTEB035242"],
  ["يحيى محمد عبدالله حكمي", "عضو مجلس إدارة", "خطاب تشكيل المجلس رقم PTEB035242"],
  ["صالح محمد عثمان عريشي", "عضو مجلس إدارة", "خطاب تشكيل المجلس رقم PTEB035242"],
  ["رحمة حسن عبدالله راجحي", "عضو مجلس إدارة", "خطاب تشكيل المجلس رقم PTEB035242"],
];

const associationMembers = [
  ["هناء علي عبده لطيفي", "عضو مؤسس", "بيانات الهوية والجوال محفوظة في الملف الرسمي", "اللائحة الأساسية", "منشور"],
  ["يسرى حافظ محمد حكمي", "عضو مؤسس", "بيانات الهوية والجوال محفوظة في الملف الرسمي", "اللائحة الأساسية", "منشور"],
  ["عبدالوهاب بوشمل علي حكمي", "عضو مؤسس", "بيانات الهوية والجوال محفوظة في الملف الرسمي", "اللائحة الأساسية", "منشور"],
  ["صالح محمد عثمان عريشي", "عضو مؤسس / عضو مجلس", "بيانات الهوية والجوال محفوظة في الملف الرسمي", "اللائحة وخطاب المجلس", "منشور"],
  ["رحمة حسن عبدالله راجحي", "عضو مؤسس / عضو مجلس", "بيانات الهوية والجوال محفوظة في الملف الرسمي", "اللائحة وخطاب المجلس", "منشور"],
  ["فهد عبدالرحمن بن محمد حكمي", "عضو مؤسس / نائب الرئيس", "بيانات الهوية والجوال محفوظة في الملف الرسمي", "اللائحة وخطاب المجلس", "منشور"],
  ["عبدربه أحمد علي حكمي", "عضو مؤسس / رئيس المجلس", "بيانات الهوية والجوال محفوظة في الملف الرسمي", "اللائحة وخطاب المجلس", "منشور"],
  ["يحيى محمد عبدالله حكمي", "عضو مؤسس / عضو مجلس", "بيانات الهوية والجوال محفوظة في الملف الرسمي", "اللائحة وخطاب المجلس", "منشور"],
];

const generalAssemblyMembers = [
  ["عبدربه أحمد علي حكمي", "عضو جمعية عمومية ومجلس إدارة", "الدورة الأولى", "صوت وفق ضوابط اللائحة"],
  ["فهد عبدالرحمن بن محمد حكمي", "عضو جمعية عمومية ومجلس إدارة", "الدورة الأولى", "صوت وفق ضوابط اللائحة"],
  ["يحيى محمد عبدالله حكمي", "عضو جمعية عمومية ومجلس إدارة", "الدورة الأولى", "صوت وفق ضوابط اللائحة"],
  ["صالح محمد عثمان عريشي", "عضو جمعية عمومية ومجلس إدارة", "الدورة الأولى", "صوت وفق ضوابط اللائحة"],
  ["رحمة حسن عبدالله راجحي", "عضو جمعية عمومية ومجلس إدارة", "الدورة الأولى", "صوت وفق ضوابط اللائحة"],
  ["الأعضاء المؤسسون", "أعضاء جمعية عمومية", "بحسب اللائحة الأساسية", "بيانات الهوية غير معروضة"],
];

const sectionDirectory = [
  ["بيانات الجمعية", "association-data"],
  ["أعضاء الجمعية", "association-members"],
  ["أعضاء مجلس الإدارة", "board"],
  ["الجمعية العمومية", "general-assembly"],
  ["أعضاء الجمعية العمومية", "general-assembly-members"],
  ["الرؤية والرسالة والاستراتيجية", "vision-mission-strategy"],
  ["الحوكمة", "governance"],
  ["إفصاح الحوكمة", "governance-disclosure"],
  ["التقارير", "reports"],
  ["الخطط", "plans"],
  ["القوائم المالية", "financial-statements"],
  ["اللائحة الأساسية", "basic-bylaw"],
  ["اللوائح والسياسات", "policies"],
  ["النموذج الشامل", "comprehensive-model"],
  ["محاضر الجمعية", "assembly-minutes"],
  ["الشراكات", "partnerships"],
];

const documentTitles = {
  "/docs/deem-license.pdf": ["ترخيص جمعية ديم", "رقم الترخيص 1000824700", FileCheck2],
  "/docs/deem-registration-decision.pdf": ["قرار تسجيل جمعية ديم", "رقم الصادر ED035243", Landmark],
  "/docs/deem-board-formation-letter.pdf": ["خطاب تشكيل مجلس الإدارة", "رقم الصادر PTEB035242", UsersRound],
  "/docs/deem-current-basic-bylaw.pdf": ["اللائحة الأساسية الحالية", "35 صفحة", FileText],
  "/docs/deem-official-data-summary.pdf": ["ملف البيانات الرسمية", "ملخص PDF مستخرج", FileText],
};

const subPages = {
  "association-data": {
    title: "بيانات الجمعية",
    intro: "بيانات تأسيسية مستخرجة من ملفات الترخيص وقرار التسجيل واللائحة الأساسية المرفوعة للموقع.",
    cards: [["اسم الجمعية", officialData.associationName], ["رقم الترخيص", officialData.licenseNumber], ["الرقم الوطني الموحد", officialData.unifiedNationalNumber], ["المقر الرئيسي", officialData.headquarters]],
    rows: [
      ["الاسم الإنجليزي", officialData.englishName],
      ["نوع المنظمة", officialData.organizationType],
      ["الجهة المشرفة", officialData.supervisingEntity],
      ["التصنيف", officialData.category],
      ["تاريخ الترخيص", officialData.licenseDate],
      ["سريان الترخيص حتى", officialData.licenseExpiry],
      ["رقم قرار التسجيل", officialData.registrationDecisionNumber],
      ["تاريخ قرار التسجيل", officialData.registrationDecisionDate],
      ["رقم خطاب تشكيل المجلس", officialData.boardLetterNumber],
      ["تاريخ خطاب تشكيل المجلس", officialData.boardLetterDate],
      ["البريد الرسمي", associationContact.email],
      ["رقم الجمعية", associationContact.phone],
      ["الحساب البنكي", associationContact.bank],
      ["آيبان الجمعية", associationContact.iban],
      ["حسابات التواصل", associationContact.social.map(([platform, handle]) => `${platform}: ${handle}`).join(" - ")],
      ["الفئة المستفيدة", "الأطفال من 3 إلى 14 سنة وأسرهم"],
      ["آخر تحديث للبيانات", "يونيو 2026"],
    ],
    docs: officialDocs.map(([, , , href]) => href),
  },
  about: {
    title: "عن جمعية ديم للطفولة",
    intro: "صفحة تعريفية تفصيلية تعرض النشأة، نطاق العمل، المستفيدين، والبيانات الرسمية المستخرجة من ملفات الجمعية.",
    cards: [
      ["رقم الترخيص", officialData.licenseNumber],
      ["الرقم الوطني الموحد", officialData.unifiedNationalNumber],
      ["النطاق الجغرافي", officialData.headquarters],
      ["الفئات المستفيدة", "الأطفال من 3 إلى 14 سنة وأسرهم"],
      ["عدد المستفيدين", "18,420 مستفيد خلال العام"],
    ],
    rows: members.map(([name, role, bio]) => [name, `${role} - ${bio}`]),
  },
  "association-members": {
    title: "أعضاء الجمعية",
    intro: "صفحة تعرض أعضاء الجمعية المؤسسين والمرتبطين بالملفات الرسمية، مع حجب أرقام الهوية الوطنية والجوال مراعاة للخصوصية.",
    cards: [["الأعضاء المؤسسون", "11 عضوا في اللائحة الأساسية"], ["أنواع العضوية", "شرفية، عادية، فخرية"], ["اشتراك العضوية", "200 ريال سنويا للعضو العادي"], ["البيانات المحجوبة", "أرقام الهوية والجوال لا تعرض علنا"]],
    rows: associationMembers.map(([name, type, committee, city, status]) => [name, `${type} - ${committee} - المصدر: ${city} - الحالة: ${status}`]),
    updates: [["استبدال بيانات الأعضاء", "15 يونيو 2026", "مستخرج من اللائحة"], ["حجب بيانات الهوية", "15 يونيو 2026", "حماية خصوصية"], ["ربط ملف اللائحة", "15 يونيو 2026", "مكتمل"]],
    docs: ["/docs/deem-current-basic-bylaw.pdf", "/docs/deem-registration-decision.pdf", "/docs/deem-official-data-summary.pdf"],
  },
  board: {
    title: "أعضاء مجلس الإدارة",
    intro: "قائمة أعضاء مجلس الإدارة وفق خطاب تشكيل المجلس المرفوع للموقع، مع بيانات الدورة الأولى.",
    cards: members.map(([name, role, bio]) => [name, `${role} - ${bio}`]),
    rows: [["رقم خطاب تشكيل المجلس", officialData.boardLetterNumber], ["تاريخ الخطاب", officialData.boardLetterDate], ["مدة الدورة", "4 سنوات من تاريخ الخطاب"], ["عدد أعضاء المجلس", "5 أعضاء"], ["رقم الترخيص المرتبط", officialData.licenseNumber]],
    docs: ["/docs/deem-board-formation-letter.pdf", "/docs/deem-license.pdf"],
  },
  "general-assembly": {
    title: "الجمعية العمومية",
    intro: "صفحة تعرض اختصاصات الجمعية العمومية وآليات الاجتماعات والتصويت كما وردت في اللائحة الأساسية الحالية.",
    cards: [["الاختصاص", "اعتماد التقارير والقوائم والخطط"], ["الاجتماع العادي", "مرة واحدة على الأقل سنويا"], ["الاجتماع غير العادي", "بطلب نظامي وفق اللائحة"], ["محاضر الاجتماعات", "تزود للجهة المختصة خلال 15 يوما"]],
    rows: bylawGovernanceRules,
    docs: ["/docs/deem-current-basic-bylaw.pdf", "/docs/deem-registration-decision.pdf", "/docs/deem-official-data-summary.pdf"],
  },
  "general-assembly-members": {
    title: "أعضاء الجمعية العمومية",
    intro: "صفحة تعرض الأعضاء الظاهرين في الملفات الرسمية وصفاتهم العامة، مع حجب بيانات الهوية الوطنية والجوال.",
    cards: [["الأعضاء الظاهرون في المجلس", "5 أعضاء"], ["المؤسسون في اللائحة", "11 اسما"], ["أهلية التصويت", "وفق نوع العضوية واللائحة"], ["خصوصية البيانات", "الهويات وأرقام الجوال محجوبة"]],
    rows: generalAssemblyMembers.map(([name, role, attendance, vote]) => [name, `${role} - الحضور: ${attendance} - ${vote}`]),
    updates: [["استبدال بيانات الجمعية العمومية", "15 يونيو 2026", "وفق اللائحة وخطاب المجلس"], ["حجب البيانات الشخصية", "15 يونيو 2026", "مكتمل"], ["تفعيل ملف اللائحة", "15 يونيو 2026", "منشور"]],
    docs: ["/docs/deem-current-basic-bylaw.pdf", "/docs/deem-board-formation-letter.pdf", "/docs/deem-official-data-summary.pdf"],
  },
  "vision-mission-strategy": {
    title: "الرؤية والرسالة والاستراتيجية",
    intro: "صفحة تجمع الرؤية والرسالة الحالية مع أهداف الجمعية الرسمية المستخرجة من اللائحة الأساسية.",
    cards: [
      ["الرؤية", "أن تكون ديم نموذجا وطنيا في تمكين الطفولة وبناء بيئات آمنة ومحفزة للنمو."],
      ["الرسالة", "تمكين الأطفال وأسرهم عبر برامج نوعية وشراكات فاعلة وخدمات مستدامة تحفظ الكرامة وتعزز الفرص."],
      ["أهداف اللائحة", "خمسة أهداف رسمية مرتبطة بالطفولة والتربية والتوعية."],
      ["النطاق", officialData.headquarters],
    ],
    rows: bylawObjectives.map((objective, index) => [`هدف ${index + 1}`, objective]),
    docs: ["/docs/deem-current-basic-bylaw.pdf", "/docs/deem-license.pdf", "/docs/deem-official-data-summary.pdf"],
  },
  programs: {
    title: "برامج ومبادرات ديم",
    intro: "قائمة برامج مبنية على أهداف اللائحة الأساسية في التأهيل والتربية والتوعية وتمكين الطفل والأسرة.",
    cards: programs.map(([title, body, count]) => [title, `${body} المستهدف التشغيلي: ${count}`]),
    rows: bylawObjectives.map((objective, index) => [`ارتباط نظامي ${index + 1}`, objective]),
    docs: ["/docs/deem-current-basic-bylaw.pdf"],
  },
  governance: {
    title: "الحوكمة والإفصاح",
    intro: "مركز وثائق يعرض ملفات الجمعية الرسمية المرفوعة: الترخيص، قرار التسجيل، خطاب المجلس، واللائحة الأساسية.",
    cards: officialDocs.map(([title, meta]) => [title, meta]),
    rows: [["رقم الترخيص", officialData.licenseNumber], ["الرقم الوطني الموحد", officialData.unifiedNationalNumber], ["رقم قرار التسجيل", officialData.registrationDecisionNumber], ["رقم خطاب المجلس", officialData.boardLetterNumber], ["سريان الترخيص", `حتى ${officialData.licenseExpiry}`]],
    docs: officialDocs.map(([, , , href]) => href),
  },
  "governance-disclosure": {
    title: "إفصاح الحوكمة",
    intro: "إفصاحات حوكمة مستخرجة من اللائحة الأساسية وتشمل النشر، التقرير السنوي، السجلات، والرقابة.",
    cards: [["التقرير السنوي", "يتضمن بيانات المجلس واللجان والاجتماعات والعقود"], ["النشر الإلكتروني", "نشر القوائم والتقارير في موقع الجمعية"], ["إدارة السجلات", "سجلات عضوية ومحاضر وممتلكات ومستفيدين"], ["مكافحة غسل الأموال", "التزام بسجلات ووثائق وفق النظام"]],
    rows: [["الإفصاح السنوي", "يشمل أسماء أعضاء المجلس واللجان ومؤهلاتهم وخبراتهم وعدد الاجتماعات"], ["القوائم المالية", "تعرض على الجمعية العمومية ثم تزود للمركز وتنشر في الموقع"], ["التقارير الدورية", "تقرير دوري يرفع لمجلس الإدارة مرة كل ثلاثة أشهر"], ["السجلات النظامية", "عضوية، محاضر، موظفون، مستفيدون، ممتلكات، إيصالات، صرف، اشتراكات"], ["الاحتفاظ بالبيانات", "تحتفظ الجمعية بالسجلات والمستندات وفق المدد النظامية"]],
    updates: [["استخراج إفصاحات الحوكمة", "15 يونيو 2026", "من اللائحة الأساسية"], ["استبدال الملفات", "15 يونيو 2026", "مكتمل"], ["تفعيل الروابط", "15 يونيو 2026", "منشور"]],
    docs: ["/docs/deem-current-basic-bylaw.pdf", "/docs/deem-license.pdf", "/docs/deem-official-data-summary.pdf"],
  },
  media: {
    title: "المركز الإعلامي",
    intro: "أخبار، فعاليات، وإعلانات دورية عن برامج جمعية ديم للطفولة.",
    cards: news.map(([title, date, excerpt]) => [title, `${date} - ${excerpt}`]),
    rows: [["البيانات الصحفية", "14 خبر"], ["الفعاليات السنوية", "22 فعالية"], ["النشرات البريدية", "9 نشرات"], ["صور المعرض", "68 صورة"]],
  },
  partners: {
    title: "الشراكات والتكاملات",
    intro: "صفحة محدثة تعرض شراكات مساهمة في التوعية والتمكين التقني وتنفيذ المبادرات المجتمعية، مع أسماء صور الشراكات والمنصات البارزة.",
    cards: [
      ...linkedPlatforms.map(([name, , body, tag]) => [name, `${tag} - ${body}`]),
      ...companies.map(([company, , role, imageName]) => [company, `${role} - اسم الصورة: ${imageName}`]),
    ],
    rows: [["شراكات تقنية", "3 شراكات"], ["شراكات وطنية", "5 شراكات"], ["مذكرات تعاون", "11 مذكرة"], ["مبادرات مشتركة", "7 مبادرات"], ["صور الشراكات", "5 ملفات SVG محلية"], ["منصات بارزة", "المركز الوطني ومنصة إحسان"]],
    updates: [["تحديث صور الشراكات", "09 يونيو 2026", "منشور"], ["إبراز المنصات الوطنية", "09 يونيو 2026", "مكتمل"], ["توحيد تسمية القسم", "09 يونيو 2026", "مكتمل"]],
    docs: ["/docs/deem-license.pdf", "/docs/deem-current-basic-bylaw.pdf", "/docs/deem-official-data-summary.pdf"],
  },
  partnerships: {
    title: "الشراكات",
    intro: "شراكات وجهات مرتبطة بدعم البرامج والتوعية والتمكين التقني وتنفيذ المبادرات، مع إبراز الجهات الوطنية والمنصات المتاحة.",
    cards: [
      ...linkedPlatforms.map(([name, , body, tag]) => [name, `${tag} - ${body}`]),
      ...companies.map(([company, , role, imageName]) => [company, `${role} - اسم الصورة: ${imageName}`]),
    ],
    rows: [["عدد الشراكات", "11 شراكة"], ["مبادرات مشتركة", "7 مبادرات"], ["مجالات التعاون", "تقنية، تعليم، صحة نفسية، توعية"], ["آخر اتفاقية", "مايو 2026"], ["ملفات الصور", "stc, sabic, aramco, alrajhi, mobily"], ["آخر تحديث", "09 يونيو 2026"]],
    updates: [["تحديث بيانات الشراكات", "09 يونيو 2026", "منشور"], ["إضافة أسماء الصور", "09 يونيو 2026", "مكتمل"], ["مراجعة الروابط", "09 يونيو 2026", "مكتمل"]],
    docs: ["/docs/deem-license.pdf", "/docs/deem-current-basic-bylaw.pdf", "/docs/deem-official-data-summary.pdf"],
  },
  contact: {
    title: "تواصل معنا",
    intro: "كل قنوات التواصل والشكاوى والبلاغات وطلبات الانضمام في مكان واحد.",
    cards: [["رقم الجمعية", associationContact.phone], ["البريد الإلكتروني", associationContact.email], ["الحساب البنكي", associationContact.bank], ["ساعات العمل", "الأحد إلى الخميس، 8 صباحا إلى 4 مساء"]],
    rows: [
      ["آيبان الجمعية", associationContact.iban],
      ["انستقرام", associationContact.social[0][1]],
      ["تويتر", associationContact.social[1][1]],
      ["تيك توك", associationContact.social[2][1]],
      ["سناب", associationContact.social[3][1]],
      ["الشكاوى والبلاغات", "متوسط الرد خلال يومي عمل"],
      ["طلبات التطوع", "مفتوحة طوال العام"],
      ["طلبات الشراكة", "تراجع شهريا"],
      ["حماية البيانات", "قناة مستقلة للخصوصية"],
    ],
  },
  membership: {
    title: "العضوية والجمعية العمومية",
    intro: "بوابة العضوية والجمعية العمومية حسب اللائحة الأساسية: أنواع العضوية، الحقوق، الاشتراكات، الاجتماعات، والتصويت.",
    cards: [["أنواع العضوية", "شرفية، عادية، فخرية"], ["اشتراك العضو العادي", "200 ريال سنويا"], ["حقوق العضو", "تصويت واطلاع ودعوة وفق الضوابط"], ["محاضر الاجتماعات", "سجلات دورية محفوظة"]],
    rows: [...bylawMembershipRules, ...bylawGovernanceRules.slice(0, 3)],
    docs: ["/docs/deem-current-basic-bylaw.pdf"],
  },
  reports: {
    title: "التقارير والشفافية المالية",
    intro: "صفحة التقارير تعرض متطلبات التقرير السنوي والدوري كما وردت في اللائحة، مع روابط الملفات الرسمية الحالية.",
    cards: [["التقرير السنوي", "يتضمن الحوكمة والاجتماعات واللجان والنتائج"], ["التقرير الدوري", "يرفع لمجلس الإدارة كل ثلاثة أشهر"], ["القوائم المالية", "تعتمد من الجمعية العمومية وتنشر في الموقع"], ["المراجع الخارجي", "مراجع حسابات مرخص"]],
    rows: [["محتوى التقرير السنوي", "أعضاء المجلس، اللجان، الاجتماعات، المكافآت، العقود، النتائج، والفروقات الجوهرية"], ["التقرير الدوري", "تقرير موقع من المسؤول التنفيذي يعرض على مجلس الإدارة مرة كل ثلاثة أشهر"], ["نشر القوائم", "بعد المصادقة تزود للمركز وتنشر في الموقع الإلكتروني للجمعية"], ["الاحتفاظ بالمستندات", "تحتفظ الجمعية بالسجلات في مقرها وتمكن المركز من الاطلاع عليها"]],
    updates: [["استبدال صفحة التقارير", "15 يونيو 2026", "وفق اللائحة"], ["إضافة متطلبات التقرير السنوي", "15 يونيو 2026", "مكتمل"], ["ربط الملفات الرسمية", "15 يونيو 2026", "منشور"]],
    docs: ["/docs/deem-current-basic-bylaw.pdf", "/docs/deem-license.pdf", "/docs/deem-official-data-summary.pdf"],
  },
  plans: {
    title: "الخطط",
    intro: "خطة عمل مبنية على أهداف اللائحة الأساسية: تأهيل الطفولة، تعزيز القدرات، تقديم البرامج، تمكين المربين، وتوعية المجتمع.",
    cards: [["المحور الأول", "التأهيل المتخصص لمراحل الطفولة"], ["المحور الثاني", "تعزيز القدرات المعرفية والسلوكية"], ["المحور الثالث", "برامج تربوية ومهارية"], ["المحور الرابع", "توعية المجتمع وتمكين المربين"]],
    rows: bylawObjectives.map((objective, index) => [`مسار الخطة ${index + 1}`, objective]),
    updates: [["إعادة بناء صفحة الخطط", "15 يونيو 2026", "حسب أهداف اللائحة"], ["ربط الخطة باللائحة", "15 يونيو 2026", "مكتمل"], ["تفعيل الصفحة الفرعية", "15 يونيو 2026", "منشور"]],
    docs: ["/docs/deem-current-basic-bylaw.pdf"],
  },
  "financial-statements": {
    title: "القوائم المالية",
    intro: "توضح هذه الصفحة متطلبات الشؤون المالية والقوائم والسجلات كما وردت في اللائحة الأساسية الحالية.",
    cards: [["السنة المالية", "1 يناير إلى 31 ديسمبر"], ["المراجع الخارجي", "مراجع حسابات مرخص"], ["الحساب البنكي", associationContact.bank], ["الآيبان", associationContact.iban]],
    rows: bylawFinanceRules,
    updates: [["استبدال القوائم السابقة", "15 يونيو 2026", "بمتطلبات اللائحة"], ["إضافة بيانات البنك", "15 يونيو 2026", "مكتمل"], ["ربط ملف اللائحة", "15 يونيو 2026", "منشور"]],
    docs: ["/docs/deem-current-basic-bylaw.pdf", "/docs/deem-license.pdf"],
  },
  "basic-bylaw": {
    title: "اللائحة الأساسية",
    intro: "اللائحة الأساسية الحالية لجمعية ديم للطفولة كما وردت في الملف الرسمي المرفوع، وتشمل التعريفات والأهداف والعضوية وتنظيم الجمعية.",
    cards: [["رقم الترخيص", officialData.licenseNumber], ["تاريخ اللائحة", "1447/05/29هـ"], ["عدد الصفحات", "35 صفحة"], ["المقر والنطاق", officialData.headquarters]],
    rows: [["هدف 1", "تأهيل متخصص في مجال مراحل الطفولة"], ["هدف 2", "تعزيز قدرات الطفل في الجوانب المعرفية والسلوكية"], ["هدف 3", "تقديم مجال تربوي مهاري للطفل"], ["هدف 4", "تمكين المربين والباحثين في تربية الطفل"], ["هدف 5", "توعية المجتمع بخصوص مراحل الطفولة وتحدياتها"], ["قيمة الاشتراك السنوي", "200 ريال للعضو العادي كما ورد في اللائحة"]],
    updates: [["إضافة اللائحة الأساسية الحالية", "15 يونيو 2026", "منشور"], ["ربط الملف الرسمي", "15 يونيو 2026", "مكتمل"], ["استخراج بيانات الأهداف", "15 يونيو 2026", "مكتمل"]],
    docs: ["/docs/deem-current-basic-bylaw.pdf"],
  },
  policies: {
    title: "اللوائح والسياسات",
    intro: "مكتبة اللوائح والسياسات المستخرجة من اللائحة الأساسية، وتشمل العضوية، الحوكمة، السجلات، الشؤون المالية، ومكافحة غسل الأموال.",
    cards: [["لائحة العضوية", "أنواع العضوية والحقوق والاشتراكات"], ["حوكمة المجلس", "اختصاصات المجلس والرئيس واللجان"], ["الشؤون المالية", "الموارد، السنة المالية، القوائم، الصرف"], ["مكافحة غسل الأموال", "سجلات ووثائق وإبلاغ عند الاشتباه"]],
    rows: [...bylawMembershipRules, ...bylawFinanceRules.slice(2, 6)],
    updates: [["استبدال السياسات العامة", "15 يونيو 2026", "ببنود اللائحة"], ["إضافة مكافحة غسل الأموال", "15 يونيو 2026", "مستخرج"], ["ربط الملفات الرسمية", "15 يونيو 2026", "مكتمل"]],
    docs: ["/docs/deem-current-basic-bylaw.pdf"],
  },
  "comprehensive-model": {
    title: "النموذج الشامل",
    intro: "نموذج شامل يجمع البيانات الرسمية المستخرجة من الترخيص وقرار التسجيل وخطاب تشكيل المجلس واللائحة الأساسية الحالية.",
    cards: [["الترخيص", officialData.licenseNumber], ["الرقم الوطني", officialData.unifiedNationalNumber], ["قرار التسجيل", officialData.registrationDecisionNumber], ["خطاب المجلس", officialData.boardLetterNumber]],
    rows: [
      ["اسم الجمعية", officialData.associationName],
      ["الاسم الإنجليزي", officialData.englishName],
      ["نوع المنظمة", officialData.organizationType],
      ["الجهة المشرفة", officialData.supervisingEntity],
      ["التصنيف", officialData.category],
      ["النطاق", officialData.scope],
      ["المقر", officialData.headquarters],
      ["تاريخ الترخيص", officialData.licenseDate],
      ["سريان الترخيص", officialData.licenseExpiry],
      ["مدة مجلس الإدارة", "4 سنوات"],
      ["عدد أعضاء المجلس", "5 أعضاء"],
      ["السنة المالية", "1 يناير إلى 31 ديسمبر"],
    ],
    updates: [["إعادة بناء النموذج الشامل", "15 يونيو 2026", "من الملفات الرسمية"], ["إضافة بيانات الترخيص والمجلس", "15 يونيو 2026", "مكتمل"], ["استبدال الروابط", "15 يونيو 2026", "منشور"]],
    docs: officialDocs.map(([, , , href]) => href),
  },
  "assembly-minutes": {
    title: "محاضر الجمعية",
    intro: "صفحة محاضر الجمعية تعرض قواعد إعداد وحفظ وتزويد محاضر الاجتماعات كما وردت في اللائحة الأساسية.",
    cards: [["محاضر الجمعية العمومية", "ضمن السجلات الدورية"], ["محاضر مجلس الإدارة", "ضمن السجلات الدورية"], ["التزويد للمركز", "خلال 15 يوما لمحاضر الجمعية العمومية"], ["مكان الحفظ", "مقر إدارة الجمعية"]],
    rows: [["سجل محاضر الجمعية العمومية", "من السجلات الدورية المطلوبة"], ["سجل محاضر مجلس الإدارة", "من السجلات الدورية المطلوبة"], ["محاضر اللجان", "تحفظ بحسب قرارات تشكيل اللجان واختصاصاتها"], ["إتاحة الاطلاع", "تمكن الجمعية المركز من الاطلاع وتقديم المستندات المطلوبة"]],
    updates: [["استبدال المحاضر السابقة", "15 يونيو 2026", "بقواعد اللائحة"], ["ربط ملف اللائحة", "15 يونيو 2026", "مكتمل"], ["تفعيل تبويب الملفات", "15 يونيو 2026", "منشور"]],
    docs: ["/docs/deem-current-basic-bylaw.pdf"],
  },
  volunteer: {
    title: "التطوع",
    intro: "صفحة فرص تطوعية مرتبطة بأهداف الجمعية في خدمة الطفولة والتوعية والتأهيل.",
    cards: [["مرشد أسري", "مرتبط بتوعية المجتمع"], ["دعم تعليمي", "مرتبط بتعزيز قدرات الطفل"], ["تنظيم فعاليات", "مرتبط ببرامج التربية والمهارات"], ["إنتاج محتوى", "مرتبط بالتوعية المجتمعية"]],
    rows: bylawObjectives.map((objective, index) => [`مسار تطوعي ${index + 1}`, objective]),
    docs: ["/docs/deem-current-basic-bylaw.pdf"],
  },
  faq: {
    title: "الأسئلة الشائعة",
    intro: "إجابات مختصرة مبنية على بيانات الترخيص واللائحة الأساسية وقنوات التواصل الرسمية.",
    cards: [["ما رقم الترخيص؟", officialData.licenseNumber], ["ما الرقم الوطني الموحد؟", officialData.unifiedNationalNumber], ["أين اللائحة؟", "في صفحة اللائحة الأساسية وتبويب الملفات."], ["كيف أتواصل؟", `${associationContact.phone} - ${associationContact.email}`]],
    rows: [["المقر", officialData.headquarters], ["الجهة المشرفة", officialData.supervisingEntity], ["سريان الترخيص", officialData.licenseExpiry], ["ملفات التحقق", "الترخيص، قرار التسجيل، خطاب المجلس، اللائحة الأساسية"]],
    docs: officialDocs.map(([, , , href]) => href),
  },
};

function TopBar() {
  return (
    <div className="topbar">
      <div className="container topbar__inner">
        <div className="topbar__links">
          <span><Phone size={14} /> {associationContact.phone}</span>
          <span><Mail size={14} /> {associationContact.email}</span>
          <span><MapPin size={14} /> المملكة العربية السعودية</span>
        </div>
        <div className="topbar__meta">
          <span><Clock3 size={14} /> الأحد - الخميس 8 صباحا - 4 مساء</span>
        </div>
      </div>
    </div>
  );
}

function Header({ openModal, openPage }) {
  const [menuOpen, setMenuOpen] = useState(false);

  return (
    <header className="header">
      <div className="container header__inner">
        <a className="brand" href="#home" aria-label="جمعية ديم للطفولة">
          <img src="/deem-logo.png" alt="شعار جمعية ديم للطفولة" />
        </a>
        <nav className={menuOpen ? "nav nav--open" : "nav"} aria-label="التنقل الرئيسي">
          {nav.map(([item, id]) => (
            <button type="button" key={item} onClick={() => { id === "home" ? openPage(null) : openPage(id); setMenuOpen(false); }}>{item}</button>
          ))}
        </nav>
        <div className="header__actions">
          <Button className="deem-action deem-action--outline" variant="outline" type="button" onClick={() => openModal("verify")}>تحقق من الترخيص</Button>
          <Button className="deem-action deem-action--outline" variant="outline" type="button" onClick={() => openModal("login")}>تسجيل دخول</Button>
          <Button className="deem-action" type="button" onClick={() => openModal("join")}>انضم الآن</Button>
          <button className="menu-button" type="button" aria-label="فتح القائمة" onClick={() => setMenuOpen((value) => !value)}><Menu size={22} /></button>
        </div>
      </div>
    </header>
  );
}

function Hero({ openModal }) {
  return (
    <section className="hero" id="home">
      <div className="container hero__content">
        <div className="hero__copy">
          <h1>نُنمي الطفولة لنبني مستقبلا أفضل</h1>
          <p>تمكين الأطفال عبر برامج نوعية وشراكات فاعلة تحقق بيئة آمنة ومحفزة للنمو والازدهار.</p>
          <div className="hero__buttons">
            <Button className="deem-action" type="button" onClick={() => openModal("join")}>انضم الآن <HeartHandshake data-icon="inline-end" /></Button>
            <Button className="deem-action deem-action--outline" variant="outline" asChild>
              <a href="#partners">استعرض الشراكات <ArrowLeft data-icon="inline-end" /></a>
            </Button>
          </div>
          <div className="trust-row">
            <Badge variant="secondary"><ShieldCheck size={14} /> رقم الترخيص: {officialData.licenseNumber}</Badge>
            <Badge variant="outline"><FileText size={14} /> الرقم الوطني: {officialData.unifiedNationalNumber}</Badge>
          </div>
          <div className="slider-dots" aria-hidden="true"><span /><span /><span /><span /></div>
        </div>
        <div className="hero__image">
          <img
            src="/hero-children-1200.jpg"
            srcSet="/hero-children-800.jpg 800w, /hero-children-1200.jpg 1200w, /hero-children-1600.jpg 1600w"
            sizes="(max-width: 680px) calc(100vw - 26px), (max-width: 1040px) calc(100vw - 40px), 52vw"
            alt="أطفال يتعلمون ويرسمون في بيئة آمنة"
            fetchPriority="high"
          />
        </div>
      </div>
    </section>
  );
}

function About({ openModal, openPage }) {
  return (
    <section className="section about" id="about">
      <div className="container about-summary">
        <div>
          <h2>نبذة عن الجمعية</h2>
          <p>جمعية ديم للطفولة جمعية أهلية مسجلة تهدف إلى رعاية الطفولة وتمكينها من خلال برامج نوعية ومبادرات مستدامة، بالشراكة مع الأسرة والمجتمع والجهات الحكومية والخاصة، وفق الحوكمة والشفافية.</p>
          <button className="soft-button" type="button" onClick={() => openModal("about")}>اقرأ المزيد</button>
        </div>
        <div className="feature-strip">
          {featureStrip.map(([title, Icon]) => (
            <div key={title}>
              <Icon size={34} />
              <span>{title}</span>
            </div>
          ))}
        </div>
      </div>
      <div className="container goals-grid">
        {goals.slice(0, 2).map(([title, body, Icon]) => (
          <article key={title}>
            <Icon size={28} />
            <strong>{title}</strong>
            <p>{body}</p>
          </article>
        ))}
      </div>
      <div className="container about-members-links">
        <button type="button" onClick={() => openPage("association-members")}>
          <UsersRound size={30} />
          <strong>أعضاء الجمعية</strong>
          <span>أعضاء مؤسسون وبيانات عضوية مستخرجة من اللائحة، مع حجب الهوية والجوال.</span>
          <em>عرض الصفحة <ChevronLeft size={16} /></em>
        </button>
        <button type="button" onClick={() => openPage("general-assembly-members")}>
          <Landmark size={30} />
          <strong>أعضاء الجمعية العمومية</strong>
          <span>أعضاء وصفات عامة حسب اللائحة وخطاب تشكيل المجلس.</span>
          <em>عرض الصفحة <ChevronLeft size={16} /></em>
        </button>
      </div>
    </section>
  );
}

function VisionStrategy({ openPage }) {
  return (
    <section className="section vision-strategy" id="vision-strategy">
      <div className="container vision-strategy__head">
        <div>
          <span className="section-mark">توجهنا المؤسسي</span>
          <h2>الرؤية والرسالة والاستراتيجية</h2>
          <p>توجه الجمعية ومحاور عملها مبنية على أهداف اللائحة الأساسية الحالية وبيانات الترخيص الرسمية.</p>
        </div>
        <button className="soft-button" type="button" onClick={() => openPage("vision-mission-strategy")}>عرض الصفحة التفصيلية</button>
      </div>
      <div className="container vision-grid">
        {goals.slice(0, 2).map(([title, body, Icon]) => (
          <article className="vision-card" key={title}>
            <Icon size={32} />
            <strong>{title}</strong>
            <p>{body}</p>
          </article>
        ))}
        <article className="vision-card vision-card--wide">
          <Target size={32} />
          <strong>الاستراتيجية</strong>
          <p>ترتكز الاستراتيجية على أربعة محاور رئيسية توازن بين جودة البرامج، تمكين الأسرة، قياس الأثر، وبناء شراكات مستدامة.</p>
        </article>
      </div>
      <div className="container strategy-grid">
        {strategyPillars.map(([title, body, Icon]) => (
          <article key={title}>
            <Icon size={26} />
            <strong>{title}</strong>
            <p>{body}</p>
          </article>
        ))}
      </div>
    </section>
  );
}

function Programs({ openModal }) {
  return (
    <section className="section programs" id="programs">
      <div className="container section-head">
        <button className="soft-button" type="button" onClick={() => openModal("programs")}>عرض جميع البرامج</button>
        <div>
          <span className="section-mark">برامجنا ومبادراتنا</span>
          <h2>برامج تلبي احتياجات الطفل والأسرة والمجتمع</h2>
        </div>
      </div>
      <div className="container program-grid">
        {programs.slice(0, 4).map(([title, body, count], index) => (
          <article className="program-card" key={title}>
            <div className={`program-thumb program-thumb--${(index % 4) + 1}`} />
            <strong>{title}</strong>
            <p>{body}</p>
            <span>{count}</span>
            <button type="button" onClick={() => openModal(`program-${index}`)}>اطلع على المزيد <ArrowLeft size={14} /></button>
          </article>
        ))}
      </div>
    </section>
  );
}

function GalleryStats({ openModal }) {
  return (
    <section className="section gallery-section" id="gallery">
      <div className="container section-head">
        <button className="soft-button" type="button" onClick={() => openModal("gallery")}>عرض جميع الصور</button>
        <div>
          <span className="section-mark">معرض الصور</span>
          <h2>صور من برامجنا ومبادراتنا</h2>
        </div>
      </div>
      <div className="container gallery-row">
        {gallery.slice(0, 5).map((item, index) => (
          <div className={`gallery-photo gallery-photo--${(index % 4) + 1}`} key={item}>
            <span>{item}</span>
          </div>
        ))}
      </div>
      <div className="gallery-dots" aria-hidden="true"><span /><span /><span /><span /></div>
      <div className="container stats-strip">
        <h2>أرقامنا</h2>
        <div className="stats-strip__items">
          {stats.map(([value, label]) => (
            <div className="stat" key={label}>
              <strong>{value}</strong>
              <span>{label}</span>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

function Governance({ openPage }) {
  return (
    <section className="section governance" id="governance">
      <div className="container section-head">
        <div>
          <span className="section-mark">الحوكمة والإفصاح</span>
          <h2>وثائق تنظيمية واضحة للأعضاء والمستفيدين</h2>
        </div>
        <button className="text-link" type="button" onClick={() => openPage("governance")}>مركز الوثائق <ChevronLeft size={18} /></button>
      </div>
      <div className="container governance-grid governance-grid--simple">
        {governance.slice(0, 3).map(([title, meta, Icon, href]) => (
          <article className="governance-card" key={title}>
            <Icon size={27} />
            <div>
              <strong>{title}</strong>
              <span>{meta}</span>
            </div>
            <a href={href} target="_blank" rel="noreferrer" aria-label={`فتح ${title}`}><Download size={18} /></a>
          </article>
        ))}
      </div>
    </section>
  );
}

function Directory({ openPage }) {
  return (
    <section className="section directory-section" id="directory">
      <div className="container section-head">
        <div>
          <span className="section-mark">مركز المعلومات</span>
          <h2>الأقسام النظامية والتشغيلية</h2>
        </div>
        <button className="soft-button" type="button" onClick={() => openPage("comprehensive-model")}>النموذج الشامل</button>
      </div>
      <div className="container directory-grid">
        {sectionDirectory.map(([title, id], index) => (
          <button type="button" key={id} onClick={() => openPage(id)}>
            <span>{String(index + 1).padStart(2, "0")}</span>
            <strong>{title}</strong>
            <ChevronLeft size={18} />
          </button>
        ))}
      </div>
    </section>
  );
}

function SiteUpdates({ openPage }) {
  return (
    <section className="section site-updates-section" id="updates">
      <div className="container section-head">
        <button className="soft-button" type="button" onClick={() => openPage("comprehensive-model")}>عرض النموذج الشامل</button>
        <div>
          <span className="section-mark">آخر التحديثات</span>
          <h2>تحديثات الموقع والصفحات</h2>
        </div>
      </div>
      <div className="container site-updates-grid">
        {siteUpdates.map(([title, date, body]) => (
          <article key={title}>
            <span>{date}</span>
            <strong>{title}</strong>
            <p>{body}</p>
          </article>
        ))}
      </div>
    </section>
  );
}

function MediaPartners({ openModal }) {
  return (
    <section className="section media" id="media">
      <div className="container section-head">
        <button className="soft-button" type="button" onClick={() => openModal("news")}>عرض جميع الأخبار</button>
        <div>
          <span className="section-mark">أخبار الجمعية</span>
          <h2>آخر أخبار وبرامج ديم</h2>
        </div>
      </div>
      <div className="container">
          <div className="news-list">
            {news.map(([title, date, excerpt], index) => (
              <article key={title}>
                <div className={`news-thumb news-thumb--${(index % 4) + 1}`} />
                <span><CalendarDays size={17} /> {date}</span>
                <strong>{title}</strong>
                <p>{excerpt}</p>
              </article>
            ))}
          </div>
      </div>
    </section>
  );
}

function Partners() {
  return (
    <section className="section partners-section" id="partners">
      <div className="container section-head">
        <a className="soft-button" href="/docs/deem-license.pdf" target="_blank" rel="noreferrer">ملف الترخيص</a>
        <div>
          <span className="section-mark">شراكات</span>
          <h2>شراكات وطنية وتقنية داعمة للطفولة</h2>
        </div>
      </div>
      <div className="container featured-platforms">
        <div className="featured-platforms__copy">
          <span className="section-mark">شراكات بارزة</span>
          <h3>منصات وجهات وطنية حاضرة في منظومة العمل غير الربحي</h3>
          <p>إبراز مرئي للجهات والمنصات المرتبطة بملف الشراكات والحوكمة في الصفحة الرئيسية.</p>
        </div>
        <div className="featured-platforms__cards">
          {linkedPlatforms.map(([name, logo, body, tag]) => (
            <article key={name}>
              <span>{tag}</span>
              <img src={logo} alt={name} />
              <strong>{name}</strong>
              <p>{body}</p>
            </article>
          ))}
        </div>
      </div>
      <div className="container animated-partners" aria-label="الشركات والتكاملات">
        <div className="animated-partners__head">
          <span className="section-mark">الشركات والتكاملات</span>
          <h3>عرض متحرك للشراكات الداعمة</h3>
        </div>
        <div className="animated-partners__viewport">
          <div className="animated-partners__track">
            {[...companies, ...linkedPlatforms, ...companies].map(([name, logo, role], index) => (
              <article key={`${name}-${index}`}>
                <img src={logo} alt={name} />
                <strong>{name}</strong>
                <span>{role}</span>
              </article>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}

function FeaturedMembers({ pageId }) {
  const isBoard = pageId === "board";
  const isAssembly = pageId === "general-assembly-members";

  if (!isBoard && !isAssembly) return null;

  const items = isBoard
    ? members.map(([name, role, note]) => ({ name, role, note }))
    : generalAssemblyMembers.map(([name, role, status, vote]) => ({ name, role, note: `${status} - ${vote}` }));

  return (
    <section className="section featured-members-section" aria-label={isBoard ? "أعضاء مجلس الإدارة" : "أعضاء الجمعية العمومية"}>
      <div className="container featured-members__head">
        <div>
          <span className="section-mark">{isBoard ? "مجلس الإدارة" : "الجمعية العمومية"}</span>
          <h2>{isBoard ? "أعضاء مجلس الإدارة حسب خطاب التشكيل" : "أعضاء الجمعية العمومية وصفاتهم"}</h2>
          <p>{isBoard ? `خطاب تشكيل المجلس رقم ${officialData.boardLetterNumber} بتاريخ ${officialData.boardLetterDate}` : "الأسماء والصفات العامة مع حجب بيانات الهوية والجوال حفاظا على الخصوصية."}</p>
        </div>
        <a className="soft-button" href={isBoard ? "/docs/deem-board-formation-letter.pdf" : "/docs/deem-current-basic-bylaw.pdf"} target="_blank" rel="noreferrer">
          {isBoard ? "خطاب المجلس" : "اللائحة الأساسية"}
        </a>
      </div>
      <div className="container featured-members-grid">
        {items.map((item, index) => (
          <article className={index === 0 && isBoard ? "featured-member featured-member--lead" : "featured-member"} key={`${item.name}-${item.role}`}>
            <span className="featured-member__number">{String(index + 1).padStart(2, "0")}</span>
            <div>
              <strong>{item.name}</strong>
              <em>{item.role}</em>
              <p>{item.note}</p>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}

function SubPage({ pageId, openPage, openModal }) {
  const page = subPages[pageId] || subPages.about;
  const docs = page.docs || governance.slice(0, 4).map(([, , , href]) => href);
  const lastUpdated = page.lastUpdated || PAGE_UPDATE_DATE;
  const defaultPageUpdates = [
    ["مراجعة محتوى الصفحة", PAGE_UPDATE_DATE, "مكتمل"],
    ["تحديث تجربة التبويبات", PAGE_UPDATE_DATE, "منشور"],
    ["مراجعة الروابط والملفات", PAGE_UPDATE_DATE, "تم التحقق"],
  ];
  const pageUpdates = [...(page.updates || []), ...defaultPageUpdates].slice(0, 5);

  return (
    <main className="subpage">
      <section className="subpage-hero">
        <div className="container subpage-hero__inner">
          <div>
            <Button className="deem-action deem-action--soft" variant="secondary" type="button" onClick={() => openPage(null)}>العودة للرئيسية</Button>
            <h1>{page.title}</h1>
            <p>{page.intro}</p>
            <div className="subpage-meta">
              <span>آخر تحديث: {lastUpdated}</span>
              <span>{page.dataNote || "بيانات رسمية ووصفية قابلة للتحديث"}</span>
            </div>
            <div className="subpage-actions">
              <Button className="deem-action" type="button" onClick={() => openModal("join")}>طلب انضمام</Button>
              <Button className="deem-action deem-action--outline" variant="outline" type="button" onClick={() => openModal("login")}>دخول الأعضاء</Button>
              <Button className="deem-action deem-action--outline" variant="outline" asChild>
                <a href={docs[0] || "/docs/deem-license.pdf"} target="_blank" rel="noreferrer">تحميل ملف PDF</a>
              </Button>
            </div>
            <Alert className="subpage-update-alert">
              <CheckCircle2 />
              <AlertTitle>تم تحديث هذه الصفحة</AlertTitle>
              <AlertDescription>تمت مراجعة المحتوى، التبويبات، روابط الملفات، وسجل التحديثات بتاريخ {lastUpdated}.</AlertDescription>
            </Alert>
          </div>
          <img
            src="/hero-children-1200.jpg"
            srcSet="/hero-children-800.jpg 800w, /hero-children-1200.jpg 1200w, /hero-children-1600.jpg 1600w"
            sizes="(max-width: 1040px) calc(100vw - 40px), 420px"
            loading="lazy"
            decoding="async"
            alt=""
          />
        </div>
      </section>

      <FeaturedMembers pageId={pageId} />

      <section className="section subpage-tabs-section">
        <div className="container">
          <Tabs defaultValue="summary" className="deem-tabs">
            <TabsList className="deem-tabs__list">
              <TabsTrigger value="summary">الملخص</TabsTrigger>
              <TabsTrigger value="details">البيانات</TabsTrigger>
              <TabsTrigger value="updates">التحديثات</TabsTrigger>
              <TabsTrigger value="docs">الملفات</TabsTrigger>
            </TabsList>

            <TabsContent value="summary">
              <div className="subpage-grid">
                {page.cards.map(([title, body]) => (
                  <Card className="deem-card" key={title}>
                    <CardHeader>
                      <CheckCircle2 className="deem-card__icon" />
                      <CardTitle>{title}</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <CardDescription>{body}</CardDescription>
                    </CardContent>
                  </Card>
                ))}
              </div>
            </TabsContent>

            <TabsContent value="details">
              <Card className="detail-table">
                <CardHeader>
                  <CardTitle>بيانات تفصيلية</CardTitle>
                </CardHeader>
                <CardContent>
                  {page.rows.map(([label, value]) => (
                    <div className="detail-row" key={label}>
                      <strong>{label}</strong>
                      <span>{value}</span>
                    </div>
                  ))}
                </CardContent>
              </Card>
            </TabsContent>

            <TabsContent value="updates">
              <div className="page-updates">
                <div className="page-updates__head">
                  <span className="section-mark">آخر تحديثات الصفحة</span>
                  <h2>اعتمادات وملاحظات متابعة</h2>
                </div>
                <div className="page-updates__grid">
                  {pageUpdates.map(([title, date, status]) => (
                    <article key={`${title}-${date}`}>
                      <strong>{title}</strong>
                      <span>{date}</span>
                      <em>{status}</em>
                    </article>
                  ))}
                </div>
              </div>
            </TabsContent>

            <TabsContent value="docs">
              <div className="page-docs">
                <h2>ملفات وروابط مرتبطة</h2>
                {docs.map((href, index) => {
                  const doc = documentTitles[href] || governance.find(([, , , docHref]) => docHref === href);
                  const title = doc?.[0] || ["الخطة الاستراتيجية", "النموذج الشامل", "محضر الجمعية"][index] || "ملف تنظيمي";
                  const meta = doc?.[1] || "ملف PDF";
                  const Icon = doc?.[2] || FileText;
                  return (
                  <a href={href} target="_blank" rel="noreferrer" key={`${href}-${index}`}>
                    <Icon size={22} />
                    <span>{title}</span>
                    <em>{meta}</em>
                    <Download size={18} />
                  </a>
                  );
                })}
              </div>
            </TabsContent>
          </Tabs>
        </div>
      </section>
    </main>
  );
}

function Newsletter() {
  const [sent, setSent] = useState(false);

  return (
    <section className="newsletter">
      <div className="container newsletter__inner">
        <div className="newsletter-icon"><Mail size={42} /></div>
        <div>
          <h2>اشترك في نشرة ديم الإخبارية</h2>
          <p>تصلك أخبار البرامج والتقارير والمبادرات القادمة مباشرة على بريدك الإلكتروني.</p>
        </div>
        <form className="newsletter-form" onSubmit={(event) => { event.preventDefault(); setSent(true); toast.success("تم تسجيل الاشتراك في النشرة"); }}>
          <Input aria-label="البريد الإلكتروني" placeholder="أدخل بريدك الإلكتروني" type="email" required />
          <Button className="deem-action" type="submit">اشتراك</Button>
        </form>
        {sent && <p className="form-success">تم تسجيل بريدك في النشرة الإخبارية.</p>}
      </div>
    </section>
  );
}

function Modal({ activeModal, closeModal }) {
  if (!activeModal) return null;

  const programIndex = activeModal.startsWith("program-") ? Number(activeModal.split("-")[1]) : null;
  const selectedProgram = Number.isInteger(programIndex) ? programs[programIndex] : null;

  return (
    <Dialog open={Boolean(activeModal)} onOpenChange={(open) => { if (!open) closeModal(); }}>
      <DialogContent className="deem-dialog">
        {activeModal === "join" && (
          <>
            <DialogHeader>
              <DialogTitle>طلب انضمام</DialogTitle>
              <DialogDescription>نموذج عرض للانضمام كعضو أو متطوع أو مستفيد من البرامج، مع حفظ بيانات العرض داخل الواجهة فقط.</DialogDescription>
            </DialogHeader>
            <form className="modal-form">
              <Input placeholder="الاسم الكامل" />
              <Input placeholder="رقم الجوال" />
              <Select defaultValue="عضوية منتسبة">
                <SelectTrigger className="w-full">
                  <SelectValue placeholder="نوع الطلب" />
                </SelectTrigger>
                <SelectContent>
                  <SelectGroup>
                    <SelectItem value="عضوية عاملة">عضوية عاملة</SelectItem>
                    <SelectItem value="عضوية منتسبة">عضوية منتسبة</SelectItem>
                    <SelectItem value="متطوع">متطوع</SelectItem>
                    <SelectItem value="مستفيد من البرامج">مستفيد من البرامج</SelectItem>
                  </SelectGroup>
                </SelectContent>
              </Select>
              <Button className="deem-action" type="button" onClick={() => { toast.success("تم إرسال طلب الانضمام"); closeModal(); }}><User data-icon="inline-start" /> إرسال الطلب</Button>
            </form>
          </>
        )}

        {activeModal === "login" && (
          <>
            <DialogHeader>
              <DialogTitle>دخول الأعضاء</DialogTitle>
              <DialogDescription>نموذج دخول عرضي للأعضاء والمتطوعين ولوحة الجمعية العمومية.</DialogDescription>
            </DialogHeader>
            <form className="modal-form">
              <Input placeholder="رقم الهوية أو البريد الإلكتروني" />
              <Input placeholder="رمز التحقق OTP" />
              <Button className="deem-action" type="button" onClick={() => toast.info("تم تنفيذ الدخول")}><User data-icon="inline-start" /> دخول</Button>
            </form>
          </>
        )}

        {activeModal === "verify" && (
          <>
            <DialogHeader>
              <DialogTitle>التحقق من الترخيص</DialogTitle>
              <DialogDescription>رقم الترخيص {officialData.licenseNumber}، الرقم الوطني الموحد {officialData.unifiedNationalNumber}، وسريان الترخيص حتى {officialData.licenseExpiry}.</DialogDescription>
            </DialogHeader>
            <Alert>
              <ShieldCheck />
              <AlertTitle>ملفات جمعية ديم الرسمية</AlertTitle>
              <AlertDescription>تم ربط الترخيص، قرار التسجيل، خطاب تشكيل المجلس، واللائحة الأساسية الحالية.</AlertDescription>
            </Alert>
            <div className="doc-actions">
              {officialDocs.map(([title, , Icon, href]) => (
                <a href={href} target="_blank" rel="noreferrer" key={title}><Icon size={19} /> {title}</a>
              ))}
            </div>
          </>
        )}

        {activeModal === "about" && (
          <>
            <DialogHeader>
              <DialogTitle>بيانات جمعية ديم</DialogTitle>
              <DialogDescription>جمعية ديم للطفولة مرخصة برقم {officialData.licenseNumber} ورقم وطني موحد {officialData.unifiedNationalNumber}، وتعمل في مجال خدمات الطفولة وفق اللائحة الأساسية.</DialogDescription>
            </DialogHeader>
            <div className="member-grid">
              {members.map(([name, role, bio]) => (
                <article key={name}>
                  <strong>{name}</strong>
                  <span>{role}</span>
                  <p>{bio}</p>
                </article>
              ))}
            </div>
          </>
        )}

        {activeModal === "programs" && (
          <>
            <DialogHeader>
              <DialogTitle>جميع البرامج</DialogTitle>
              <DialogDescription>عرض مختصر للبرامج المرتبطة بأهداف اللائحة الأساسية.</DialogDescription>
            </DialogHeader>
            <div className="doc-actions">
              {programs.map(([title, , count]) => (
                <button type="button" key={title}>{title} - {count}</button>
              ))}
            </div>
          </>
        )}

        {selectedProgram && (
          <>
            <DialogHeader>
              <DialogTitle>{selectedProgram[0]}</DialogTitle>
              <DialogDescription>{selectedProgram[1]}</DialogDescription>
            </DialogHeader>
            <div className="info-list">
              <span>المستهدف: {selectedProgram[2]}</span>
              <span>المدة: 12 أسبوعا</span>
              <span>الحالة: مفتوح للتسجيل</span>
              <span>المنطقة: الرياض، جدة، عن بعد</span>
            </div>
            <Button className="deem-action" type="button" onClick={() => toast.success("تم تسجيل طلب البرنامج")}>طلب الانضمام للبرنامج</Button>
          </>
        )}

        {activeModal === "gallery" && (
          <>
            <DialogHeader>
              <DialogTitle>معرض الصور</DialogTitle>
              <DialogDescription>صور عرض من برامج ومبادرات الجمعية.</DialogDescription>
            </DialogHeader>
            <div className="modal-gallery">
              {gallery.map((item, index) => <div className={`gallery-photo gallery-photo--${(index % 4) + 1}`} key={item}><span>{item}</span></div>)}
            </div>
          </>
        )}

        {activeModal === "news" && (
          <>
            <DialogHeader>
              <DialogTitle>أرشيف الأخبار</DialogTitle>
              <DialogDescription>أحدث الأخبار والفعاليات.</DialogDescription>
            </DialogHeader>
            <div className="info-list">
              {news.map(([title, date]) => <span key={title}>{date} - {title}</span>)}
            </div>
          </>
        )}
      </DialogContent>
    </Dialog>
  );
}

function Footer({ openPage }) {
  return (
    <footer className="footer" id="contact">
      <div className="container footer__grid">
        <div>
          <img src="/deem-logo.png" alt="" />
          <p>جمعية أهلية مرخصة تهدف إلى تحسين جودة حياة الأطفال.</p>
          <span>رقم الترخيص: {officialData.licenseNumber}</span>
          <span>الرقم الوطني الموحد: {officialData.unifiedNationalNumber}</span>
          <span>المقر: {officialData.headquarters}</span>
        </div>
        <div>
          <strong>من نحن</strong>
          <button type="button" onClick={() => openPage("association-data")}>بيانات الجمعية</button>
          <button type="button" onClick={() => openPage("association-members")}>أعضاء الجمعية</button>
          <button type="button" onClick={() => openPage("board")}>مجلس الإدارة</button>
          <button type="button" onClick={() => openPage("general-assembly")}>الجمعية العمومية</button>
          <button type="button" onClick={() => openPage("general-assembly-members")}>أعضاء الجمعية العمومية</button>
          <button type="button" onClick={() => openPage("vision-mission-strategy")}>الرؤية والرسالة</button>
          <button type="button" onClick={() => openPage("governance")}>الحوكمة</button>
        </div>
        <div>
          <strong>الإفصاح</strong>
          <button type="button" onClick={() => openPage("governance-disclosure")}>إفصاح الحوكمة</button>
          <button type="button" onClick={() => openPage("reports")}>التقارير</button>
          <button type="button" onClick={() => openPage("plans")}>الخطط</button>
          <button type="button" onClick={() => openPage("financial-statements")}>القوائم المالية</button>
        </div>
        <div>
          <strong>روابط سريعة</strong>
          <button type="button" onClick={() => openPage("programs")}>البرامج والمبادرات</button>
          <button type="button" onClick={() => openPage("basic-bylaw")}>اللائحة الأساسية</button>
          <button type="button" onClick={() => openPage("policies")}>اللوائح والسياسات</button>
          <button type="button" onClick={() => openPage("comprehensive-model")}>النموذج الشامل</button>
          <button type="button" onClick={() => openPage("assembly-minutes")}>محاضر الجمعية</button>
          <button type="button" onClick={() => openPage("faq")}>الأسئلة الشائعة</button>
          <a href="/docs/deem-license.pdf" target="_blank" rel="noreferrer">ترخيص الجمعية</a>
          <a href="/docs/deem-registration-decision.pdf" target="_blank" rel="noreferrer">قرار التسجيل</a>
          <a href="/docs/deem-current-basic-bylaw.pdf" target="_blank" rel="noreferrer">اللائحة الأساسية</a>
          <a href="/docs/deem-official-data-summary.pdf" target="_blank" rel="noreferrer">ملف البيانات الرسمية</a>
        </div>
        <div>
          <strong>تواصل معنا</strong>
          <span><Phone size={16} /> {associationContact.phone}</span>
          <span><Mail size={16} /> {associationContact.email}</span>
          <span><Landmark size={16} /> {associationContact.bank}</span>
          <span><FileText size={16} /> {associationContact.iban}</span>
          {associationContact.social.map(([platform, handle]) => (
            <span key={platform}><MessageCircle size={16} /> {platform}: {handle}</span>
          ))}
          <span><MessageCircle size={16} /> الشكاوى والبلاغات</span>
        </div>
      </div>
    </footer>
  );
}

function App() {
  const [activeModal, setActiveModal] = useState(null);
  const [activePage, setActivePage] = useState(null);

  useEffect(() => {
    if (window.location.pathname !== "/") {
      window.history.replaceState(null, "", `/${window.location.hash}`);
    }
    const normalizeHashPage = () => {
      const rawHash = decodeURIComponent(window.location.hash.replace("#", ""));
      return Object.keys(subPages).find((id) => rawHash === id)
        || Object.keys(subPages).sort((a, b) => b.length - a.length).find((id) => rawHash.startsWith(id));
    };
    const syncPageFromHash = () => {
      setActivePage(normalizeHashPage() || null);
      window.scrollTo({ top: 0, behavior: "smooth" });
    };
    syncPageFromHash();
    window.addEventListener("hashchange", syncPageFromHash);
    return () => window.removeEventListener("hashchange", syncPageFromHash);
  }, []);

  const openModal = (modalName) => setActiveModal(modalName);
  const closeModal = () => setActiveModal(null);
  const openPage = (pageName) => {
    setActivePage(pageName);
    const nextHash = pageName ? `#${encodeURIComponent(pageName)}` : "#home";
    if (window.location.hash !== nextHash) {
      window.history.pushState(null, "", nextHash);
    }
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  return (
    <>
      <TopBar />
      <Header openModal={openModal} openPage={openPage} />
      {activePage ? (
        <SubPage pageId={activePage} openPage={openPage} openModal={openModal} />
      ) : (
        <main>
          <Hero openModal={openModal} />
          <About openModal={openModal} openPage={openPage} />
          <Governance openPage={openPage} />
          <Partners />
          <Newsletter />
        </main>
      )}
      <Footer openPage={openPage} />
      <button className="floating-wa" type="button" aria-label="تواصل سريع" onClick={() => openModal("login")}><MessageCircle size={23} /></button>
      <Modal activeModal={activeModal} closeModal={closeModal} />
      <Toaster position="top-center" richColors />
    </>
  );
}

createRoot(document.getElementById("root")).render(<App />);
