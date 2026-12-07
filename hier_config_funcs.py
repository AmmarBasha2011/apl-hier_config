"""مولّد تلقائياً — مكتبة hier_config لـ APL.

مكتبة hier_config للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hier_config، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HIER_CONFIG_FUNCS = {
    "هير_إعداد_بلاتفورمس_اروبا_اوسكس_دريفير_H_إعداد_دريفير_اروبا_AOSCX": "hier_config.platforms.aruba_aoscx.driver.HConfigDriverArubaAOSCX",
    "هير_إعداد_بلاتفورمس_اروبا_اوسكس_دريفير_قسّم_ينتيرفاك_فلان_ترونك_الويد": "hier_config.platforms.aruba_aoscx.driver.split_interface_vlan_trunk_allowed",
    "هير_إعداد_بلاتفورمس_اروبا_اوسكس_عرض_H_إعداد_عرض_اروبا_AOSCX": "hier_config.platforms.aruba_aoscx.view.HConfigViewArubaAOSCX",
    "هير_إعداد_بلاتفورمس_اروبا_اوسكس_عرض_إعداد_عرض_ينتيرفاك_اروبا_AOSCX": "hier_config.platforms.aruba_aoscx.view.ConfigViewInterfaceArubaAOSCX",
    "هير_إعداد_بلاتفورمس_اريستا_يوس_دريفير_H_إعداد_دريفير_اريستا_EOS": "hier_config.platforms.arista_eos.driver.HConfigDriverAristaEOS",
    "هير_إعداد_بلاتفورمس_اريستا_يوس_عرض_H_إعداد_عرض_اريستا_EOS": "hier_config.platforms.arista_eos.view.HConfigViewAristaEOS",
    "هير_إعداد_بلاتفورمس_اريستا_يوس_عرض_إعداد_عرض_ينتيرفاك_اريستا_EOS": "hier_config.platforms.arista_eos.view.ConfigViewInterfaceAristaEOS",
    "هير_إعداد_بلاتفورمس_جونيبير_جونوس_دريفير_H_إعداد_دريفير_جونيبير_JUNOS": "hier_config.platforms.juniper_junos.driver.HConfigDriverJuniperJUNOS",
    "هير_إعداد_بلاتفورمس_جونيبير_جونوس_دريفير_H_إعداد_دريفير_جونيبير_JUNOS_إعداد_بريبروسيسور": "hier_config.platforms.juniper_junos.driver.HConfigDriverJuniperJUNOS.config_preprocessor",
    "هير_إعداد_بلاتفورمس_جينيريك_دريفير_H_إعداد_دريفير_جينيريك": "hier_config.platforms.generic.driver.HConfigDriverGeneric",
    "هير_إعداد_بلاتفورمس_دريفير_أساس_H_إعداد_دريفير_أساس": "hier_config.platforms.driver_base.HConfigDriverBase",
    "هير_إعداد_بلاتفورمس_دريفير_أساس_H_إعداد_دريفير_أساس_إعداد_بريبروسيسور": "hier_config.platforms.driver_base.HConfigDriverBase.config_preprocessor",
    "هير_إعداد_بلاتفورمس_دريفير_أساس_H_إعداد_دريفير_روليس": "hier_config.platforms.driver_base.HConfigDriverRules",
    "هير_إعداد_بلاتفورمس_دريفير_أساس_H_إعداد_دريفير_روليس_كل_نيجاتيون_روليس": "hier_config.platforms.driver_base.HConfigDriverRules.all_negation_rules",
    "هير_إعداد_بلاتفورمس_دريفير_أساس_امسح_روليس_ذاكرة_مؤقتة": "hier_config.platforms.driver_base.clear_rules_cache",
    "هير_إعداد_بلاتفورمس_دريفير_أساس_حمّل_بلاتفورم_روليس": "hier_config.platforms.driver_base.load_platform_rules",
    "هير_إعداد_بلاتفورمس_دريفير_أساس_رونس_ين_كور": "hier_config.platforms.driver_base.runs_in_core",
    "هير_إعداد_بلاتفورمس_دريفير_أساس_كور_ونيد": "hier_config.platforms.driver_base.core_owned",
    "هير_إعداد_بلاتفورمس_روكوس_فاستيرون_دريفير_H_إعداد_دريفير_روكوس_فاست_يرون": "hier_config.platforms.ruckus_fastiron.driver.HConfigDriverRuckusFastIron",
    "هير_إعداد_بلاتفورمس_روكوس_فاستيرون_فونكتيونس_فاستيرون_يكسباند_بورتس": "hier_config.platforms.ruckus_fastiron.functions.fastiron_expand_ports",
    "هير_إعداد_بلاتفورمس_سيسكو_كسر_دريفير_H_إعداد_دريفير_سيسكو_IOSXR": "hier_config.platforms.cisco_xr.driver.HConfigDriverCiscoIOSXR",
    "هير_إعداد_بلاتفورمس_سيسكو_كسر_دريفير_فيكسوب_كسر_كومينتس": "hier_config.platforms.cisco_xr.driver.fixup_xr_comments",
    "هير_إعداد_بلاتفورمس_سيسكو_كسر_عرض_H_إعداد_عرض_سيسكو_IOSXR": "hier_config.platforms.cisco_xr.view.HConfigViewCiscoIOSXR",
    "هير_إعداد_بلاتفورمس_سيسكو_كسر_عرض_إعداد_عرض_ينتيرفاك_سيسكو_IOSXR": "hier_config.platforms.cisco_xr.view.ConfigViewInterfaceCiscoIOSXR",
    "هير_إعداد_بلاتفورمس_سيسكو_نكسوس_دريفير_H_إعداد_دريفير_سيسكو_NXOS": "hier_config.platforms.cisco_nxos.driver.HConfigDriverCiscoNXOS",
    "هير_إعداد_بلاتفورمس_سيسكو_نكسوس_عرض_H_إعداد_عرض_سيسكو_NXOS": "hier_config.platforms.cisco_nxos.view.HConfigViewCiscoNXOS",
    "هير_إعداد_بلاتفورمس_سيسكو_نكسوس_عرض_إعداد_عرض_ينتيرفاك_سيسكو_NXOS": "hier_config.platforms.cisco_nxos.view.ConfigViewInterfaceCiscoNXOS",
    "هير_إعداد_بلاتفورمس_سيسكو_يوس_دريفير_H_إعداد_دريفير_سيسكو_IOS": "hier_config.platforms.cisco_ios.driver.HConfigDriverCiscoIOS",
    "هير_إعداد_بلاتفورمس_سيسكو_يوس_دريفير_أضف_اكل_تسلسل_أرقام": "hier_config.platforms.cisco_ios.driver.add_acl_sequence_numbers",
    "هير_إعداد_بلاتفورمس_سيسكو_يوس_دريفير_احذف_يبف_4_اكل_ريماركس": "hier_config.platforms.cisco_ios.driver.remove_ipv4_acl_remarks",
    "هير_إعداد_بلاتفورمس_سيسكو_يوس_دريفير_احذف_يبف_6_اكل_تسلسل_أرقام": "hier_config.platforms.cisco_ios.driver.remove_ipv6_acl_sequence_numbers",
    "هير_إعداد_بلاتفورمس_سيسكو_يوس_عرض_H_إعداد_عرض_سيسكو_IOS": "hier_config.platforms.cisco_ios.view.HConfigViewCiscoIOS",
    "هير_إعداد_بلاتفورمس_سيسكو_يوس_عرض_إعداد_عرض_ينتيرفاك_سيسكو_IOS": "hier_config.platforms.cisco_ios.view.ConfigViewInterfaceCiscoIOS",
    "هير_إعداد_بلاتفورمس_عرض_أساس_عرض_ماركير_ميتا": "hier_config.platforms.view_base.ViewMarkerMeta",
    "هير_إعداد_بلاتفورمس_عرض_أساس_ينتيرفاك_NAC_عرض_ميكسين": "hier_config.platforms.view_base.InterfaceNACViewMixin",
    "هير_إعداد_بلاتفورمس_عرض_أساس_ينتيرفاك_بوندل_عرض_ميكسين": "hier_config.platforms.view_base.InterfaceBundleViewMixin",
    "هير_إعداد_بلاتفورمس_عرض_أساس_ينتيرفاك_فلان_عرض_ميكسين": "hier_config.platforms.view_base.InterfaceVlanViewMixin",
    "هير_إعداد_بلاتفورمس_عرض_أساس_ينتيرفاك_فيسيكال_عرض_ميكسين": "hier_config.platforms.view_base.InterfacePhysicalViewMixin",
    "هير_إعداد_بلاتفورمس_فورتينيت_فورتيوس_دريفير_H_إعداد_دريفير_فورتينيت_فورتي_OS": "hier_config.platforms.fortinet_fortios.driver.HConfigDriverFortinetFortiOS",
    "هير_إعداد_بلاتفورمس_فونكتيونس_بارس_يبف_4_ينتيرفاك": "hier_config.platforms.functions.parse_ipv4_interface",
    "هير_إعداد_بلاتفورمس_فونكتيونس_كونفيرت_إلى_ضبط_كوماندس": "hier_config.platforms.functions.convert_to_set_commands",
    "هير_إعداد_بلاتفورمس_فونكتيونس_يكسباند_مدى": "hier_config.platforms.functions.expand_range",
    "هير_إعداد_بلاتفورمس_فيوس_دريفير_H_إعداد_دريفير_VYOS": "hier_config.platforms.vyos.driver.HConfigDriverVYOS",
    "هير_إعداد_بلاتفورمس_فيوس_دريفير_H_إعداد_دريفير_VYOS_إعداد_بريبروسيسور": "hier_config.platforms.vyos.driver.HConfigDriverVYOS.config_preprocessor",
    "هير_إعداد_بلاتفورمس_موديلس_NAC_هوست_نمط": "hier_config.platforms.models.NACHostMode",
    "هير_إعداد_بلاتفورمس_موديلس_ستاك_ميمبير": "hier_config.platforms.models.StackMember",
    "هير_إعداد_بلاتفورمس_موديلس_فلان": "hier_config.platforms.models.Vlan",
    "هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوبليكس": "hier_config.platforms.models.InterfaceDuplex",
    "هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوت_1_ق_نمط": "hier_config.platforms.models.InterfaceDot1qMode",
    "هير_إعداد_بلاتفورمس_نوكيا_سرل_دريفير_H_إعداد_دريفير_نوكيا_SRL": "hier_config.platforms.nokia_srl.driver.HConfigDriverNokiaSRL",
    "هير_إعداد_بلاتفورمس_نوكيا_سرل_دريفير_H_إعداد_دريفير_نوكيا_SRL_إعداد_بريبروسيسور": "hier_config.platforms.nokia_srl.driver.HConfigDriverNokiaSRL.config_preprocessor",
    "هير_إعداد_بلاتفورمس_هب_بروكورف_دريفير_H_إعداد_دريفير_HP_بروكورف": "hier_config.platforms.hp_procurve.driver.HConfigDriverHPProcurve",
    "هير_إعداد_بلاتفورمس_هب_بروكورف_دريفير_فيكسوب_هب_بروكورف_ا_بورت_اكسيس": "hier_config.platforms.hp_procurve.driver.fixup_hp_procurve_aaa_port_access",
    "هير_إعداد_بلاتفورمس_هب_بروكورف_دريفير_فيكسوب_هب_بروكورف_ديفيك_بروفيل": "hier_config.platforms.hp_procurve.driver.fixup_hp_procurve_device_profile",
    "هير_إعداد_بلاتفورمس_هب_بروكورف_دريفير_فيكسوب_هب_بروكورف_فلان": "hier_config.platforms.hp_procurve.driver.fixup_hp_procurve_vlan",
    "هير_إعداد_بلاتفورمس_هب_بروكورف_عرض_H_إعداد_عرض_HP_بروكورف": "hier_config.platforms.hp_procurve.view.HConfigViewHPProcurve",
    "هير_إعداد_بلاتفورمس_هب_بروكورف_عرض_إعداد_عرض_ينتيرفاك_HP_بروكورف": "hier_config.platforms.hp_procurve.view.ConfigViewInterfaceHPProcurve",
    "هير_إعداد_بلاتفورمس_هب_بروكورف_فونكتيونس_هب_بروكورف_يكسباند_مدى": "hier_config.platforms.hp_procurve.functions.hp_procurve_expand_range",
    "هير_إعداد_بلاتفورمس_هب_كوموار_5_دريفير_H_إعداد_دريفير_HP_كوموار_5": "hier_config.platforms.hp_comware5.driver.HConfigDriverHPComware5",
    "هير_إعداد_بلاتفورمس_هواوي_فرب_دريفير_H_إعداد_دريفير_هواوي_فرب": "hier_config.platforms.huawei_vrp.driver.HConfigDriverHuaweiVrp",
    "هير_إعداد_بلاتفورمس_وتيلس_قسّم_فلان_يد_ليستس": "hier_config.platforms.utils.split_vlan_id_lists",
    "هير_إعداد_بلوجينس_ريميدياتيون_بلوجين": "hier_config.plugins.RemediationPlugin",
    "هير_إعداد_بلوجينس_ريميدياتيون_بلوجين_ترانسفورم": "hier_config.plugins.RemediationPlugin.transform",
    "هير_إعداد_تري_الجوريثمس_فوتور_ريبورت": "hier_config.tree_algorithms.FutureReport",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير": "hier_config.reporting.RemediationReporter",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_أضف_ريميدياتيون": "hier_config.reporting.RemediationReporter.add_remediation",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_أضف_ريميدياتيونس": "hier_config.reporting.RemediationReporter.add_remediations",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_إلى_جسون": "hier_config.reporting.RemediationReporter.to_json",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_إلى_كسف": "hier_config.reporting.RemediationReporter.to_csv",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_إلى_ماركدون": "hier_config.reporting.RemediationReporter.to_markdown",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_إلى_نص": "hier_config.reporting.RemediationReporter.to_text",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_ابلي_تاج_روليس": "hier_config.reporting.RemediationReporter.apply_tag_rules",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_تاج_ديستريبوتيون": "hier_config.reporting.RemediationReporter.get_tag_distribution",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_تشانج_ديتيل": "hier_config.reporting.RemediationReporter.get_change_detail",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_تشانجيس_حسب_ثريشولد": "hier_config.reporting.RemediationReporter.get_changes_by_threshold",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_تشانجيس_ماتشينج": "hier_config.reporting.RemediationReporter.get_changes_matching",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_توب_تشانجيس": "hier_config.reporting.RemediationReporter.get_top_changes",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_ديفيك_عدد": "hier_config.reporting.RemediationReporter.get_device_count",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_كل_تشانجيس": "hier_config.reporting.RemediationReporter.get_all_changes",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_يمباكت_ديستريبوتيون": "hier_config.reporting.RemediationReporter.get_impact_distribution",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جمّع_حسب_بارينت": "hier_config.reporting.RemediationReporter.group_by_parent",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_سوماري": "hier_config.reporting.RemediationReporter.summary",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_سوماري_حسب_تاجس": "hier_config.reporting.RemediationReporter.summary_by_tags",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_سوماري_نص": "hier_config.reporting.RemediationReporter.summary_text",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_فروم_ريميدياتيونس": "hier_config.reporting.RemediationReporter.from_remediations",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_فروم_ميرجيد_إعداد": "hier_config.reporting.RemediationReporter.from_merged_config",
    "هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_يكسبورت_كل": "hier_config.reporting.RemediationReporter.export_all",
    "هير_إعداد_ريجيستري_جلب_ريجيستيريد_بلاتفورمس": "hier_config.registry.get_registered_platforms",
    "هير_إعداد_ريجيستري_جلب_هكونفيج_دريفير": "hier_config.registry.get_hconfig_driver",
    "هير_إعداد_ريجيستري_ريجيستير_دريفير": "hier_config.registry.register_driver",
    "هير_إعداد_ريجيستري_ريسولف_دريفير": "hier_config.registry.resolve_driver",
    "هير_إعداد_ريجيستري_ونريجيستير_دريفير": "hier_config.registry.unregister_driver",
    "هير_إعداد_فورماتس_جنمي_ريميدياتيون": "hier_config.formats.GnmiRemediation",
    "هير_إعداد_فورماتس_هكونفيج_إلى_جسون": "hier_config.formats.hconfig_to_json",
    "هير_إعداد_فورماتس_هكونفيج_إلى_جنمي_جسون": "hier_config.formats.hconfig_to_gnmi_json",
    "هير_إعداد_فورماتس_هكونفيج_إلى_كسمل": "hier_config.formats.hconfig_to_xml",
    "هير_إعداد_فورماتس_هكونفيج_إلى_نيتكونف_كسمل": "hier_config.formats.hconfig_to_netconf_xml",
    "هير_إعداد_فورماتس_هكونفيج_فروم_جسون": "hier_config.formats.hconfig_from_json",
    "هير_إعداد_فورماتس_هكونفيج_فروم_كسمل": "hier_config.formats.hconfig_from_xml",
    "هير_إعداد_كونستروكتورس_جلب_هكونفيج": "hier_config.constructors.get_hconfig",
    "هير_إعداد_كونستروكتورس_جلب_هكونفيج_عرض": "hier_config.constructors.get_hconfig_view",
    "هير_إعداد_كونستروكتورس_جلب_هكونفيج_فاست_جينيريك_حمّل": "hier_config.constructors.get_hconfig_fast_generic_load",
    "هير_إعداد_كونستروكتورس_جلب_هكونفيج_فاست_حمّل": "hier_config.constructors.get_hconfig_fast_load",
    "هير_إعداد_كونستروكتورس_جلب_هكونفيج_فروم_فرّغ": "hier_config.constructors.get_hconfig_from_dump",
    "هير_إعداد_كونستروكتورس_هكونفيج_فروم_أسطر": "hier_config.constructors.hconfig_from_lines",
    "هير_إعداد_كونستروكتورس_هكونفيج_فروم_فرّغ": "hier_config.constructors.hconfig_from_dump",
    "هير_إعداد_كونستروكتورس_هكونفيج_فروم_نص": "hier_config.constructors.hconfig_from_text",
    "هير_إعداد_موديلس_أساس_موديل": "hier_config.models.BaseModel",
    "هير_إعداد_موديلس_بارينت_الوس_دوبليكات_تشيلد_رول": "hier_config.models.ParentAllowsDuplicateChildRule",
    "هير_إعداد_موديلس_بلاتفورم": "hier_config.models.Platform",
    "هير_إعداد_موديلس_بير_سطر_سوب_رول": "hier_config.models.PerLineSubRule",
    "هير_إعداد_موديلس_تاج_رول": "hier_config.models.TagRule",
    "هير_إعداد_موديلس_تشانج_ديتيل": "hier_config.models.ChangeDetail",
    "هير_إعداد_موديلس_ريبورت_سوماري": "hier_config.models.ReportSummary",
    "هير_إعداد_موديلس_ريفيرينك_لوكاتيون": "hier_config.models.ReferenceLocation",
    "هير_إعداد_موديلس_سيكتيونال_وفيروريت_رول": "hier_config.models.SectionalOverwriteRule",
    "هير_إعداد_موديلس_سيكتيونال_وفيروريت_نو_نيجات_رول": "hier_config.models.SectionalOverwriteNoNegateRule",
    "هير_إعداد_موديلس_سيكتيونال_يكسيتينج_رول": "hier_config.models.SectionalExitingRule",
    "هير_إعداد_موديلس_طابق_رول": "hier_config.models.MatchRule",
    "هير_إعداد_موديلس_فرّغ": "hier_config.models.Dump",
    "هير_إعداد_موديلس_فرّغ_سطر": "hier_config.models.DumpLine",
    "هير_إعداد_موديلس_فول_نص_سوب_رول": "hier_config.models.FullTextSubRule",
    "هير_إعداد_موديلس_نيجاتيون_افتراضي_وهين_رول": "hier_config.models.NegationDefaultWhenRule",
    "هير_إعداد_موديلس_نيجاتيون_افتراضي_وهين_رول_إلى_نيجاتيون_رول": "hier_config.models.NegationDefaultWhenRule.to_negation_rule",
    "هير_إعداد_موديلس_نيجاتيون_افتراضي_ويث_رول": "hier_config.models.NegationDefaultWithRule",
    "هير_إعداد_موديلس_نيجاتيون_افتراضي_ويث_رول_إلى_نيجاتيون_رول": "hier_config.models.NegationDefaultWithRule.to_negation_rule",
    "هير_إعداد_موديلس_نيجاتيون_رول": "hier_config.models.NegationRule",
    "هير_إعداد_موديلس_نيجاتيون_ستراتيجي": "hier_config.models.NegationStrategy",
    "هير_إعداد_موديلس_نيجاتيون_سوب_رول": "hier_config.models.NegationSubRule",
    "هير_إعداد_موديلس_نيجاتيون_سوب_رول_إلى_نيجاتيون_رول": "hier_config.models.NegationSubRule.to_negation_rule",
    "هير_إعداد_موديلس_ورديرينج_رول": "hier_config.models.OrderingRule",
    "هير_إعداد_موديلس_ونوسيد_وبجيكت_رول": "hier_config.models.UnusedObjectRule",
    "هير_إعداد_موديلس_يديمبوتينت_كوماندس_افويد_رول": "hier_config.models.IdempotentCommandsAvoidRule",
    "هير_إعداد_موديلس_يديمبوتينت_كوماندس_رول": "hier_config.models.IdempotentCommandsRule",
    "هير_إعداد_موديلس_يندينت_ادجوست_رول": "hier_config.models.IndentAdjustRule",
    "هير_إعداد_موديلس_ينستانك": "hier_config.models.Instance",
    "هير_إعداد_وتيلس_اقرأ_نص_فروم_ملف": "hier_config.utils.read_text_from_file",
    "هير_إعداد_وتيلس_حمّل_تاج_روليس": "hier_config.utils.load_tag_rules",
    "هير_إعداد_وتيلس_حمّل_دريفير_روليس": "hier_config.utils.load_driver_rules",
    "هير_إعداد_وتيلس_حمّل_هكونفيج_ف_2_تاجس": "hier_config.utils.load_hconfig_v2_tags",
    "هير_إعداد_وتيلس_حمّل_هكونفيج_ف_2_خيارات": "hier_config.utils.load_hconfig_v2_options",
    "هير_إعداد_وتيلس_حمّل_هكونفيج_ف_2_خيارات_فروم_ملف": "hier_config.utils.load_hconfig_v2_options_from_file",
    "هير_إعداد_وتيلس_حمّل_هير_إعداد_تاجس": "hier_config.utils.load_hier_config_tags",
    "هير_إعداد_وتيلس_هكونفيج_ف_2_وس_ف_3_بلاتفورم_مابير": "hier_config.utils.hconfig_v2_os_v3_platform_mapper",
    "هير_إعداد_وتيلس_هكونفيج_ف_3_بلاتفورم_ف_2_وس_مابير": "hier_config.utils.hconfig_v3_platform_v2_os_mapper",
    "هير_إعداد_يكسيبتيونس_دريفير_نوت_فاوند_خطأ": "hier_config.exceptions.DriverNotFoundError",
    "هير_إعداد_يكسيبتيونس_ينكومباتيبل_دريفير_خطأ": "hier_config.exceptions.IncompatibleDriverError",
}

HIER_CONFIG_CONSTS = {
    "هير_إعداد_بلاتفورمس_دريفير_أساس_TYPE_تشيكينج": "hier_config.platforms.driver_base.TYPE_CHECKING",
    "هير_إعداد_بلاتفورمس_روكوس_فاستيرون_دريفير_TYPE_تشيكينج": "hier_config.platforms.ruckus_fastiron.driver.TYPE_CHECKING",
    "هير_إعداد_بلاتفورمس_عرض_أساس_TYPE_تشيكينج": "hier_config.platforms.view_base.TYPE_CHECKING",
    "هير_إعداد_بلاتفورمس_موديلس_NAC_هوست_نمط_MULTI_AUTH": "hier_config.platforms.models.NACHostMode.MULTI_AUTH",
    "هير_إعداد_بلاتفورمس_موديلس_NAC_هوست_نمط_MULTI_HOST": "hier_config.platforms.models.NACHostMode.MULTI_HOST",
    "هير_إعداد_بلاتفورمس_موديلس_NAC_هوست_نمط_MULTI_دومين": "hier_config.platforms.models.NACHostMode.MULTI_DOMAIN",
    "هير_إعداد_بلاتفورمس_موديلس_NAC_هوست_نمط_سينجل_HOST": "hier_config.platforms.models.NACHostMode.SINGLE_HOST",
    "هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوبليكس_AUTO": "hier_config.platforms.models.InterfaceDuplex.AUTO",
    "هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوبليكس_FULL": "hier_config.platforms.models.InterfaceDuplex.FULL",
    "هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوبليكس_HALF": "hier_config.platforms.models.InterfaceDuplex.HALF",
    "هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوت_1_ق_نمط_اكسيس": "hier_config.platforms.models.InterfaceDot1qMode.ACCESS",
    "هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوت_1_ق_نمط_تاجيد": "hier_config.platforms.models.InterfaceDot1qMode.TAGGED",
    "هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوت_1_ق_نمط_تاجيد_ALL": "hier_config.platforms.models.InterfaceDot1qMode.TAGGED_ALL",
    "هير_إعداد_بلوجينس_TYPE_تشيكينج": "hier_config.plugins.TYPE_CHECKING",
    "هير_إعداد_تري_الجوريثمس_TYPE_تشيكينج": "hier_config.tree_algorithms.TYPE_CHECKING",
    "هير_إعداد_فورماتس_TYPE_تشيكينج": "hier_config.formats.TYPE_CHECKING",
    "هير_إعداد_فورماتس_نيتكونف_BASE_NS": "hier_config.formats.NETCONF_BASE_NS",
    "هير_إعداد_موديلس_بلاتفورم_ARUBA_AOSCX": "hier_config.models.Platform.ARUBA_AOSCX",
    "هير_إعداد_موديلس_بلاتفورم_CISCO_IOS": "hier_config.models.Platform.CISCO_IOS",
    "هير_إعداد_موديلس_بلاتفورم_CISCO_NXOS": "hier_config.models.Platform.CISCO_NXOS",
    "هير_إعداد_موديلس_بلاتفورم_CISCO_XR": "hier_config.models.Platform.CISCO_XR",
    "هير_إعداد_موديلس_بلاتفورم_HP_بروكورف": "hier_config.models.Platform.HP_PROCURVE",
    "هير_إعداد_موديلس_بلاتفورم_HP_كومواري5": "hier_config.models.Platform.HP_COMWARE5",
    "هير_إعداد_موديلس_بلاتفورم_NOKIA_SRL": "hier_config.models.Platform.NOKIA_SRL",
    "هير_إعداد_موديلس_بلاتفورم_VYOS": "hier_config.models.Platform.VYOS",
    "هير_إعداد_موديلس_بلاتفورم_اريستا_EOS": "hier_config.models.Platform.ARISTA_EOS",
    "هير_إعداد_موديلس_بلاتفورم_جونيبير_JUNOS": "hier_config.models.Platform.JUNIPER_JUNOS",
    "هير_إعداد_موديلس_بلاتفورم_جينيريك": "hier_config.models.Platform.GENERIC",
    "هير_إعداد_موديلس_بلاتفورم_روكوس_فاستيرون": "hier_config.models.Platform.RUCKUS_FASTIRON",
    "هير_إعداد_موديلس_بلاتفورم_فورتينيت_فورتيوس": "hier_config.models.Platform.FORTINET_FORTIOS",
    "هير_إعداد_موديلس_بلاتفورم_هواوي_VRP": "hier_config.models.Platform.HUAWEI_VRP",
    "هير_إعداد_موديلس_نيجاتيون_ستراتيجي_REGEX_SUB": "hier_config.models.NegationStrategy.REGEX_SUB",
    "هير_إعداد_موديلس_نيجاتيون_ستراتيجي_افتراضي": "hier_config.models.NegationStrategy.DEFAULT",
    "هير_إعداد_موديلس_نيجاتيون_ستراتيجي_ريبلاك": "hier_config.models.NegationStrategy.REPLACE",
}

IMPORT_MODULES = ['hier_config', 'hier_config.constructors', 'hier_config.exceptions', 'hier_config.formats', 'hier_config.models', 'hier_config.platforms.arista_eos.driver', 'hier_config.platforms.arista_eos.view', 'hier_config.platforms.aruba_aoscx.driver', 'hier_config.platforms.aruba_aoscx.view', 'hier_config.platforms.cisco_ios.driver', 'hier_config.platforms.cisco_ios.view', 'hier_config.platforms.cisco_nxos.driver', 'hier_config.platforms.cisco_nxos.view', 'hier_config.platforms.cisco_xr.driver', 'hier_config.platforms.cisco_xr.view', 'hier_config.platforms.driver_base', 'hier_config.platforms.fortinet_fortios.driver', 'hier_config.platforms.functions', 'hier_config.platforms.generic.driver', 'hier_config.platforms.hp_comware5.driver', 'hier_config.platforms.hp_procurve.driver', 'hier_config.platforms.hp_procurve.functions', 'hier_config.platforms.hp_procurve.view', 'hier_config.platforms.huawei_vrp.driver', 'hier_config.platforms.juniper_junos.driver', 'hier_config.platforms.models', 'hier_config.platforms.nokia_srl.driver', 'hier_config.platforms.ruckus_fastiron.driver', 'hier_config.platforms.ruckus_fastiron.functions', 'hier_config.platforms.utils', 'hier_config.platforms.view_base', 'hier_config.platforms.vyos.driver', 'hier_config.plugins', 'hier_config.registry', 'hier_config.reporting', 'hier_config.tree_algorithms', 'hier_config.utils']
IMPORT_CHECK = r"(?<![\w.])(?:hier_config)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HIER_CONFIG_HELP = [
    "# hier_config - مكتبة hier_config للغة APL",
]

_HIER_CONFIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hier_config_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HIER_CONFIG_CONSTS:
        return HIER_CONFIG_CONSTS[word]
    if word in HIER_CONFIG_FUNCS:
        return HIER_CONFIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HIER_CONFIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HIER_CONFIG_TOKEN.sub(_hier_config_replace, text)
