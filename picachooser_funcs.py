"""مولّد تلقائياً — مكتبة picachooser لـ APL.

مكتبة picachooser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية picachooser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PICACHOOSER_FUNCS = {
    "بيكاتشوسير_إحصاءات_برينتثريشولدس": "picachooser.stats.printthresholds",
    "بيكاتشوسير_إحصاءات_تفرومر": "picachooser.stats.tfromr",
    "بيكاتشوسير_إحصاءات_جيتجوهنسونبف": "picachooser.stats.getjohnsonppf",
    "بيكاتشوسير_إحصاءات_جيتفراكفال": "picachooser.stats.getfracval",
    "بيكاتشوسير_إحصاءات_جيتفراكفالس": "picachooser.stats.getfracvals",
    "بيكاتشوسير_إحصاءات_جيتفراكفالسفرومفيت": "picachooser.stats.getfracvalsfromfit",
    "بيكاتشوسير_إحصاءات_جيتفراكفالسفرومفيت_ولد": "picachooser.stats.getfracvalsfromfit_old",
    "بيكاتشوسير_إحصاءات_جيتماسكسيز": "picachooser.stats.getmasksize",
    "بيكاتشوسير_إحصاءات_جيثيستبروبس": "picachooser.stats.gethistprops",
    "بيكاتشوسير_إحصاءات_رفرومب": "picachooser.stats.rfromp",
    "بيكاتشوسير_إحصاءات_زفرومر": "picachooser.stats.zfromr",
    "بيكاتشوسير_إحصاءات_سيج_فروم_ديستريبوتيون_بيانات": "picachooser.stats.sigFromDistributionData",
    "بيكاتشوسير_إحصاءات_سيميتريز": "picachooser.stats.symmetrize",
    "بيكاتشوسير_إحصاءات_فيتجسبدف": "picachooser.stats.fitjsbpdf",
    "بيكاتشوسير_إحصاءات_فيشير": "picachooser.stats.fisher",
    "بيكاتشوسير_إحصاءات_كورتوسيستاتس": "picachooser.stats.kurtosisstats",
    "بيكاتشوسير_إحصاءات_ماكيبماسك": "picachooser.stats.makepmask",
    "بيكاتشوسير_إحصاءات_ماكيماسك": "picachooser.stats.makemask",
    "بيكاتشوسير_إحصاءات_ماكيندسافيهيستوجرام": "picachooser.stats.makeandsavehistogram",
    "بيكاتشوسير_إحصاءات_ماكيهيستوجرام": "picachooser.stats.makehistogram",
    "بيكاتشوسير_بيكاتشوسير_تيمبلات_قت_6_وي_مين_نافذة": "picachooser.picachooserTemplate_qt6.Ui_MainWindow",
    "بيكاتشوسير_بيكاتشوسير_تيمبلات_قت_6_وي_مين_نافذة_ريترانسلات_وي": "picachooser.picachooserTemplate_qt6.Ui_MainWindow.retranslateUi",
    "بيكاتشوسير_بيكاتشوسير_تيمبلات_قت_6_وي_مين_نافذة_سيتوب_وي": "picachooser.picachooserTemplate_qt6.Ui_MainWindow.setupUi",
    "بيكاتشوسير_بيكاتشوسير_تيمبلات_وي_مين_نافذة": "picachooser.picachooserTemplate.Ui_MainWindow",
    "بيكاتشوسير_بيكاتشوسير_تيمبلات_وي_مين_نافذة_ريترانسلات_وي": "picachooser.picachooserTemplate.Ui_MainWindow.retranslateUi",
    "بيكاتشوسير_بيكاتشوسير_تيمبلات_وي_مين_نافذة_سيتوب_وي": "picachooser.picachooserTemplate.Ui_MainWindow.setupUi",
    "بيكاتشوسير_بيكاتشوسير_يمونلي_تيمبلات_قت_6_وي_مين_نافذة": "picachooser.picachooser_imonlyTemplate_qt6.Ui_MainWindow",
    "بيكاتشوسير_بيكاتشوسير_يمونلي_تيمبلات_قت_6_وي_مين_نافذة_ريترانسلات_وي": "picachooser.picachooser_imonlyTemplate_qt6.Ui_MainWindow.retranslateUi",
    "بيكاتشوسير_بيكاتشوسير_يمونلي_تيمبلات_قت_6_وي_مين_نافذة_سيتوب_وي": "picachooser.picachooser_imonlyTemplate_qt6.Ui_MainWindow.setupUi",
    "بيكاتشوسير_بيكاتشوسير_يمونلي_تيمبلات_وي_مين_نافذة": "picachooser.picachooser_imonlyTemplate.Ui_MainWindow",
    "بيكاتشوسير_بيكاتشوسير_يمونلي_تيمبلات_وي_مين_نافذة_ريترانسلات_وي": "picachooser.picachooser_imonlyTemplate.Ui_MainWindow.retranslateUi",
    "بيكاتشوسير_بيكاتشوسير_يمونلي_تيمبلات_وي_مين_نافذة_سيتوب_وي": "picachooser.picachooser_imonlyTemplate.Ui_MainWindow.setupUi",
    "بيكاتشوسير_جرادير_تيمبلات_قت_6_وي_مين_نافذة": "picachooser.graderTemplate_qt6.Ui_MainWindow",
    "بيكاتشوسير_جرادير_تيمبلات_قت_6_وي_مين_نافذة_ريترانسلات_وي": "picachooser.graderTemplate_qt6.Ui_MainWindow.retranslateUi",
    "بيكاتشوسير_جرادير_تيمبلات_قت_6_وي_مين_نافذة_سيتوب_وي": "picachooser.graderTemplate_qt6.Ui_MainWindow.setupUi",
    "بيكاتشوسير_جرادير_تيمبلات_وي_مين_نافذة": "picachooser.graderTemplate.Ui_MainWindow",
    "بيكاتشوسير_جرادير_تيمبلات_وي_مين_نافذة_ريترانسلات_وي": "picachooser.graderTemplate.Ui_MainWindow.retranslateUi",
    "بيكاتشوسير_جرادير_تيمبلات_وي_مين_نافذة_سيتوب_وي": "picachooser.graderTemplate.Ui_MainWindow.setupUi",
    "بيكاتشوسير_رتجرادير_تيمبلات_قت_6_وي_مين_نافذة": "picachooser.rtgraderTemplate_qt6.Ui_MainWindow",
    "بيكاتشوسير_رتجرادير_تيمبلات_قت_6_وي_مين_نافذة_ريترانسلات_وي": "picachooser.rtgraderTemplate_qt6.Ui_MainWindow.retranslateUi",
    "بيكاتشوسير_رتجرادير_تيمبلات_قت_6_وي_مين_نافذة_سيتوب_وي": "picachooser.rtgraderTemplate_qt6.Ui_MainWindow.setupUi",
    "بيكاتشوسير_رتجرادير_تيمبلات_وي_مين_نافذة": "picachooser.rtgraderTemplate.Ui_MainWindow",
    "بيكاتشوسير_رتجرادير_تيمبلات_وي_مين_نافذة_ريترانسلات_وي": "picachooser.rtgraderTemplate.Ui_MainWindow.retranslateUi",
    "بيكاتشوسير_رتجرادير_تيمبلات_وي_مين_نافذة_سيتوب_وي": "picachooser.rtgraderTemplate.Ui_MainWindow.setupUi",
    "بيكاتشوسير_فيت_بارابفيت": "picachooser.fit.parabfit",
    "بيكاتشوسير_فيت_بيكديتيكت": "picachooser.fit.peakdetect",
    "بيكاتشوسير_فيت_ترابيزويد_يفال": "picachooser.fit.trapezoid_eval",
    "بيكاتشوسير_فيت_ترابيزويد_يفال_لوب": "picachooser.fit.trapezoid_eval_loop",
    "بيكاتشوسير_فيت_ترابيزويدريسيدوالس": "picachooser.fit.trapezoidresiduals",
    "بيكاتشوسير_فيت_تريندجين": "picachooser.fit.trendgen",
    "بيكاتشوسير_فيت_تيريتوريديكومب": "picachooser.fit.territorydecomp",
    "بيكاتشوسير_فيت_جاوس_يفال": "picachooser.fit.gauss_eval",
    "بيكاتشوسير_فيت_جاوسريسيدوالس": "picachooser.fit.gaussresiduals",
    "بيكاتشوسير_فيت_جاوسريسيدوالسك": "picachooser.fit.gaussresidualssk",
    "بيكاتشوسير_فيت_جاوسفيت": "picachooser.fit.gaussfit",
    "بيكاتشوسير_فيت_جاوسفيتسك": "picachooser.fit.gaussfitsk",
    "بيكاتشوسير_فيت_جاوسك_يفال": "picachooser.fit.gausssk_eval",
    "بيكاتشوسير_فيت_جاوسكريسيدوالس": "picachooser.fit.gaussskresiduals",
    "بيكاتشوسير_فيت_جرام_ستشميدت": "picachooser.fit.gram_schmidt",
    "بيكاتشوسير_فيت_ديتريند": "picachooser.fit.detrend",
    "بيكاتشوسير_فيت_ريسيتيم_يفال": "picachooser.fit.risetime_eval",
    "بيكاتشوسير_فيت_ريسيتيم_يفال_لوب": "picachooser.fit.risetime_eval_loop",
    "بيكاتشوسير_فيت_ريسيتيميريسيدوالس": "picachooser.fit.risetimeresiduals",
    "بيكاتشوسير_فيت_ريفينيبيك_كواد": "picachooser.fit.refinepeak_quad",
    "بيكاتشوسير_فيت_فاسيناليسيس": "picachooser.fit.phaseanalysis",
    "بيكاتشوسير_فيت_فالتوينديكس": "picachooser.fit.valtoindex",
    "بيكاتشوسير_فيت_فيندترابيزويدفونك": "picachooser.fit.findtrapezoidfunc",
    "بيكاتشوسير_فيت_فيندريسيتيميفونك": "picachooser.fit.findrisetimefunc",
    "بيكاتشوسير_فيت_فيندفيرستابوف": "picachooser.fit.findfirstabove",
    "بيكاتشوسير_فيت_فيندماكسلاج_جاوس": "picachooser.fit.findmaxlag_gauss",
    "بيكاتشوسير_فيت_فيندماكسلاج_جاوس_ريف": "picachooser.fit.findmaxlag_gauss_rev",
    "بيكاتشوسير_فيت_فيندماكسلاج_كواد": "picachooser.fit.findmaxlag_quad",
    "بيكاتشوسير_فيت_كيسيربيسيل_يفال": "picachooser.fit.kaiserbessel_eval",
    "بيكاتشوسير_فيت_لوكبيك": "picachooser.fit.locpeak",
    "بيكاتشوسير_فيت_ماكسينديكس_نويدج": "picachooser.fit.maxindex_noedge",
    "بيكاتشوسير_فيت_ملبروجيكت": "picachooser.fit.mlproject",
    "بيكاتشوسير_فيت_ملريجريس": "picachooser.fit.mlregress",
    "بيكاتشوسير_ليغتبوكس_عنصر_جديد_عرض_نافذة": "picachooser.LightboxItem.newViewWindow",
    "بيكاتشوسير_ليغتبوكس_عنصر_جديد_كولوربار": "picachooser.LightboxItem.newColorbar",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر": "picachooser.LightboxItem.LightboxItem",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_ابلي_LUT": "picachooser.LightboxItem.LightboxItem.applyLUT",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_برينت_وين_بروبس": "picachooser.LightboxItem.LightboxItem.printWinProps",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_تيل_سليسيس": "picachooser.LightboxItem.LightboxItem.tileSlices",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_جلب_فوكوس_فال": "picachooser.LightboxItem.LightboxItem.getFocusVal",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_جلب_وين_بروبس": "picachooser.LightboxItem.LightboxItem.getWinProps",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_جيتفيوينفو": "picachooser.LightboxItem.LightboxItem.getviewinfo",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_حدّث_كل_عروض": "picachooser.LightboxItem.LightboxItem.updateAllViews",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_حدّث_كورسورس": "picachooser.LightboxItem.LightboxItem.updateCursors",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_حدّث_واحد_عرض": "picachooser.LightboxItem.LightboxItem.updateOneView",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_ريسيت_وين_بروبس": "picachooser.LightboxItem.LightboxItem.resetWinProps",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_ساف_ديسب": "picachooser.LightboxItem.LightboxItem.saveDisp",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_سافيندكومبوسيت": "picachooser.LightboxItem.LightboxItem.saveandcomposite",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_سوماريز": "picachooser.LightboxItem.LightboxItem.summarize",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_سيتفيوينفو": "picachooser.LightboxItem.LightboxItem.setviewinfo",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_سيتمابينج": "picachooser.LightboxItem.LightboxItem.settmapping",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_سيتورينت": "picachooser.LightboxItem.LightboxItem.setorient",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_ضبط_XY_زبوس": "picachooser.LightboxItem.LightboxItem.setXYZpos",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_ضبط_تبوس": "picachooser.LightboxItem.LightboxItem.setTpos",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_ضبط_طبّق": "picachooser.LightboxItem.LightboxItem.setMap",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_ضبط_لابيل": "picachooser.LightboxItem.LightboxItem.setLabel",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_فبيكس_2_فوكس": "picachooser.LightboxItem.LightboxItem.vpix2vox",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_فوكس_2_بيكس": "picachooser.LightboxItem.LightboxItem.vvox2pix",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_هاندليريفريش": "picachooser.LightboxItem.LightboxItem.handlerefresh",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_هاندليكليك": "picachooser.LightboxItem.LightboxItem.handleclick",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_هاندليكي": "picachooser.LightboxItem.LightboxItem.handlekey",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_هاندليماوسيموف": "picachooser.LightboxItem.LightboxItem.handlemousemove",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_هاندليماوسيوب": "picachooser.LightboxItem.LightboxItem.handlemouseup",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_هبيكس_2_فوكس": "picachooser.LightboxItem.LightboxItem.hpix2vox",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_هفوكس_2_بيكس": "picachooser.LightboxItem.LightboxItem.hvox2pix",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_وبتماتريكس": "picachooser.LightboxItem.LightboxItem.optmatrix",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_وبداتيد": "picachooser.LightboxItem.LightboxItem.updated",
    "بيكاتشوسير_ليغتبوكس_عنصر_ليغتبوكس_عنصر_ينابل_عرض": "picachooser.LightboxItem.LightboxItem.enableView",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت": "picachooser.LightboxItem.imagedataset",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_اقرأ_يماج_بيانات": "picachooser.LightboxItem.imagedataset.readImageData",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_تر_2_ريل": "picachooser.LightboxItem.imagedataset.tr2real",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_جلب_فوكوس_فال": "picachooser.LightboxItem.imagedataset.getFocusVal",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_حدّث_إحصاءات": "picachooser.LightboxItem.imagedataset.updateStats",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_دوبليكات": "picachooser.LightboxItem.imagedataset.duplicate",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_ريل_2_تر": "picachooser.LightboxItem.imagedataset.real2tr",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_ريل_2_فوكس": "picachooser.LightboxItem.imagedataset.real2vox",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_سوماريز": "picachooser.LightboxItem.imagedataset.summarize",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_سيتوفسيت": "picachooser.LightboxItem.imagedataset.settoffset",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_ضبط_LUT": "picachooser.LightboxItem.imagedataset.setLUT",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_ضبط_TR": "picachooser.LightboxItem.imagedataset.setTR",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_ضبط_XY_زبوس": "picachooser.LightboxItem.imagedataset.setXYZpos",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_ضبط_بيانات": "picachooser.LightboxItem.imagedataset.setData",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_ضبط_تبوس": "picachooser.LightboxItem.imagedataset.setTpos",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_ضبط_جيوم_ماسك": "picachooser.LightboxItem.imagedataset.setGeomMask",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_ضبط_فونك_ماسك": "picachooser.LightboxItem.imagedataset.setFuncMask",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_ضبط_فونك_ماسك_حسب_ثريش": "picachooser.LightboxItem.imagedataset.setFuncMaskByThresh",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_فوكس_2_ريل": "picachooser.LightboxItem.imagedataset.vox2real",
    "بيكاتشوسير_ليغتبوكس_عنصر_يماجيداتاسيت_ماسك_بيانات": "picachooser.LightboxItem.imagedataset.maskData",
    "بيكاتشوسير_ميلوديكومب_تيمبلات_قت_6_وي_مين_نافذة": "picachooser.melodicompTemplate_qt6.Ui_MainWindow",
    "بيكاتشوسير_ميلوديكومب_تيمبلات_قت_6_وي_مين_نافذة_ريترانسلات_وي": "picachooser.melodicompTemplate_qt6.Ui_MainWindow.retranslateUi",
    "بيكاتشوسير_ميلوديكومب_تيمبلات_قت_6_وي_مين_نافذة_سيتوب_وي": "picachooser.melodicompTemplate_qt6.Ui_MainWindow.setupUi",
    "بيكاتشوسير_ميلوديكومب_تيمبلات_وي_مين_نافذة": "picachooser.melodicompTemplate.Ui_MainWindow",
    "بيكاتشوسير_ميلوديكومب_تيمبلات_وي_مين_نافذة_ريترانسلات_وي": "picachooser.melodicompTemplate.Ui_MainWindow.retranslateUi",
    "بيكاتشوسير_ميلوديكومب_تيمبلات_وي_مين_نافذة_سيتوب_وي": "picachooser.melodicompTemplate.Ui_MainWindow.setupUi",
    "بيكاتشوسير_وتيل_جيتريفدير": "picachooser.util.getrefdir",
    "بيكاتشوسير_وتيل_فيرسيون": "picachooser.util.version",
    "بيكاتشوسير_وتيل_كالكورس": "picachooser.util.calccorrs",
    "بيكاتشوسير_وتيل_نيكستماتش": "picachooser.util.nextmatch",
    "بيكاتشوسير_وتيل_هل_صحيح": "picachooser.util.is_int",
    "بيكاتشوسير_وتيل_هل_عشري": "picachooser.util.is_float",
    "بيكاتشوسير_وتيل_هل_فاليد_دير": "picachooser.util.is_valid_dir",
    "بيكاتشوسير_وتيل_هل_فاليد_ملف": "picachooser.util.is_valid_file",
    "بيكاتشوسير_وتيل_هل_مدى": "picachooser.util.is_range",
    "بيكاتشوسير_وتيل_ينفيرت_عشري": "picachooser.util.invert_float",
    "بيكاتشوسير_يو_بارسيفيليسبيك": "picachooser.io.parsefilespec",
    "بيكاتشوسير_يو_بارسينيفتيديمس": "picachooser.io.parseniftidims",
    "بيكاتشوسير_يو_بارسينيفتيسيزيس": "picachooser.io.parseniftisizes",
    "بيكاتشوسير_يو_بروسيسناميسبيك": "picachooser.io.processnamespec",
    "بيكاتشوسير_يو_تشيكتيميماتش": "picachooser.io.checktimematch",
    "بيكاتشوسير_يو_تشيكسباسيديماتش": "picachooser.io.checkspacedimmatch",
    "بيكاتشوسير_يو_تشيكسباسيريسماتش": "picachooser.io.checkspaceresmatch",
    "بيكاتشوسير_يو_تشيكسباسيماتش": "picachooser.io.checkspacematch",
    "بيكاتشوسير_يو_تشيكيفبارفيل": "picachooser.io.checkifparfile",
    "بيكاتشوسير_يو_تشيكيفتيكست": "picachooser.io.checkiftext",
    "بيكاتشوسير_يو_تشيكيفنيفتي": "picachooser.io.checkifnifti",
    "بيكاتشوسير_يو_جيتسليسيتيميسفرومفيل": "picachooser.io.getslicetimesfromfile",
    "بيكاتشوسير_يو_جيتنيفتيروت": "picachooser.io.getniftiroot",
    "بيكاتشوسير_يو_ريدبارفيل": "picachooser.io.readparfile",
    "بيكاتشوسير_يو_ريدبيدستسف": "picachooser.io.readbidstsv",
    "بيكاتشوسير_يو_ريدبيدسيديكار": "picachooser.io.readbidssidecar",
    "بيكاتشوسير_يو_ريدتك": "picachooser.io.readtc",
    "بيكاتشوسير_يو_ريدفرومنيفتي": "picachooser.io.readfromnifti",
    "بيكاتشوسير_يو_ريدفمريبريبكونفاوندس": "picachooser.io.readfmriprepconfounds",
    "بيكاتشوسير_يو_ريدفيك": "picachooser.io.readvec",
    "بيكاتشوسير_يو_ريدفيكس": "picachooser.io.readvecs",
    "بيكاتشوسير_يو_ريدكولفرومبيدستسف": "picachooser.io.readcolfrombidstsv",
    "بيكاتشوسير_يو_ريدكولفرومتيكستفيل": "picachooser.io.readcolfromtextfile",
    "بيكاتشوسير_يو_ريدلابيلس": "picachooser.io.readlabels",
    "بيكاتشوسير_يو_ريدموتيون": "picachooser.io.readmotion",
    "بيكاتشوسير_يو_ريدوبتيونسفيل": "picachooser.io.readoptionsfile",
    "بيكاتشوسير_يو_ريديكت": "picachooser.io.readdict",
    "بيكاتشوسير_يو_ريديكتفرومجسون": "picachooser.io.readdictfromjson",
    "بيكاتشوسير_يو_سافيتونيفتي": "picachooser.io.savetonifti",
    "بيكاتشوسير_يو_سليسينفو": "picachooser.io.sliceinfo",
    "بيكاتشوسير_يو_فمريتيمينفو": "picachooser.io.fmritimeinfo",
    "بيكاتشوسير_يو_كالكموتريجريسورس": "picachooser.io.calcmotregressors",
    "بيكاتشوسير_يو_كولسبيكتوليست": "picachooser.io.colspectolist",
    "بيكاتشوسير_يو_نيفتيروي": "picachooser.io.niftiroi",
    "بيكاتشوسير_يو_نيفتيسبليت": "picachooser.io.niftisplit",
    "بيكاتشوسير_يو_نيفتيسبليتيكست": "picachooser.io.niftisplitext",
    "بيكاتشوسير_يو_نيفتيميرج": "picachooser.io.niftimerge",
    "بيكاتشوسير_يو_وريتيبيدستسف": "picachooser.io.writebidstsv",
    "بيكاتشوسير_يو_وريتيديكت": "picachooser.io.writedict",
    "بيكاتشوسير_يو_وريتيديكتوجسون": "picachooser.io.writedicttojson",
    "بيكاتشوسير_يو_وريتيفيك": "picachooser.io.writevec",
    "بيكاتشوسير_يو_وريتينبفيكس": "picachooser.io.writenpvecs",
}

PICACHOOSER_CONSTS = {
    "بيكاتشوسير_إحصاءات_ماكسلينيس": "picachooser.stats.MAXLINES",
    "بيكاتشوسير_فيت_ماكسلينيس": "picachooser.fit.MAXLINES",
    "بيكاتشوسير_يو_ماكسلينيس": "picachooser.io.MAXLINES",
}

IMPORT_MODULES = ['picachooser', 'picachooser.LightboxItem', 'picachooser.fit', 'picachooser.graderTemplate', 'picachooser.graderTemplate_qt6', 'picachooser.io', 'picachooser.melodicompTemplate', 'picachooser.melodicompTemplate_qt6', 'picachooser.picachooserTemplate', 'picachooser.picachooserTemplate_qt6', 'picachooser.picachooser_imonlyTemplate', 'picachooser.picachooser_imonlyTemplate_qt6', 'picachooser.rtgraderTemplate', 'picachooser.rtgraderTemplate_qt6', 'picachooser.stats', 'picachooser.util']
IMPORT_CHECK = r"(?<![\w.])(?:picachooser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PICACHOOSER_HELP = [
    "# picachooser - مكتبة picachooser للغة APL",
]

_PICACHOOSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _picachooser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PICACHOOSER_CONSTS:
        return PICACHOOSER_CONSTS[word]
    if word in PICACHOOSER_FUNCS:
        return PICACHOOSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PICACHOOSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PICACHOOSER_TOKEN.sub(_picachooser_replace, text)
